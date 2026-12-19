"""Automatic generation must leave moving heads alone; the sequence author comes from the user's own file."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from xlights_mcp import config
from xlights_mcp.audio.analyzer import SongAnalysis
from xlights_mcp.audio.beats import BeatMap
from xlights_mcp.audio.structure import SongSection
from xlights_mcp.sequencer.engine import _generate_auto, _generate_guided_preview
from xlights_mcp.sequencer.template_engine import _is_sequenceable, map_roles
from xlights_mcp.xlights.models import LightModel, ModelGroup, ShowConfig
from xlights_mcp.xlights.xsq_writer import SequenceSpec, write_xsq

HEADS = {"MH-1", "MH-2", "MH Pan", "MH Dimmer"}


def _show(tmp_path: Path) -> ShowConfig:
    return ShowConfig(
        show_path=str(tmp_path),
        show_name="test",
        models=[
            LightModel(name="Arch 1", display_as="Arches", pixel_count=50),
            LightModel(name="Arch 2", display_as="Arches", pixel_count=50),
            LightModel(name="Window Panel", display_as="Single Line", pixel_count=50),
            LightModel(name="MH-1", display_as="DmxMovingHeadAdv"),
            LightModel(name="MH-2", display_as="DmxMovingHead"),
            LightModel(name="MH Pan", display_as="Single Line"),
            LightModel(name="MH Dimmer", display_as="Single Line"),
        ],
        model_groups=[
            ModelGroup(name="Roofline", members=["Arch 1", "MH-1", "MH-2"]),
            ModelGroup(name="Everything", members=["Arch 1", "Arch 2", "Heads"]),
            ModelGroup(name="Heads", members=["MH-1", "MH-2"]),
            ModelGroup(name="Group - Arches", members=["Arch 1", "Arch 2"]),
        ],
    )


def _analysis() -> SongAnalysis:
    beats = [i * 0.5 for i in range(40)]
    return SongAnalysis(
        file_path="song.mp3",
        file_name="song.mp3",
        duration_seconds=20.0,
        beats=BeatMap(tempo=120.0, beat_times=beats, downbeat_times=beats[::4], onset_times=beats, beats_per_bar=4),
        sections=[SongSection(label="chorus", start_time=0.0, end_time=20.0, energy_level=0.8)],
    )


@pytest.mark.parametrize("name,display,fixture", [
    ("MH-1", "DmxMovingHeadAdv", True),
    ("Skull", "DmxSkull", True),
    ("MH Tilt", "Single Line", True),
    ("Pan 2", "Single Line", True),
    ("MH Shutter", "Single Line", True),
    ("Window Panel", "Single Line", False),
    ("Left Shutter", "Poly Line", False),
    ("Arch 1", "Arches", False),
])
def test_is_dmx_fixture(name, display, fixture):
    assert LightModel(name=name, display_as=display).is_dmx_fixture is fixture


def test_auto_puts_no_effects_on_moving_heads(tmp_path):
    result = _generate_auto(_analysis(), _show(tmp_path), tmp_path / "song.mp3", None, None)
    assert result["success"] is True
    assert set(result["skipped_dmx_fixtures"]) == HEADS
    assert result["models_with_effects"] == 3
    rows = {
        e.get("name") for e in ET.parse(result["output_path"]).getroot().find("ElementEffects")
        if e.get("type") == "model" and any(x.get("name") for x in e.iter("Effect"))
    }
    assert {"Arch 1", "Arch 2", "Window Panel"} <= rows
    assert not rows & (HEADS | {"Roofline", "Everything", "Heads"})


def test_auto_reports_a_show_with_only_moving_heads(tmp_path):
    show = _show(tmp_path)
    show.models = [m for m in show.models if m.is_dmx_fixture]
    result = _generate_auto(_analysis(), show, tmp_path / "song.mp3", None, None)
    assert "moving heads" in result["error"]
    assert not list(tmp_path.glob("*.xsq"))


def test_guided_preview_does_not_offer_moving_heads(tmp_path):
    result = _generate_guided_preview(_analysis(), _show(tmp_path))
    offered = {n for names in result["models_by_category"].values() for n in names}
    assert offered == {"Arch 1", "Arch 2", "Window Panel"}


def test_template_roles_skip_heads_and_groups_holding_them(tmp_path):
    show = _show(tmp_path)
    roles, whole_house = map_roles(show)
    rows = {r for names in roles.values() for r in names}
    assert "Group - Arches" in rows
    assert not rows & (HEADS | {"Roofline", "Heads"})
    assert whole_house is None  # "Everything" reaches the heads through a nested group
    assert _is_sequenceable(show.get_model_by_name("Window Panel"))


@pytest.mark.parametrize("saved,expected", [
    (None, ("", "")),
    ({"name": "Pat", "website": "example.com"}, ("Pat", "example.com")),
])
def test_author_comes_from_the_users_file(tmp_path, monkeypatch, saved, expected):
    path = tmp_path / "author.json"
    if saved:
        path.write_text(json.dumps(saved), encoding="utf-8")
    monkeypatch.setattr(config, "AUTHOR_FILE", path)
    out = write_xsq(SequenceSpec(song_title="t", duration_ms=1000), _show(tmp_path), tmp_path / "a.xsq")
    head = ET.parse(out).getroot().find("head")
    assert (head.findtext("author") or "", head.findtext("author-website") or "") == expected
