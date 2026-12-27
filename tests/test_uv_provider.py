from pathlib import Path

import platformdirs
import pytest
from platformdirs.macos import MacOS
from platformdirs.unix import Unix
from platformdirs.windows import Windows

from findpython.providers import uv
from findpython.providers.uv import UvProvider


@pytest.mark.parametrize("platform", [MacOS, Unix, Windows])
def test_uv_default_install_directory(platform, monkeypatch, tmp_path):
    monkeypatch.setattr(platformdirs, "PlatformDirs", platform)
    monkeypatch.setattr(uv, "WINDOWS", platform is Windows, raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.setattr(
        "platformdirs.windows.get_win_folder",
        {"CSIDL_APPDATA": str(tmp_path / "roaming")}.__getitem__,
    )
    monkeypatch.delenv("XDG_DATA_HOME", raising=False)
    monkeypatch.delenv("UV_PYTHON_INSTALL_DIR", raising=False)
    if platform is Windows:
        expected = tmp_path / "roaming/uv/data/python"
    else:
        expected = tmp_path / ".local/share/uv/python"
    assert UvProvider.create().root == expected


@pytest.mark.parametrize("platform", [MacOS, Unix])
def test_uv_xdg_data_directory(platform, monkeypatch, tmp_path):
    monkeypatch.setattr(platformdirs, "PlatformDirs", platform)
    monkeypatch.setattr(uv, "WINDOWS", False, raising=False)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "custom data"))
    monkeypatch.delenv("UV_PYTHON_INSTALL_DIR", raising=False)
    assert UvProvider.create().root == tmp_path / "custom data/uv/python"


@pytest.mark.parametrize("windows", [False, True])
@pytest.mark.parametrize("directory", ["~/custom python", "relative/python"])
def test_uv_explicit_install_directory(windows, directory, monkeypatch, tmp_path):
    monkeypatch.setattr(uv, "WINDOWS", windows, raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.setenv("UV_PYTHON_INSTALL_DIR", directory)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "ignored"))
    assert UvProvider.create().root == Path(directory).expanduser()
