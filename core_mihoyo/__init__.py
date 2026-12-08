"""core_mihoyo 内层包入口。

遵循 GsCore 嵌套元插件加载规范：先声明 Plugins，再按确定顺序初始化
数据库模型/迁移/后台表、验证配置、米游社 API、登录与清缓存指令及公开门面 api。
"""

from __future__ import annotations

import sys
from types import ModuleType

from gsuid_core.sv import Plugins


def _pin_loader_ancestors() -> None:
    """补齐加载器未在 sys.modules 创建的 plugins 祖先包，保障相对导入稳定工作。"""
    parts = __name__.split(".")
    if parts[0] != "plugins":
        return
    for index in range(1, len(parts)):
        qualified = ".".join(parts[:index])
        if qualified in sys.modules:
            continue
        ancestor = ModuleType(qualified)
        ancestor.__package__ = qualified
        ancestor.__path__ = []
        sys.modules[qualified] = ancestor


_pin_loader_ancestors()

Plugins(
    name="core_mihoyo",
    force_prefix=[],
    allow_empty_prefix=True,
    alias=["mihoyo"],
)

# 固定加载顺序：模型 → 启动迁移 → 后台表 → 验证配置 → 指令与定时任务 → 公开门面
from . import api as api  # noqa: E402, F401
from .config import pass_config as _pass_config  # noqa: E402, F401
from .version import __version__ as __version__  # noqa: E402, F401
from .commands import user_login as _user_login, cache_clean as _cache_clean  # noqa: E402, F401
from .database import admin as _admin, models as _models, startup as _startup  # noqa: E402, F401

_core_mihoyo_inner_ready = True

__all__ = ["__version__", "api"]
