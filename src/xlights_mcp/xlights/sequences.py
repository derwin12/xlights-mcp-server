"""Find a show's sequences and their .fseq files, following xLights' own rules.

xLights looks for a sequence's .fseq next to the .xsq first, then in the show's
FSEQ folder (``SequenceFile::GetFSEQForXSQ``). That rule is mirrored here so
that "rendered" and "out of date" mean the same thing they do in xLights.
"""

from __future__ import annotations

import os
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass
class SequenceStatus:
    """A sequence and the state of its rendered .fseq."""

    name: str  # path relative to the show folder, no extension, "/" separators
    path: Path
    modified: float
    fseq_path: Path | None  # existing .fseq, if any
    fseq_modified: float | None

    @property
    def status(self) -> str:
        if self.fseq_modified is None:
            return "never_rendered"
        if self.fseq_modified >= self.modified:
            return "up_to_date"
        return "stale"

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "path": str(self.path),
            "fseq_status": self.status,
            "modified": _iso(self.modified),
            "fseq_path": str(self.fseq_path) if self.fseq_path else None,
            "last_rendered": _iso(self.fseq_modified) if self.fseq_modified else None,
        }


def _iso(ts: float) -> str:
    return datetime.fromtimestamp(ts).isoformat(timespec="seconds")


def _skip_dir(name: str) -> bool:
    # xLights' batch render skips backup folders and macOS "._" metadata.
    return name.startswith(".") or name.lower().startswith("backup")


def _skip_file(rel: str, name: str) -> bool:
    return name.startswith("._") or "xlights_" in rel


def sequence_name(show_path: Path, xsq: Path) -> str:
    """Name a sequence by its path relative to the show folder, minus .xsq."""
    return xsq.relative_to(show_path).with_suffix("").as_posix()


def scan_sequences(show_path: Path) -> list[Path]:
    """Every .xsq under the show folder, sorted by relative path."""
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(show_path):
        dirnames[:] = [d for d in dirnames if not _skip_dir(d)]
        for fname in filenames:
            if not fname.lower().endswith(".xsq"):
                continue
            full = Path(dirpath) / fname
            rel = full.relative_to(show_path).as_posix()
            if _skip_file(rel, fname):
                continue
            found.append(full)
    return sorted(found, key=lambda p: p.relative_to(show_path).as_posix().lower())


def fseq_folder(show_path: Path) -> Path:
    """The show's FSEQ folder: the ``fseqDir`` setting if it exists, else the show folder."""
    rgb = show_path / "xlights_rgbeffects.xml"
    try:
        root = ET.parse(rgb).getroot()
    except (OSError, ET.ParseError):
        return show_path
    setting = root.find("settings/fseqDir")
    value = setting.get("value", "") if setting is not None else ""
    if value and Path(value).is_dir():
        return Path(value)
    return show_path


def _same_dir(a: Path, b: Path) -> bool:
    try:
        return a.samefile(b)
    except OSError:
        return os.path.normpath(a) == os.path.normpath(b)


def find_fseq(xsq: Path, fseq_dir: Path, show_path: Path) -> Path | None:
    """The .fseq xLights would read for this sequence, if one exists.

    xLights also tries ``<FSEQ folder>/<name>.fseq``. When the FSEQ folder is the
    show folder, xLights writes every .fseq beside its .xsq, so a same-named file
    in the show root belongs to the top-level sequence and is not used here.
    """
    beside = xsq.with_suffix(".fseq")
    if beside.is_file():
        return beside
    if _same_dir(fseq_dir, show_path):
        return None
    flat = fseq_dir / beside.name
    if flat.is_file():
        return flat
    return None


def folder_prefix(show_path: Path, folder: str | None) -> str | None:
    """Normalise a folder filter to a lower-case path relative to the show.

    "" means the whole show. "/" and "\\" both separate, "." and repeated
    separators are dropped, and an absolute path inside the show is made
    relative. A leading "/" that is not a real path outside the show is read
    as relative to the show. Returns None for a real folder outside the show.
    """
    if not folder:
        return ""
    text = folder.strip().replace("\\", "/")
    path = Path(text)
    if path.is_absolute() and text.strip("/"):
        try:
            text = path.relative_to(show_path).as_posix()
        except ValueError:
            if path.exists():
                return None
    parts = [p for p in text.split("/") if p not in ("", ".")]
    return "/".join(parts).lower()


def _matches(name: str, prefix: str, name_contains: str | None) -> bool:
    if prefix:
        parent = name.rsplit("/", 1)[0].lower() if "/" in name else ""
        if parent != prefix and not parent.startswith(prefix + "/"):
            return False
    return not name_contains or name_contains.lower() in name.lower()


def sequence_statuses(
    show_path: Path,
    folder: str | None = None,
    name_contains: str | None = None,
) -> list[SequenceStatus]:
    """Render status of every sequence in the show, optionally filtered.

    Args:
        folder: Only sequences in this folder (relative to the show) or below it.
            Use "" or None for the whole show.
        name_contains: Case-insensitive text the sequence name must contain.

    A .xsq that can't be read (a dangling link, say) is left out rather than
    failing the whole listing.
    """
    prefix = folder_prefix(show_path, folder)
    if prefix is None:
        return []
    fseq_dir = fseq_folder(show_path)
    result = []
    for xsq in scan_sequences(show_path):
        name = sequence_name(show_path, xsq)
        if not _matches(name, prefix, name_contains):
            continue
        try:
            modified = xsq.stat().st_mtime
        except OSError:
            continue
        fseq = find_fseq(xsq, fseq_dir, show_path)
        try:
            fseq_modified = fseq.stat().st_mtime if fseq else None
        except OSError:
            fseq, fseq_modified = None, None
        result.append(
            SequenceStatus(
                name=name,
                path=xsq,
                modified=modified,
                fseq_path=fseq,
                fseq_modified=fseq_modified,
            )
        )
    return result
