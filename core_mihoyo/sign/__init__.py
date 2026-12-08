"""米游社每日签到模块。"""

from .sign import (
    GAME_NAME_MAP,
    sign_in,
    daily_sign,
    sign_error,
    single_daily_sign,
)

__all__ = [
    "GAME_NAME_MAP",
    "daily_sign",
    "sign_error",
    "sign_in",
    "single_daily_sign",
]
