"""Tests for finding a show's sequences and the state of their .fseq files."""

from __future__ import annotations

import os
import time
from pathlib import Path

import pytest

from xlights_mcp.xlights.sequences import (
    find_fseq,
    fseq_folder,
    scan_sequences,
    sequence_name,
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


def test_scan_finds_subfolders_and_skips_backups(show: Path):
    touch(show / "Top.xsq")
    touch(show / "2024 Sequences" / "Song A.xsq")
    touch(show / "2024 Sequences" / "Deep" / "Song B.xsq")
    touch(show / "Backup" / "Old.xsq")
    touch(show / "backup_2023" / "Older.xsq")
    touch(show / ".hidden" / "Secret.xsq")
    touch(show / "2024 Sequences" / "._Song A.xsq")
    touch(show / "xlights_keybindings.xsq")
    touch(show / "Notes.txt")

    names = [sequence_name(show, p) for p in scan_sequences(show)]

    assert names == ["2024 Sequences/Deep/Song B", "2024 Sequences/Song A", "Top"]


def test_top_level_names_keep_their_old_form(show: Path):
    touch(show / "Circles.xsq")
    assert [sequence_name(show, p) for p in scan_sequences(show)] == ["Circles"]


def test_status_never_rendered_stale_and_up_to_date(show: Path):
    now = time.time()
    touch(show / "New.xsq", now)
    touch(show / "Edited.xsq", now)
    touch(show / "Edited.fseq", now - 100)
    touch(show / "Sub" / "Done.xsq", now - 100)
    touch(show / "Sub" / "Done.fseq", now)

    statuses = {s.name: s.status for s in sequence_statuses(show)}

    assert statuses == {"Edited": "stale", "New": "never_rendered", "Sub/Done": "up_to_date"}


def test_find_fseq_prefers_beside_then_fseq_folder(show: Path, tmp_path: Path):
    fseq_dir = tmp_path / "fseqs"
    xsq = touch(show / "Sub" / "Song.xsq")
    flat = touch(fseq_dir / "Song.fseq")
    assert find_fseq(xsq, fseq_dir, show) == flat
    beside = touch(show / "Sub" / "Song.fseq")
    assert find_fseq(xsq, fseq_dir, show) == beside


def test_subfolder_sequence_does_not_borrow_a_root_fseq(show: Path):
    now = time.time()
    touch(show / "Song.xsq", now - 100)
    touch(show / "Song.fseq", now)
    touch(show / "2024" / "Song.xsq", now - 100)

    statuses = {s.name: s.status for s in sequence_statuses(show)}

    assert statuses == {"2024/Song": "never_rendered", "Song": "up_to_date"}


def test_unreadable_xsq_is_skipped(show: Path):
    touch(show / "Top.xsq")
    (show / "Sub").mkdir()
    (show / "Sub" / "Moved.xsq").symlink_to(show / "Sub" / "missing.xsq")

    assert [s.name for s in sequence_statuses(show)] == ["Top"]


def test_entry_uses_fseq_status_key(show: Path):
    touch(show / "Top.xsq")
    assert sequence_statuses(show)[0].to_dict()["fseq_status"] == "never_rendered"


def test_fseq_folder_setting(show: Path, tmp_path: Path):
    assert fseq_folder(show) == show
    target = tmp_path / "fseqs"
    target.mkdir()
    (show / "xlights_rgbeffects.xml").write_text(
        f'<xrgb><settings><fseqDir value="{target}"/></settings></xrgb>'
    )
    assert fseq_folder(show) == target
    (show / "xlights_rgbeffects.xml").write_text(
        '<xrgb><settings><fseqDir value="/no/such/folder"/></settings></xrgb>'
    )
    assert fseq_folder(show) == show


def test_filters(show: Path):
    for rel in ["A.xsq", "2024/Jingle.xsq", "2024/Deep/Bells.xsq", "2024x/Other.xsq"]:
        touch(show / rel)

    def names(**kw):
        return [s.name for s in sequence_statuses(show, **kw)]

    both = ["2024/Deep/Bells", "2024/Jingle"]
    for spelling in ["2024", "2024/", "2024\\", "\\2024", "./2024", "/2024", str(show / "2024")]:
        assert names(folder=spelling) == both, spelling
    assert names(folder="2024//Deep") == ["2024/Deep/Bells"]
    assert names(folder="2024\\Deep") == ["2024/Deep/Bells"]
    everything = ["2024/Deep/Bells", "2024/Jingle", "2024x/Other", "A"]
    for spelling in ["", "/", ".", str(show)]:
        assert names(folder=spelling) == everything, spelling
    assert names(folder=str(show.parent)) == []
    assert names(name_contains="BELL") == ["2024/Deep/Bells"]
