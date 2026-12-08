"""Hakush 数据站 API 包装。"""

from .api import (
    HAKUSH_BASE,
    HAKUSH_CHAR_URL,
    HAKUSH_CHAR_DATA,
    HAKUSH_WEAPON_URL,
    HAKUSH_WEAPON_DATA,
)
from .request import (
    get_hakush_char_data,
    get_hakush_char_list,
    get_hakush_weapon_data,
    get_hakush_weapon_list,
)

__all__ = [
    "HAKUSH_BASE",
    "HAKUSH_CHAR_DATA",
    "HAKUSH_CHAR_URL",
    "HAKUSH_WEAPON_DATA",
    "HAKUSH_WEAPON_URL",
    "get_hakush_char_data",
    "get_hakush_char_list",
    "get_hakush_weapon_data",
    "get_hakush_weapon_list",
]
