from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import TYPE_CHECKING

import platformdirs
from platformdirs.unix import Unix

from findpython.providers.rye import RyeProvider
from findpython.utils import WINDOWS

if TYPE_CHECKING:
    if sys.version_info >= (3, 11):
        from typing import Self
    else:
        from typing_extensions import Self


class UvProvider(RyeProvider):
    @classmethod
    def create(cls) -> Self | None:
        root_str = os.getenv("UV_PYTHON_INSTALL_DIR")
        if root_str is None:
            # uv follows XDG on all Unix platforms, including macOS.
            if WINDOWS:
                data_dir = (
                    Path(platformdirs.user_data_dir("uv", appauthor=False, roaming=True))
                    / "data"
                )
            else:
                data_dir = Path(Unix("uv", appauthor=False).user_data_dir)
            root = data_dir / "python"
        else:
            root = Path(root_str).expanduser()
        return cls(root)
