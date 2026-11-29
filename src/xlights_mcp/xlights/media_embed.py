"""Embed a sequence's media files (pictures, SVGs, shaders, text files) into the .xsq.

xLights keeps a <SequenceMedia> block in each sequence. An entry with a <Data> child
holding the file's base64 bytes is "embedded": xLights uses those bytes instead of
reading the file from disk, so the sequence works on any machine / in any package.

    <SequenceMedia>
      <Image path="Images/star.png"><Data>iVBORw0KGgo...</Data></Image>
      <SVG path="C:/Show/logo.svg"><Data>...</Data></SVG>
    </SequenceMedia>

The ``path`` is the key: it must equal the effect's filename setting exactly
(xLights SequenceMedia::FindEmbeddedKey), so we key every entry by the setting value
as written. The bytes are the raw file contents (AddEmbeddedImageFromFile), so GIFs
keep all their frames.

Videos, audio and Glediator files can't be embedded by xLights and are skipped.
"""

from __future__ import annotations

import base64
import logging
import os
import xml.etree.ElementTree as ET
from pathlib import Path

from xlights_mcp.xlights.xsq_editor import _backup_and_write

logger = logging.getLogger(__name__)

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".tif", ".tiff", ".ico"}
SVG_EXTS = {".svg"}
SHADER_EXTS = {".fs", ".glsl"}
TEXT_SETTING_KEYS = {"E_FILEPICKERCTRL_Text_File"}

# kind -> SequenceMedia element name
KIND_TAGS = {"image": "Image", "svg": "SVG", "shader": "Shader", "text": "TextFile"}
TAG_KINDS = {v: k for k, v in KIND_TAGS.items()}


def _norm(key: str) -> str:
    """xLights matches media keys with either path separator (FindAnySeparator)."""
    return key.replace("\\", "/")


def _kind_for(setting_key: str, value: str) -> str | None:
    if not value.strip():
        return None
    ext = os.path.splitext(value)[1].lower()
    if ext in IMAGE_EXTS:
        return "image"
    if ext in SVG_EXTS:
        return "svg"
    if ext in SHADER_EXTS:
        return "shader"
    if setting_key in TEXT_SETTING_KEYS:
        return "text"
    return None


def _parse_settings(settings: str) -> list[tuple[str, str]]:
    """Split an EffectDB settings string into (key, value) pairs (commas escaped as &comma;)."""
    pairs = []
    for part in settings.split(","):
        if "=" not in part:
            continue
        k, v = part.split("=", 1)
        pairs.append((k, v.replace("&comma;", ",")))
    return pairs


def _resolve_file(ref: str, show_path: Path | None, xsq_path: Path) -> Path | None:
    """Find the file a media reference points at, the way xLights' FixFile would."""
    if not ref:
        return None
    p = Path(ref.replace("\\", os.sep).replace("/", os.sep))
    bases = [b for b in (show_path, xsq_path.parent) if b]
    candidates = [p] if p.is_absolute() else [b / p for b in bases]
    for c in candidates:
        if c.is_file():
            return c
    # Fall back to the same file name anywhere in the show folder (sequence moved
    # from another machine / show folder).
    name = p.name
    for base in bases:
        try:
            for hit in base.rglob(name):
                if hit.is_file():
                    return hit
        except OSError:
            continue
    return None


def embed_sequence_media(
    xsq_path: Path,
    show_path: Path | None = None,
    kinds: list[str] | None = None,
    dry_run: bool = False,
) -> dict:
    """Embed every media file the sequence references into its <SequenceMedia> block."""
    wanted = set(kinds) if kinds else set(KIND_TAGS)
    bad = wanted - set(KIND_TAGS)
    if bad:
        return {"error": f"Unknown kinds {sorted(bad)}; use any of {sorted(KIND_TAGS)}"}

    tree = ET.parse(xsq_path)
    root = tree.getroot()
    media = root.find("SequenceMedia")

    # normalised key -> (key as written, kind, existing element or None)
    refs: dict[str, tuple[str, str, ET.Element | None]] = {}
    already: list[str] = []

    if media is not None:
        for el in media:
            kind = TAG_KINDS.get(el.tag)
            key = el.get("path", "")
            if not kind or not key:
                continue
            if el.find("Data") is not None or el.find("Frame") is not None:
                already.append(key)
                refs[_norm(key)] = (key, kind, None)  # marks as handled
                continue
            if kind in wanted:
                refs[_norm(key)] = (key, kind, el)

    db = root.find("EffectDB")
    if db is not None:
        for eff in db:
            for k, v in _parse_settings(eff.text or ""):
                kind = _kind_for(k, v)
                if kind and kind in wanted and _norm(v) not in refs:
                    refs[_norm(v)] = (v, kind, None)

    embedded, missing = [], []
    total_bytes = 0
    done = {_norm(k) for k in already}
    for nkey, (key, kind, el) in refs.items():
        if nkey in done:
            continue
        src = _resolve_file(key, show_path, xsq_path)
        if src is None:
            missing.append({"path": key, "kind": kind})
            continue
        data = src.read_bytes()
        total_bytes += len(data)
        embedded.append({"path": key, "kind": kind, "source": str(src), "bytes": len(data)})
        if dry_run:
            continue
        if media is None:
            media = ET.SubElement(root, "SequenceMedia")
        if el is None:
            el = ET.SubElement(media, KIND_TAGS[kind], path=key)
        ET.SubElement(el, "Data").text = base64.b64encode(data).decode("ascii")

    result = {
        "sequence": str(xsq_path),
        "dry_run": dry_run,
        "embedded_count": len(embedded),
        "embedded": embedded,
        "already_embedded": already,
        "missing": missing,
        "added_bytes": total_bytes,
    }
    if embedded and not dry_run:
        backup = _backup_and_write(tree, xsq_path)
        result["backup"] = str(backup)
        result["note"] = (
            "If this sequence is open in xLights, close it without saving and reopen it "
            "to pick up the embedded media (saving the open copy would overwrite this)."
        )
    return result
