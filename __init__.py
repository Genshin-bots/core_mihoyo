"""core_mihoyo — GsCore 米哈游基础设施元插件顶层入口。"""

from __future__ import annotations

import sys

_LOADER_INNER = "plugins.core_mihoyo.core_mihoyo"
_SHORT_INNER = "core_mihoyo.core_mihoyo"
if _LOADER_INNER in sys.modules and _SHORT_INNER not in sys.modules:
    _loaded = sys.modules[_LOADER_INNER]
    if "_core_mihoyo_inner_ready" in _loaded.__dict__:
        sys.modules[_SHORT_INNER] = _loaded

from .core_mihoyo import api as api  # noqa: E402, F401
from .core_mihoyo.version import __version__ as __version__  # noqa: E402, F401

__all__ = ["__version__", "api"]
