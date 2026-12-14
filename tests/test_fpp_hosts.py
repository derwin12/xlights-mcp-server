"""Tests for choosing which FPP the fpp_* tools talk to."""

from __future__ import annotations

from pathlib import Path

import pytest

from xlights_mcp.config import FPPConfig
from xlights_mcp.fpp.hosts import resolve_fpp


@pytest.fixture
def show(tmp_path: Path) -> Path:
    show = tmp_path / "show"
    show.mkdir()
    return show


def write_networks(show: Path, controllers: list[tuple[str, str, str, str]]):
    rows = "".join(
        f'<Controller Name="{n}" Vendor="{v}" IP="{ip}" ActiveState="{a}" Type="Ethernet"/>'
        for n, v, ip, a in controllers
    )
    (show / "xlights_networks.xml").write_text(f"<Networks>{rows}</Networks>")


def test_host_argument_wins(show: Path):
    write_networks(show, [("Pi", "FPP", "10.0.0.5", "Active")])
    assert resolve_fpp(FPPConfig(), show, "10.9.9.9").host == "10.9.9.9"


def test_configured_host_beats_show(show: Path):
    write_networks(show, [("Pi", "FPP", "10.0.0.5", "Active")])
    assert resolve_fpp(FPPConfig(host="player.lan"), show).host == "player.lan"


def test_single_show_controller_used(show: Path):
    write_networks(
        show,
        [("Pi", "FPP", "10.0.0.5", "Active"), ("F16", "Falcon", "10.0.0.6", "Active")],
    )
    assert resolve_fpp(FPPConfig(), show).host == "10.0.0.5"


def test_inactive_ignored_and_none_falls_back(show: Path):
    write_networks(show, [("Pi", "FPP", "10.0.0.5", "Inactive")])
    assert resolve_fpp(FPPConfig(), show).host == "fpp.local"
    write_networks(show, [("Pi", "FPP", "MULTICAST", "Active")])
    assert resolve_fpp(FPPConfig(), show).host == "fpp.local"
    assert resolve_fpp(FPPConfig(), None).host == "fpp.local"
    assert resolve_fpp(FPPConfig(), show / "missing").host == "fpp.local"


@pytest.mark.parametrize("content", ["<Networks><Contr", ""])
def test_unparseable_networks_file_falls_back(show: Path, content: str):
    (show / "xlights_networks.xml").write_text(content)
    assert resolve_fpp(FPPConfig(), show).host == "fpp.local"


def test_several_controllers_is_an_error(show: Path):
    write_networks(
        show, [("Pi1", "FPP", "10.0.0.5", "Active"), ("Pi2", "FPP", "10.0.0.7", "Active")]
    )
    result = resolve_fpp(FPPConfig(), show)
    assert isinstance(result, dict) and "error" in result
    assert [c["ip"] for c in result["fpp_controllers"]] == ["10.0.0.5", "10.0.0.7"]


def test_port_and_timeout_kept(show: Path):
    write_networks(show, [("Pi", "FPP", "10.0.0.5", "Active")])
    picked = resolve_fpp(FPPConfig(port=8080, timeout=3.0), show)
    assert (picked.host, picked.port, picked.timeout) == ("10.0.0.5", 8080, 3.0)
