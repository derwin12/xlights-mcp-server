"""scripts/local_paths.py: settings win over defaults, and the author's paths are found in this computer's folders."""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import local_paths  # noqa: E402


def test_environment_and_translation(monkeypatch, tmp_path):
    monkeypatch.setenv("XLIGHTS_SHOW", str(tmp_path / "show"))
    monkeypatch.setenv("XLIGHTS_AI", str(tmp_path / "ai"))
    monkeypatch.setenv("XLIGHTS_WORK", str(tmp_path / "work"))
    try:
        p = importlib.reload(local_paths)
        assert p.SHOW == tmp_path / "show" and p.SOURCE["show"] == "environment"
        assert p.local(r"E:\2023\ShowFolder3D\Audio\a.mp3") == tmp_path / "show/Audio/a.mp3"
        assert p.local("F:/ShowFolderAI/x.story.json") == tmp_path / "ai/x.story.json"
        assert p.local("F:/ShowFolderAI/SongWork/s/cues.json") == tmp_path / "work/s/cues.json"
        assert p.local("D:/other/file") == Path("D:/other/file")
    finally:
        monkeypatch.undo()
        importlib.reload(local_paths)
