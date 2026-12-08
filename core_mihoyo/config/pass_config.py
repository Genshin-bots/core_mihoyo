"""米游社验证码配置（原址复用 data/configs/pass_config.json，归属 core_mihoyo 插件页）。"""

from __future__ import annotations

from typing import Dict

from gsuid_core.data_store import CONFIGS_PATH
from gsuid_core.utils.plugins_config.models import GSC, GsStrConfig, GsBoolConfig
from gsuid_core.utils.plugins_config.gs_config import (
    StringConfig,
    all_config_list,
    core_plugins_config,
)

PASS_CONIFG_DEFAULT: Dict[str, GSC] = {
    "_pass_API": GsStrConfig(
        "神奇API",
        "设置某种神奇的API",
        "",
    ),
    "CaptchaPass": GsBoolConfig(
        "失效项",
        "该选项已经无效且可能有一定危险性...",
        False,
    ),
    "MysPass": GsBoolConfig(
        "无效项",
        "该选项已经无效且可能有一定危险性...",
        False,
    ),
}

# 若热安装前框架已惰性注册旧入口，交接所有权避免 WebConsole 出现双份配置。
all_config_list.pop("GsCore验证配置", None)

pass_config = StringConfig(
    "CoreMihoyo验证配置",
    CONFIGS_PATH / "pass_config.json",
    PASS_CONIFG_DEFAULT,
)
pass_config.migrate_from(core_plugins_config)
