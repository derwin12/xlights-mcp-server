"""Layout profile: role proposal from a small layout, base-map generation and saved-profile lookups."""

import json
from pathlib import Path

from xlights_mcp.xlights.layout_profile import (
    load_profile, profile_to_base_map, propose_profile, role_models, save_profile)

LAYOUT = """<?xml version="1.0" encoding="UTF-8"?>
<xrgb>
 <models>
  <model name="Big Tree" DisplayAs="Tree" NumStrings="16" NodesPerString="100" StrandsPerString="2" WorldPosX="0"/>
  <model name="Tree Topper" DisplayAs="Star" NumStrings="1" NodesPerString="100" WorldPosX="5"/>
  <model name="Yard Star" DisplayAs="Star" NumStrings="1" NodesPerString="60" WorldPosX="300"/>
  <model name="Garage Matrix" DisplayAs="Matrix" NumStrings="8" NodesPerString="512" StrandsPerString="4"
         Vertical="false" WorldPosX="-200"/>
  <model name="Door Panel" DisplayAs="Matrix" NumStrings="3" NodesPerString="576" StrandsPerString="16"
         Vertical="false" WorldPosX="-100"/>
  <model name="P5 Sign" DisplayAs="Matrix" NumStrings="1" NodesPerString="4096" StrandsPerString="32"
         Vertical="false" WorldPosX="100"/>
  <model name="Arch 1" DisplayAs="Arches" NumArches="1" NodesPerArch="50" WorldPosX="-50"/>
  <model name="Arch 2" DisplayAs="Arches" NumArches="1" NodesPerArch="50" WorldPosX="50"/>
  <model name="Roof Line" DisplayAs="Single Line" NumStrings="1" NodesPerString="300"/>
  <model name="Eave Left" DisplayAs="Single Line" NumStrings="1" NodesPerString="100"/>
  <model name="Bulb Left" DisplayAs="Custom" CustomWidth="20" CustomHeight="30" PixelCount="100" WorldPosX="-10">
   <faceInfo Name="Bulb Face" Type="NodeRange"/>
  </model>
  <model name="Singing Male" DisplayAs="Custom" CustomWidth="20" CustomHeight="30" PixelCount="100" WorldPosX="10">
   <faceInfo Name="Bulb Face" Type="NodeRange"/>
  </model>
  <model name="MH-1" DisplayAs="DmxMovingHeadAdv"/>
  <model name="Spare Line" DisplayAs="Single Line" NumStrings="1" NodesPerString="50"/>
 </models>
 <modelGroups>
  <modelGroup name="Arches" models="Arch 1,Arch 2"/>
  <modelGroup name="House Outline" models="Roof Line,Eave Left"/>
  <modelGroup name="All Props" models="Arches,House Outline,Big Tree,Yard Star"/>
 </modelGroups>
</xrgb>
"""


def _show(tmp_path: Path) -> Path:
    (tmp_path / "xlights_rgbeffects.xml").write_text(LAYOUT, encoding="utf-8")
    return tmp_path


def test_roles_from_type_size_and_name(tmp_path):
    prof = propose_profile(_show(tmp_path))
    r = prof["roles"]
    assert r["mega_tree"][0] == {"name": "Big Tree", "grid": [32, 50]}
    assert r["topper"][0]["name"] == "Tree Topper"  # nearest the tree, not the bigger yard star
    assert r["matrix_lyrics"][0]["name"] == "P5 Sign"
    assert r["matrix_story"][0] == {"name": "Garage Matrix", "grid": [128, 32]}
    assert r["matrix_video"][0]["name"] == "Door Panel"
    assert r["arches"] == ["Arches"] and r["outline"] == ["House Outline"]
    assert r["moving_heads"] == ["MH-1"]
    assert r["whole_house"] == "All Props"
    assert {s["name"]: s["voice"] for s in r["singers"]} == {"Bulb Left": "all", "Singing Male": "male"}
    assert "Spare Line" in prof["unassigned"]


def test_base_map_drops_missing_roles_and_never_guesses(tmp_path):
    base, dropped = profile_to_base_map(propose_profile(_show(tmp_path)))
    assert base["Mega Tree"] == "Big Tree" and base["House Outline"] == "House Outline"
    assert base["Singing bulb Red (Left)"] == "Bulb Left" and base["Singing Tree Male"] == "Singing Male"
    assert "Pixel Forest" not in base and any(d.startswith("Pixel Forest") for d in dropped)
    assert any(d.startswith("Singing Tree Female") for d in dropped)


def test_saved_profile_answers_role_lookups(tmp_path):
    show = _show(tmp_path)
    assert role_models(show, "arches", default=["Old Arches"]) == ["Old Arches"]
    prof = propose_profile(show)
    prof["roles"]["arches"] = ["Arch 1", "Arch 2"]
    prof["skip"] = ["Arch 2"]
    save_profile(show, prof)
    assert load_profile(show)["roles"]["arches"] == ["Arch 1", "Arch 2"]
    assert role_models(show, "arches") == ["Arch 1"]
    assert role_models(show, "mega_tree") == ["Big Tree"]
    assert json.loads((show / "layout_profile.json").read_text())["skip"] == ["Arch 2"]
