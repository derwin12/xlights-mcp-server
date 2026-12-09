"""Render sequences to .fseq with ``xLights --headless``, as a background job.

A job runs in its own process session so it outlives the MCP server (Claude
Desktop restarts it freely). The runner writes xLights' output to log files and
its progress to ``state.json``; the server reads those files to report status.

``xLights --headless`` writes every .fseq into one folder, while the desktop app
keeps a sequence's .fseq beside its .xsq when the FSEQ folder is the show
folder. So sequences are grouped by the folder their .fseq belongs in, and each
group is one headless run with ``--outputdir`` set to that folder.

Jobs need POSIX process groups and ``ps``; on Windows the tools plan renders
but refuse to start or cancel them.
"""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

from xlights_mcp.config import CONFIG_DIR
from xlights_mcp.xlights.sequences import same_dir

JOBS_DIR = CONFIG_DIR / "render-jobs"
ACTIVE_FILE = JOBS_DIR / "active.json"
JOBS_SUPPORTED = os.name == "posix"
UNSUPPORTED = {
    "error": "Background renders need macOS or Linux; this server is running on Windows.",
    "action_required": "Use Tools > Batch Render in xLights instead.",
}

MACOS_XLIGHTS = "/Applications/xLights.app/Contents/MacOS/xLights"
WINDOWS_XLIGHTS = r"C:\Program Files\xLights\xLights.exe"
XLIGHTS_PREFS = [
    Path.home() / "Library/Containers/org.xlights/Data/Library/Preferences/xLights Preferences",
    Path.home() / "Library/Preferences/xLights Preferences",
    Path.home() / ".xLights",
]
CANCEL_GRACE_SECONDS = 10.0
UPDATED_MARK = "Updated in"
FINISHED = ("done", "failed")
FINAL = "final.json"  # a job's outcome, written once when it ends

# Popen handles for runners this server process started, so they are reaped
# once they exit instead of lingering as zombies.
_procs: dict[str, subprocess.Popen] = {}


def find_xlights_binary(configured: str = "") -> tuple[str | None, list[str]]:
    """Locate the xLights executable. Returns (path or None, places checked)."""
    candidates = [c for c in (configured, os.environ.get("XLIGHTS_BINARY", "")) if c]
    if not candidates:
        if sys.platform == "darwin":
            candidates.append(MACOS_XLIGHTS)
        elif os.name == "nt":
            candidates.append(WINDOWS_XLIGHTS)
        from shutil import which

        found = which("xLights")
        candidates.append(found or "xLights on PATH")
    for cand in candidates:
        if Path(cand).is_file():
            return cand, candidates
    return None, candidates


def xlights_media_folder(show_path: Path, prefs_files: list[Path] | None = None) -> str | None:
    """First media folder from xLights' preferences that exists and isn't the show folder.

    ``--headless`` only searches the show folder unless given ``-m``, and takes one
    folder, so extra media folders after the first are not passed.
    """
    for prefs in prefs_files if prefs_files is not None else XLIGHTS_PREFS:
        try:
            lines = prefs.read_text(errors="replace").splitlines()
        except OSError:
            continue
        for line in lines:
            if not line.startswith("MediaDir="):
                continue
            for folder in line[len("MediaDir=") :].split("|"):
                if folder and Path(folder).is_dir() and not same_dir(Path(folder), show_path):
                    return folder
        return None
    return None


def plan_groups(items: list[dict]) -> list[dict]:
    """Group planned renders by output folder, keeping their order.

    Each item is {"name", "xsq", "target"}; output is
    [{"out_dir": str, "sequences": [item, ...]}, ...].
    """
    groups: dict[str, list[dict]] = {}
    for item in items:
        groups.setdefault(str(Path(item["target"]).parent), []).append(item)
    return [{"out_dir": out_dir, "sequences": seqs} for out_dir, seqs in groups.items()]


# --- files -------------------------------------------------------------------


def _write_json(path: Path, data: dict | list) -> None:
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(data, indent=2))
    tmp.replace(path)


def _read_json(path: Path, default=None):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {} if default is None else default


def _job_dir(job_id: str | None) -> Path | None:
    if job_id:
        path = JOBS_DIR / job_id
        return path if (path / "job.json").exists() else None
    if not JOBS_DIR.exists():
        return None
    jobs = sorted(p for p in JOBS_DIR.iterdir() if (p / "job.json").exists())
    return jobs[-1] if jobs else None


def _clear_active(job_dir: Path) -> None:
    """Remove active.json if it still names this job. It sits beside the job dirs."""
    active = job_dir.parent / ACTIVE_FILE.name
    if _read_json(active).get("job_id") == job_dir.name:
        try:
            active.unlink()
        except FileNotFoundError:
            pass


# --- processes ---------------------------------------------------------------


def _ps(*args: str) -> str:
    return subprocess.run(
        ["ps", *args], capture_output=True, text=True, check=False, stdin=subprocess.DEVNULL
    ).stdout


def _runner_alive(job_dir: Path, pid: int | None) -> bool:
    """True when pid is a live (not zombie) runner for this job directory.

    A recorded pid is never trusted on its own: once the runner exits the pid
    can belong to anything.
    """
    proc = _procs.get(job_dir.name)
    if proc is not None and proc.poll() is not None:
        return False
    if not pid:
        return False
    line = _ps("-ww", "-o", "stat=,command=", "-p", str(pid)).strip()
    if not line:
        return False
    stat, _, command = line.partition(" ")
    return (
        not stat.startswith("Z")
        and "xlights_mcp.xlights.headless" in command
        and (str(job_dir) in command)
    )


def _group_alive(pgid: int | None) -> bool:
    """True while any non-zombie process is left in the process group.

    The runner leads its own session, so its pid is the group id, and the group
    holds the runner and the xLights it is waiting on. A group id is not reused
    while any member is alive.
    """
    if not pgid:
        return False
    for line in _ps("-A", "-o", "pgid=,stat=").splitlines():
        fields = line.split()
        if len(fields) == 2 and fields[0] == str(pgid) and not fields[1].startswith("Z"):
            return True
    return False


def _job_running(job_dir: Path) -> bool:
    if (job_dir / FINAL).exists():
        return False
    state = _read_json(job_dir / "state.json")
    if state.get("status") in FINISHED:
        return False
    pid = _read_json(job_dir / "spawn.json").get("pid")
    if _runner_alive(job_dir, pid):
        return True
    # A cancel in progress: the runner is gone, its xLights may not be. Once the
    # cancel finishes it writes final.json, and the pid is never used again.
    return (job_dir / "cancelled").exists() and _group_alive(pid)


def running_job() -> dict | None:
    """The active job, if it is still running."""
    active = _read_json(ACTIVE_FILE)
    job_dir = _job_dir(active.get("job_id")) if active else None
    if job_dir is not None and _job_running(job_dir):
        return active
    return None


# --- starting ----------------------------------------------------------------


def start_job(show_path: Path, groups: list[dict], binary: str, media: str | None) -> dict:
    """Write the job and launch its runner in a new session. One job at a time."""
    if not JOBS_SUPPORTED:
        return dict(UNSUPPORTED)
    import fcntl

    JOBS_DIR.mkdir(parents=True, exist_ok=True)
    with open(JOBS_DIR / "start.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        current = running_job()
        if current:
            return {
                "error": f"Render job {current['job_id']} is still running.",
                "action_required": "Wait for it (render_status) or stop it (cancel_render).",
            }
        base_id = datetime.now().strftime("%Y%m%d-%H%M%S")
        job_id, n = base_id, 1
        while True:
            try:
                (JOBS_DIR / job_id).mkdir()
                break
            except FileExistsError:
                n += 1
                job_id = f"{base_id}-{n}"
        job_dir = JOBS_DIR / job_id
        _write_json(
            job_dir / "job.json",
            {
                "job_id": job_id,
                "show": str(show_path),
                "binary": binary,
                "media": media,
                "created": time.time(),
                "groups": groups,
            },
        )
        with open(job_dir / "runner.log", "ab") as log:
            proc = subprocess.Popen(
                [sys.executable, "-m", "xlights_mcp.xlights.headless", str(job_dir)],
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
                start_new_session=True,
                close_fds=True,
            )
        _procs[job_id] = proc
        _write_json(job_dir / "spawn.json", {"pid": proc.pid})
        _write_json(ACTIVE_FILE, {"job_id": job_id, "pid": proc.pid})
    return {"job_id": job_id, "pid": proc.pid, "job_dir": str(job_dir)}


def run_job(job_dir: Path) -> int:
    """Runner entry point: one headless xLights run per output folder."""
    job = _read_json(job_dir / "job.json")
    state = {"status": "running", "started": time.time(), "pid": os.getpid(), "groups": []}
    _write_json(job_dir / "state.json", state)
    ok = True
    try:
        for i, group in enumerate(job["groups"]):
            cmd = [job["binary"], "--headless", "-s", job["show"], "--outputdir", group["out_dir"]]
            if job.get("media"):
                cmd += ["-m", job["media"]]
            cmd += [s["xsq"] for s in group["sequences"]]
            with (
                open(job_dir / f"group-{i}.out", "w") as out,
                open(job_dir / f"group-{i}.err", "w") as err,
            ):
                code = subprocess.run(
                    cmd, check=False, stdin=subprocess.DEVNULL, stdout=out, stderr=err
                ).returncode
            state["groups"].append({"out_dir": group["out_dir"], "exit_code": code})
            _write_json(job_dir / "state.json", state)
            ok = ok and code == 0
        # Record the outcome and release the slot before reporting the job
        # finished, so whoever sees "done" or "failed" sees the final picture.
        state["finished"] = time.time()
        _finalize(job_dir, job, state, "done" if ok else "failed", state["finished"])
        _clear_active(job_dir)
        state["status"] = "done" if ok else "failed"
        _write_json(job_dir / "state.json", state)
    finally:
        _clear_active(job_dir)
    return 0 if ok else 1


# --- status ------------------------------------------------------------------


def _confirmed_outputs(out_file: Path) -> set[str]:
    """Output paths xLights reported as written ("<path>     Updated in N seconds")."""
    try:
        text = out_file.read_text(errors="replace")
    except OSError:
        return set()
    return {
        os.path.normpath(line.split(UPDATED_MARK, 1)[0].rstrip())
        for line in text.splitlines()
        if UPDATED_MARK in line
    }


def _classify(job_dir: Path, job: dict, state: dict, stopped: bool) -> dict[str, list[str]]:
    """Sort a job's sequences into rendered, failed, pending and incomplete.

    Rendered: the .fseq was rewritten after the job started, and xLights either
    printed its "Updated in" line or its run exited 0. Written to but neither,
    once the run ended or the job stopped: incomplete. Not written to: failed
    once its run ended or the job stopped, else pending.

    This reads file mtimes, so it only describes this job while the job runs
    and at the moment it ends; after that, _finalize's record is the answer.
    """
    started = state.get("started", job["created"])
    runs = state.get("groups", [])
    out: dict[str, list[str]] = {"rendered": [], "failed": [], "pending": [], "incomplete": []}
    for i, group in enumerate(job["groups"]):
        ended = i < len(runs)
        exit_ok = ended and runs[i]["exit_code"] == 0
        confirmed = _confirmed_outputs(job_dir / f"group-{i}.out")
        for seq in group["sequences"]:
            name, target = seq["name"], Path(seq["target"])
            try:
                fresh = target.stat().st_mtime >= started
            except OSError:
                fresh = False
            if fresh and (os.path.normpath(target) in confirmed or exit_ok):
                out["rendered"].append(name)
            elif fresh and (ended or stopped):
                out["incomplete"].append(name)
            elif ended or stopped:
                out["failed"].append(name)
            else:
                out["pending"].append(name)
    return out


def _finalize(job_dir: Path, job: dict, state: dict, status: str, end: float) -> dict:
    """Record a job's outcome once, when it ends.

    Files left incomplete get mtime 0, so list_out_of_date reports them stale
    and an out-of-date render picks them up again. Later status reads use this
    record, so a render done afterwards is never mistaken for this job's work.
    """
    groups = _classify(job_dir, job, state, stopped=status not in FINISHED)
    targets = {s["name"]: Path(s["target"]) for g in job["groups"] for s in g["sequences"]}
    for name in groups["incomplete"]:
        try:
            os.utime(targets[name], (targets[name].stat().st_atime, 0))
        except OSError:
            pass
    final = {"status": status, "end": end, "groups": groups}
    _write_json(job_dir / FINAL, final)
    return final


def _tail(path: Path, lines: int = 15) -> str:
    try:
        return "\n".join(path.read_text(errors="replace").splitlines()[-lines:])
    except OSError:
        return ""


def job_status(job_id: str | None = None) -> dict:
    """Progress of a job (the latest one when job_id is None)."""
    job_dir = _job_dir(job_id)
    if job_dir is None:
        return {"error": f"No render job {job_id}." if job_id else "No render jobs yet."}
    job = _read_json(job_dir / "job.json")
    state = _read_json(job_dir / "state.json")
    started = state.get("started", job["created"])
    final = _read_json(job_dir / FINAL)

    if not final and not _job_running(job_dir):
        # Ended without recording it: the runner died, or a cancel was cut short.
        cancelled = job_dir / "cancelled"
        if state.get("status") in FINISHED:
            status, marker = state["status"], None
        elif cancelled.exists():
            status, marker = "cancelled", cancelled
        else:
            status, marker = "interrupted", job_dir / "state.json"
        try:
            end = marker.stat().st_mtime if marker else state.get("finished", started)
        except OSError:
            end = started
        final = _finalize(job_dir, job, state, status, end)
    if final:
        status, end, groups = final["status"], final["end"], final["groups"]
    else:
        status = "cancelling" if (job_dir / "cancelled").exists() else "running"
        end = time.time()
        groups = _classify(job_dir, job, state, stopped=False)

    result = {
        "job_id": job["job_id"],
        "status": status,
        "total": sum(len(v) for v in groups.values()),
        "rendered": groups["rendered"],
        "failed": groups["failed"],
        "pending": groups["pending"],
        "elapsed_seconds": round(end - started),
        "log_dir": str(job_dir),
    }
    errors = [
        {
            "out_dir": run["out_dir"],
            "exit_code": run["exit_code"],
            "stdout_tail": _tail(job_dir / f"group-{i}.out"),
            "stderr_tail": _tail(job_dir / f"group-{i}.err"),
        }
        for i, run in enumerate(state.get("groups", []))
        if run["exit_code"] != 0
    ]
    if errors:
        result["errors"] = errors
    if groups["incomplete"]:
        result["incomplete"] = groups["incomplete"]
        result["incomplete_note"] = (
            "These .fseq files were being written when xLights stopped and may be "
            "truncated. They now show as stale; render them again before playing "
            "or uploading them."
        )
    if status == "interrupted":
        result["runner_log_tail"] = _tail(job_dir / "runner.log")
    return result


# --- cancelling --------------------------------------------------------------


def _wait_for_group(job_dir: Path, pid: int, seconds: float) -> bool:
    """Wait until the runner and its process group are gone. True if they are."""
    deadline = time.time() + seconds
    while time.time() < deadline:
        if not _runner_alive(job_dir, pid) and not _group_alive(pid):
            return True
        time.sleep(0.1)
    return not _runner_alive(job_dir, pid) and not _group_alive(pid)


def cancel_job(job_id: str | None = None) -> dict:
    """Stop a running job: SIGTERM its process group, then SIGKILL what is left."""
    if not JOBS_SUPPORTED:
        return dict(UNSUPPORTED)
    job_dir = _job_dir(job_id)
    if job_dir is None:
        return {"error": f"No render job {job_id}." if job_id else "No render jobs yet."}
    job = _read_json(job_dir / "job.json")
    pid = _read_json(job_dir / "spawn.json").get("pid")
    if not _job_running(job_dir):
        return {"job_id": job["job_id"], "status": "not_running"}
    cancelled = job_dir / "cancelled"
    if not cancelled.exists():
        cancelled.touch()
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(pid, sig)
        except (ProcessLookupError, PermissionError):
            pass
        if _wait_for_group(job_dir, pid, CANCEL_GRACE_SECONDS if sig == signal.SIGTERM else 5):
            break
    state = _read_json(job_dir / "state.json")
    if not (job_dir / FINAL).exists():  # the runner may have finished meanwhile
        _finalize(job_dir, job, state, "cancelled", time.time())
    _clear_active(job_dir)
    return job_status(job["job_id"])


if __name__ == "__main__":
    sys.exit(run_job(Path(sys.argv[1])))
