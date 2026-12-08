"""米游社 API 单例。"""

from __future__ import annotations

from gsuid_core.utils.plugins_config.gs_config import core_plugins_config

from .mys import MysApi

gsconfig = core_plugins_config


class _MysApi(MysApi):
    def __init__(self, *args: object, **kwargs: object) -> None:
        super().__init__(*args, **kwargs)


mys_api = _MysApi()
