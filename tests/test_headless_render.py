"""Tests for choosing sequences to render and running headless render jobs."""

from __future__ import annotations

import os
import signal
import stat
import subprocess
import sys
import time
from pathlib import Path

import pytest

from xlights_mcp.xlights import headless
from xlights_mcp.xlights.sequences import (
    render_target,
    select_for_render,
    sequence_statuses,
)


def touch(path: Path, mtime: float | None = None) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x")
    if mtime is not None:
        os.utime(path, (mtime, mtime))
    return path


@pytest.fixture
def show(tmp_path: Path) -> Path:
    show = tmp_path / "show"
    show.mkdir()
    (show / "xlights_rgbeffects.xml").write_text("<xrgb><settings/></xrgb>")
    return show


def use_fseq_folder(show: Path, folder: Path) -> None:
    folder.mkdir(exist_ok=True)
    (show / "xlights_rgbeffects.xml").write_text(
        f'<xrgb><settings><fseqDir value="{folder}"/></settings></xrgb>'
    )


# --- where a render writes ------------------------------------------------


def test_render_target_follows_desktop_rule(show: Path, tmp_path: Path):
    xsq = show / "Sub" / "Song.xsq"
    assert render_target(xsq, show, show) == show / "Sub" / "Song.fseq"
    other = tmp_path / "fseqs"
    other.mkdir()
    assert render_target(xsq, show, other) == other / "Song.fseq"


def test_render_target_replaces_the_fseq_xlights_reads(show: Path, tmp_path: Path):
    other = tmp_path / "fseqs"
    use_fseq_folder(show, other)
    now = time.time()
    touch(show / "Sub" / "Song.xsq", now)
    beside = touch(show / "Sub" / "Song.fseq", now - 100)

    items = select_for_render(show, out_of_date=True)["items"]

    assert items == [
        {"name": "Sub/Song", "xsq": str(show / "Sub" / "Song.xsq"), "target": str(beside)}
    ]


# --- headless helpers -----------------------------------------------------


def test_media_folder_from_prefs(tmp_path: Path, show: Path):
    media = tmp_path / "media"
    media.mkdir()
    prefs = tmp_path / "prefs"
    prefs.write_text(f"Other=1\nMediaDir={show}|/no/such|{media}\n")
    assert headless.xlights_media_folder(show, [prefs]) == str(media)
    prefs.write_text(f"MediaDir={show}\n")
    assert headless.xlights_media_folder(show, [prefs]) is None
    assert headless.xlights_media_folder(show, [tmp_path / "missing"]) is None


def test_media_folder_skips_the_show_by_another_path(tmp_path: Path, show: Path):
    media = tmp_path / "media"
    media.mkdir()
    link = tmp_path / "show-link"
    try:
        link.symlink_to(show)
    except OSError:
        pytest.skip("symlinks need extra privileges here")
    prefs = tmp_path / "prefs"
    prefs.write_text(f"MediaDir={link}|{media}\n")
    assert headless.xlights_media_folder(show, [prefs]) == str(media)


def test_plan_groups_by_output_folder():
    items = [
        {"name": "a", "xsq": "/s/a.xsq", "target": "/s/a.fseq"},
        {"name": "x/b", "xsq": "/s/x/b.xsq", "target": "/s/x/b.fseq"},
        {"name": "c", "xsq": "/s/c.xsq", "target": "/s/c.fseq"},
    ]
    groups = headless.plan_groups(items)
    assert [(g["out_dir"], [s["name"] for s in g["sequences"]]) for g in groups] == [
        (str(Path("/s")), ["a", "c"]),
        (str(Path("/s/x")), ["x/b"]),
    ]


def test_find_binary(tmp_path: Path, monkeypatch):
    fake = tmp_path / "xLights"
    fake.write_text("")
    monkeypatch.delenv("XLIGHTS_BINARY", raising=False)
    assert headless.find_xlights_binary(str(fake))[0] == str(fake)
    assert headless.find_xlights_binary(str(tmp_path / "nope")) == (None, [str(tmp_path / "nope")])
    monkeypatch.setattr(headless.sys, "platform", "linux")
    monkeypatch.setattr("shutil.which", lambda name: None)
    found, checked = headless.find_xlights_binary("")
    assert found is None and checked[-1] == "xLights on PATH"


# --- background jobs ------------------------------------------------------

FAKE_XLIGHTS = """\
#!/bin/sh
# Stands in for `xLights --headless`: writes <outputdir>/<name>.fseq per .xsq.
{trap}
out=""; files=""
while [ $# -gt 0 ]; do
  case "$1" in
    --outputdir) out="$2"; shift 2 ;;
    -s|-m) shift 2 ;;
    --headless) shift ;;
    *) files="$files
$1"; shift ;;
  esac
done
echo "$files" | while IFS= read -r f; do
  [ -z "$f" ] && continue
  sleep {delay}
  name=$(basename "$f" .xsq)
  case "$f" in
    *FAIL*) echo "Failed to load $f" >&2; continue ;;
    *CRASH*) printf 'PART' > "$out/$name.fseq"; kill -SEGV $$; exit 1 ;;
  esac
  printf 'fseq' > "$out/$name.fseq"
  echo "$out/$name.fseq     Updated in   0.010 seconds"
done
case "$files" in *FAIL*) exit 1 ;; esac
exit 0
"""


@pytest.fixture
def jobs(tmp_path: Path, monkeypatch):
    """Job tests drive real processes with a /bin/sh stand-in for xLights."""
    if not headless.JOBS_SUPPORTED:
        pytest.skip("background render jobs are POSIX-only")
    monkeypatch.setattr(headless, "JOBS_DIR", tmp_path / "jobs")
    monkeypatch.setattr(headless, "ACTIVE_FILE", tmp_path / "jobs" / "active.json")
    monkeypatch.setattr(headless, "_procs", {})
    return tmp_path / "jobs"


def fake_binary(tmp_path: Path, delay: float = 0, ignore_term: bool = False) -> str:
    path = tmp_path / f"fake-xlights-{delay}-{ignore_term}"
    script = FAKE_XLIGHTS.replace("{delay}", str(delay))
    path.write_text(script.replace("{trap}", "trap '' TERM" if ignore_term else ""))
    path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return str(path)


def plan(show: Path, rels: list[str]) -> list[dict]:
    items = []
    for rel in rels:
        xsq = touch(show / rel, time.time() - 50)
        items.append(
            {"name": rel[:-4], "xsq": str(xsq), "target": str(render_target(xsq, show, show))}
        )
    return headless.plan_groups(items)


def wait_for(job_id: str, done: set[str], timeout: float = 20) -> dict:
    deadline = time.time() + timeout
    while time.time() < deadline:
        status = headless.job_status(job_id)
        if status["status"] in done:
            return status
        time.sleep(0.1)
    raise AssertionError(f"job did not reach {done}: {status}")


def test_job_renders_each_folder_beside_its_xsq(tmp_path: Path, show: Path, jobs: Path):
    groups = plan(show, ["Top.xsq", "Sub/Inner.xsq"])
    started = headless.start_job(show, groups, fake_binary(tmp_path), None)

    status = wait_for(started["job_id"], {"done", "failed"})

    assert status["status"] == "done"
    assert sorted(status["rendered"]) == ["Sub/Inner", "Top"]
    assert (show / "Top.fseq").exists() and (show / "Sub" / "Inner.fseq").exists()
    assert not (show / "Inner.fseq").exists()
    assert [s.status for s in sequence_statuses(show)] == ["up_to_date", "up_to_date"]
    assert not headless.ACTIVE_FILE.exists()


def test_job_reports_failures(tmp_path: Path, show: Path, jobs: Path):
    groups = plan(show, ["Good.xsq", "FAIL me.xsq"])
    started = headless.start_job(show, groups, fake_binary(tmp_path), None)

    status = wait_for(started["job_id"], {"done", "failed"})

    assert status["status"] == "failed"
    assert status["rendered"] == ["Good"]
    assert status["failed"] == ["FAIL me"]
    assert "Failed to load" in status["errors"][0]["stderr_tail"]


def test_crash_mid_file_is_incomplete_and_stale(tmp_path: Path, show: Path, jobs: Path):
    groups = plan(show, ["CRASH.xsq"])
    started = headless.start_job(show, groups, fake_binary(tmp_path), None)

    status = wait_for(started["job_id"], {"done", "failed"})

    assert status["status"] == "failed"
    assert status["incomplete"] == ["CRASH"] and status["rendered"] == []
    assert [s.status for s in sequence_statuses(show)] == ["stale"]
    assert headless.job_status(started["job_id"])["incomplete"] == ["CRASH"]


def test_one_job_at_a_time_and_cancel(tmp_path: Path, show: Path, jobs: Path):
    groups = plan(show, ["One.xsq", "Two.xsq", "Three.xsq"])
    binary = fake_binary(tmp_path, delay=1)
    first = headless.start_job(show, groups, binary, None)

    second = headless.start_job(show, groups, binary, None)
    assert "error" in second

    wait_for(first["job_id"], {"running"})
    status = headless.cancel_job(first["job_id"])

    assert status["status"] == "cancelled"
    assert not status["pending"]
    assert headless.running_job() is None
    assert headless.cancel_job(first["job_id"])["status"] == "not_running"
    time.sleep(1.2)
    assert headless.job_status(first["job_id"])["elapsed_seconds"] == status["elapsed_seconds"]
    assert "error" not in headless.start_job(show, groups, fake_binary(tmp_path), None)


def test_cancel_kills_children_that_ignore_sigterm(
    tmp_path: Path, show: Path, jobs: Path, monkeypatch
):
    monkeypatch.setattr(headless, "CANCEL_GRACE_SECONDS", 1.0)
    groups = plan(show, ["One.xsq", "Two.xsq"])
    started = headless.start_job(show, groups, fake_binary(tmp_path, 3, ignore_term=True), None)
    wait_for(started["job_id"], {"running"})

    status = headless.cancel_job(started["job_id"])

    assert status["status"] == "cancelled"
    assert not headless._group_alive(started["pid"])
    assert headless.running_job() is None
    time.sleep(4)
    assert not (show / "One.fseq").exists() and not (show / "Two.fseq").exists()


def test_status_without_jobs(jobs: Path):
    assert "error" in headless.job_status()
    assert "error" in headless.cancel_job()


def test_windows_refuses_to_start_or_cancel(show: Path, monkeypatch):
    monkeypatch.setattr(headless, "JOBS_SUPPORTED", False)
    assert "Windows" in headless.start_job(show, [], "x", None)["error"]
    assert "Windows" in headless.cancel_job()["error"]


# --- a recorded pid is never trusted on its own ---------------------------


def test_finished_job_pid_reused_by_another_process(tmp_path: Path, show: Path, jobs: Path):
    started = headless.start_job(show, plan(show, ["Top.xsq"]), fake_binary(tmp_path), None)
    wait_for(started["job_id"], {"done"})
    job_dir = jobs / started["job_id"]
    other = subprocess.Popen(["sleep", "30"], start_new_session=True)
    try:
        # As if the runner died without recording an end, and its pid was reused.
        headless._write_json(job_dir / "state.json", {"status": "running", "groups": []})
        headless._write_json(job_dir / "spawn.json", {"pid": other.pid})
        headless._write_json(headless.ACTIVE_FILE, {"job_id": job_dir.name, "pid": other.pid})
        headless._procs.clear()

        assert headless.running_job() is None
        assert headless.cancel_job(job_dir.name)["status"] == "not_running"
        assert other.poll() is None
    finally:
        other.kill()
        other.wait()


def test_cancelled_job_pid_reused_by_another_group(tmp_path: Path, show: Path, jobs: Path):
    groups = plan(show, ["One.xsq", "Two.xsq"])
    started = headless.start_job(show, groups, fake_binary(tmp_path, delay=1), None)
    wait_for(started["job_id"], {"running"})
    assert headless.cancel_job(started["job_id"])["status"] == "cancelled"
    job_dir = jobs / started["job_id"]
    other = subprocess.Popen(["sleep", "30"], start_new_session=True)
    try:
        headless._write_json(job_dir / "spawn.json", {"pid": other.pid})
        headless._procs.clear()

        assert not headless._job_running(job_dir)
        assert headless.cancel_job()["status"] == "not_running"
        assert other.poll() is None
    finally:
        other.kill()
        other.wait()


def test_later_renders_do_not_change_an_ended_job(tmp_path: Path, show: Path, jobs: Path):
    groups = plan(show, ["Good.xsq", "FAIL me.xsq"])
    first = headless.start_job(show, groups, fake_binary(tmp_path), None)
    wait_for(first["job_id"], {"failed"})
    time.sleep(1.1)
    (show / "FAIL me.fseq").write_text("rendered later by the desktop app")

    status = headless.job_status(first["job_id"])

    assert status["failed"] == ["FAIL me"] and "incomplete" not in status
    assert {s.name: s.status for s in sequence_statuses(show)}["FAIL me"] == "up_to_date"


def test_cancelled_job_keeps_its_outcome_after_a_rerender(tmp_path: Path, show: Path, jobs: Path):
    groups = plan(show, ["One.xsq", "Two.xsq", "Three.xsq"])
    a = headless.start_job(show, groups, fake_binary(tmp_path, delay=1), None)
    deadline = time.time() + 20
    while not headless.job_status(a["job_id"])["rendered"] and time.time() < deadline:
        time.sleep(0.1)
    a_status = headless.cancel_job(a["job_id"])
    rest = select_for_render(show, out_of_date=True, include_never_rendered=True)["items"]
    b = headless.start_job(show, headless.plan_groups(rest), fake_binary(tmp_path), None)
    b_status = wait_for(b["job_id"], {"done"})

    assert headless.job_status(a["job_id"]) == a_status
    assert headless.job_status(b["job_id"]) == b_status
    assert {s.status for s in sequence_statuses(show)} == {"up_to_date"}


def test_unreaped_runner_does_not_block(tmp_path: Path, show: Path, jobs: Path):
    started = headless.start_job(show, plan(show, ["Top.xsq"]), fake_binary(tmp_path), None)
    runner = headless._procs.pop(started["job_id"])  # as if another server started it
    deadline = time.time() + 20
    while "Z" not in headless._ps("-o", "stat=", "-p", str(runner.pid)) and time.time() < deadline:
        time.sleep(0.1)
    try:
        assert headless.running_job() is None
        assert headless.cancel_job(started["job_id"])["status"] == "not_running"
        assert "error" not in headless.start_job(show, [], fake_binary(tmp_path), None)
    finally:
        runner.wait()


# --- selection ------------------------------------------------------------


def test_select_by_exact_name(show: Path):
    touch(show / "Sub" / "Song.xsq")
    touch(show / "Top.xsq")
    chosen = select_for_render(show, ["Sub/Song", "Top", "Top"])
    assert [i["name"] for i in chosen["items"]] == ["Sub/Song", "Top"]
    assert chosen["items"][0]["target"] == str(show / "Sub" / "Song.fseq")
    for wrong in ["Sub/Song.xsq", "sub/song", "Nope"]:
        assert wrong in select_for_render(show, ["Top", wrong])["error"]
    assert "error" in select_for_render(show)


def test_select_refuses_two_sequences_sharing_an_fseq(show: Path, tmp_path: Path):
    use_fseq_folder(show, tmp_path / "fseqs")
    touch(show / "2023" / "Jingle.xsq")
    touch(show / "2024" / "Jingle.xsq")

    result = select_for_render(show, out_of_date=True, include_never_rendered=True)

    assert "2023/Jingle, 2024/Jingle" in result["error"]
    assert len(select_for_render(show, ["2024/Jingle"])["items"]) == 1


def test_select_refuses_targets_differing_only_by_case(show: Path, tmp_path: Path):
    use_fseq_folder(show, tmp_path / "fseqs")
    touch(show / "2023" / "Jingle.xsq")
    touch(show / "2024" / "jingle.xsq")

    result = select_for_render(show, out_of_date=True, include_never_rendered=True)

    assert "2023/Jingle, 2024/jingle" in result["error"]


def test_select_out_of_date_reports_excluded_never_rendered(show: Path):
    now = time.time()
    touch(show / "Stale.xsq", now)
    touch(show / "Stale.fseq", now - 100)
    touch(show / "Never.xsq", now)
    touch(show / "Fresh.xsq", now - 100)
    touch(show / "Fresh.fseq", now)

    only_stale = select_for_render(show, out_of_date=True)
    assert [i["name"] for i in only_stale["items"]] == ["Stale"]
    assert only_stale["never_rendered_excluded"] == 1

    both = select_for_render(show, out_of_date=True, include_never_rendered=True)
    assert [i["name"] for i in both["items"]] == ["Never", "Stale"]
    assert both["never_rendered_excluded"] == 0


def test_render_sequences_tool_reports_missing_binary(show: Path, monkeypatch):
    from xlights_mcp import server
    from xlights_mcp.config import ServerConfig

    touch(show / "Top.xsq")
    config = ServerConfig(
        show_folders={"t": str(show)}, active_show="t", xlights_binary=str(show / "no-xlights")
    )
    monkeypatch.setattr(server, "get_config", lambda: config)
    monkeypatch.delenv("XLIGHTS_BINARY", raising=False)

    result = server.render_sequences(sequence_names=["Top"], dry_run=False)

    assert result["xlights_binary"] is None
    assert str(show / "no-xlights") in result["error"]
    assert result["sequences"] == [{"name": "Top", "writes": str(show / "Top.fseq")}]


# --- jobs started from other processes ------------------------------------

START_IN_CHILD = """
import sys, time
from pathlib import Path
from xlights_mcp.xlights import headless
headless.JOBS_DIR = Path(sys.argv[1])
headless.ACTIVE_FILE = headless.JOBS_DIR / "active.json"
groups = [{"out_dir": sys.argv[3], "sequences": [
    {"name": n, "xsq": sys.argv[3] + "/" + n + ".xsq", "target": sys.argv[3] + "/" + n + ".fseq"}
    for n in ("One", "Two", "Three")]}]
start_at = float(sys.argv[4]) if len(sys.argv) > 4 else 0
while time.time() < start_at:
    time.sleep(0.001)
result = headless.start_job(Path(sys.argv[3]), groups, sys.argv[2], None)
print(result.get("job_id") or "refused")
"""


def start_in_child(jobs: Path, binary: str, show: Path, *extra: str) -> subprocess.Popen:
    return subprocess.Popen(
        [sys.executable, "-c", START_IN_CHILD, str(jobs), binary, str(show), *extra],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


def test_job_started_by_exited_server_can_be_seen_and_cancelled(
    tmp_path: Path, show: Path, jobs: Path
):
    for n in ("One", "Two", "Three"):
        touch(show / f"{n}.xsq", time.time() - 50)
    out, _ = start_in_child(jobs, fake_binary(tmp_path, delay=1), show).communicate(timeout=30)
    job_id = out.strip()
    assert job_id not in headless._procs  # only the pid on disk to go on

    wait_for(job_id, {"running"})
    assert headless.running_job()["job_id"] == job_id
    assert "error" in headless.start_job(show, [], fake_binary(tmp_path), None)

    status = headless.cancel_job(job_id)

    assert status["status"] == "cancelled"
    assert headless.running_job() is None


def test_simultaneous_starts_one_wins(tmp_path: Path, show: Path, jobs: Path):
    for n in ("One", "Two", "Three"):
        touch(show / f"{n}.xsq", time.time() - 50)
    binary = fake_binary(tmp_path, delay=1)
    start_at = str(time.time() + 1.5)
    children = [start_in_child(jobs, binary, show, start_at) for _ in range(2)]
    results = []
    for child in children:
        out, err = child.communicate(timeout=30)
        assert child.returncode == 0, err
        results.append(out.strip())

    assert sorted(r == "refused" for r in results) == [False, True]
    winner = next(r for r in results if r != "refused")
    headless.cancel_job(winner)


def test_runner_group_is_its_own_session(tmp_path: Path, show: Path, jobs: Path):
    started = headless.start_job(show, plan(show, ["A.xsq"]), fake_binary(tmp_path, 1), None)
    try:
        assert os.getpgid(started["pid"]) == started["pid"]
    finally:
        os.killpg(started["pid"], signal.SIGKILL)
        headless._procs[started["job_id"]].wait()
