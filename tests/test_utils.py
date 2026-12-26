import os
import sys
from pathlib import Path

import pytest

from findpython.utils import WINDOWS, is_store_placeholder, looks_like_python

matrix = [
    ("python", True),
    ("python3", True),
    ("python38", True),
    ("python3.8", True),
    ("python3.10", True),
    ("python310", True),
    ("python3.6m", True),
    ("python3.6.8m", False),
    ("anaconda3.3", True),
    ("python-3.8.10", False),
    ("unknown-2.0.0", False),
    ("python3.8.unknown", False),
    ("python38.bat", WINDOWS),
    ("python38.exe", WINDOWS),
    ("python38.sh", not WINDOWS),
    ("python38.csh", not WINDOWS),
]


@pytest.mark.parametrize("name, expected", matrix)
def test_looks_like_python(name, expected):
    assert looks_like_python(name) == expected


# Windows usually has this directory, also if WindowsApps itself has a real python.exe
APP_INSTALLER = Path(
    os.getenv("LOCALAPPDATA", ""),
    "Microsoft/WindowsApps/Microsoft.DesktopAppInstaller_8wekyb3d8bbwe",
)


@pytest.mark.skipif(not APP_INSTALLER.exists(), reason="App Installer isn't installed")
@pytest.mark.parametrize("name, expected", [("python.exe", True), ("winget.exe", False)])
def test_is_store_placeholder(name, expected):
    assert is_store_placeholder(str(APP_INSTALLER / name)) == expected


def test_is_not_store_placeholder(tmp_path):
    assert not is_store_placeholder(sys.executable)
    assert not is_store_placeholder(str(tmp_path / "missing.exe"))
