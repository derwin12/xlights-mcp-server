"""Decide which FPP the fpp_* tools talk to."""

from __future__ import annotations

import logging
import xml.etree.ElementTree as ET
from pathlib import Path

from xlights_mcp.config import FPPConfig

logger = logging.getLogger(__name__)

DEFAULT_FPP_HOST = FPPConfig().host


def show_fpp_controllers(show_path: Path | None) -> list[dict]:
    """Controllers in the show that xLights marks as FPP (Vendor="FPP") and have an IP.

    "MULTICAST" (an E1.31 multicast controller) is not an address and is skipped,
    as xLights' own FPP code does. FPP-based boards sold under another vendor's
    name are not included. A networks file that can't be read or parsed counts as no FPP controllers, so
    the fpp_* tools fall back to fpp.local instead of failing.
    """
    if show_path is None:
        return []
    from xlights_mcp.xlights.show import load_show_controllers

    try:
        controllers = load_show_controllers(show_path)
    except (OSError, ET.ParseError) as e:
        logger.warning(f"Could not read FPP controllers from {show_path}: {e}")
        return []
    return [
        {"name": c.name, "ip": c.ip, "model": c.model}
        for c in controllers
        if c.vendor == "FPP"
        and c.ip
        and c.ip.upper() != "MULTICAST"
        and c.active_state != "Inactive"
    ]


def resolve_fpp(
    base: FPPConfig, show_path: Path | None, host: str | None = None
) -> FPPConfig | dict:
    """Pick the FPP to use.

    Order: the ``host`` argument; a host set in config.json (anything other than
    the default "fpp.local"); the show's only FPP controller; the default
    "fpp.local". With several FPP controllers in the show and no host given,
    returns an error dict listing them so the caller can choose.
    """
    if host:
        return base.model_copy(update={"host": host})
    if base.host != DEFAULT_FPP_HOST:
        return base
    fpps = show_fpp_controllers(show_path)
    if len(fpps) == 1:
        return base.model_copy(update={"host": fpps[0]["ip"]})
    if len(fpps) > 1:
        return {
            "error": "The show has more than one FPP controller.",
            "fpp_controllers": fpps,
            "action_required": "Ask the user which FPP to use, then call again with host set to its IP.",
        }
    return base
