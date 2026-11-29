"""Tests for embedding a sequence's media files into <SequenceMedia>."""

from __future__ import annotations

import base64
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from xlights_mcp.xlights.media_embed import embed_sequence_media

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFBQIAX8jx0gAAAABJRU5ErkJggg=="
)


@pytest.fixture
def show(tmp_path) -> Path:
    (tmp_path / "Images").mkdir()
    (tmp_path / "Images" / "star.png").write_bytes(PNG)
    (tmp_path / "Images" / "moved.png").write_bytes(PNG + b"x")
    (tmp_path / "logo.svg").write_text("<svg xmlns='http://www.w3.org/2000/svg'/>")
    (tmp_path / "clip.mp4").write_bytes(b"video")
    (tmp_path / "Song.xsq").write_text(
        f"""<?xml version="1.0" encoding="UTF-8"?>
<xsequence>
  <EffectDB>
    <Effect>E_TEXTCTRL_Pictures_Filename=Images/star.png,E_SLIDER_Pictures_Speed=10</Effect>
    <Effect>E_TEXTCTRL_Pictures_Filename=D:\\OldShow\\Pics\\moved.png</Effect>
    <Effect>E_FILEPICKERCTRL_SVG={tmp_path / 'logo.svg'}</Effect>
    <Effect>E_FILEPICKERCTRL_Video_Filename=clip.mp4</Effect>
    <Effect>E_TEXTCTRL_Pictures_Filename=Images/gone.png</Effect>
  </EffectDB>
  <SequenceMedia>
    <Image path="Images/done.png"><Data>AAAA</Data></Image>
  </SequenceMedia>
</xsequence>
""",
        encoding="UTF-8",
    )
    return tmp_path


def _media(xsq: Path) -> dict[str, ET.Element]:
    root = ET.parse(xsq).getroot()
    return {el.get("path"): el for el in root.find("SequenceMedia")}


def test_embeds_images_and_svg_keyed_by_setting(show):
    xsq = show / "Song.xsq"
    result = embed_sequence_media(xsq, show_path=show)

    assert result["embedded_count"] == 3
    assert Path(result["backup"]).exists()
    assert [m["path"] for m in result["missing"]] == ["Images/gone.png"]
    assert result["already_embedded"] == ["Images/done.png"]

    media = _media(xsq)
    star = media["Images/star.png"]
    assert star.tag == "Image"
    assert base64.b64decode(star.find("Data").text) == PNG
    # moved file is found by name in the show folder, but keyed by the original setting
    assert base64.b64decode(media["D:\\OldShow\\Pics\\moved.png"].find("Data").text) == PNG + b"x"
    assert media[str(show / "logo.svg")].tag == "SVG"
    assert "clip.mp4" not in media
    assert media["Images/done.png"].find("Data").text == "AAAA"


def test_dry_run_and_kind_filter_do_not_write(show):
    xsq = show / "Song.xsq"
    before = xsq.read_text(encoding="UTF-8")
    result = embed_sequence_media(xsq, show_path=show, kinds=["svg"], dry_run=True)
    assert [m["kind"] for m in result["embedded"]] == ["svg"]
    assert xsq.read_text(encoding="UTF-8") == before


def test_embeds_existing_unembedded_entry_in_place(show):
    xsq = show / "Song.xsq"
    text = xsq.read_text(encoding="UTF-8").replace(
        "</SequenceMedia>", '<Image path="Images/star.png" />\n  </SequenceMedia>'
    )
    xsq.write_text(text, encoding="UTF-8")
    embed_sequence_media(xsq, show_path=show, kinds=["image"])
    root = ET.parse(xsq).getroot()
    stars = [el for el in root.find("SequenceMedia") if el.get("path") == "Images/star.png"]
    assert len(stars) == 1 and stars[0].find("Data") is not None


def test_unknown_kind_is_an_error(show):
    assert "error" in embed_sequence_media(show / "Song.xsq", kinds=["video"])


def test_existing_entry_matches_either_separator_and_empty_values_skipped(show):
    xsq = show / "Song.xsq"
    text = xsq.read_text(encoding="UTF-8").replace(
        "Images/star.png,", r"Images\star.png,"
    ).replace(
        "</EffectDB>", "<Effect>E_FILEPICKERCTRL_Text_File=</Effect>\n  </EffectDB>"
    ).replace(
        "</SequenceMedia>", '<Image path="Images/star.png"><Data>AAAA</Data></Image>\n  </SequenceMedia>'
    )
    xsq.write_text(text, encoding="UTF-8")
    result = embed_sequence_media(xsq, show_path=show, kinds=["image", "text"])
    assert r"Images\star.png" not in [e["path"] for e in result["embedded"]]
    assert [m["path"] for m in result["missing"]] == ["Images/gone.png"]
