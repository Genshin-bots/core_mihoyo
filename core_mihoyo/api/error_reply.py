"""core_mihoyo 公开米游社错误码与提示门面。"""

from __future__ import annotations

from gsuid_core.utils.error_reply import draw_error_img

from ..error_reply import (
    CK_HINT,
    SK_HINT,
    MYS_HINT,
    UID_HINT,
    CHAR_HINT,
    ERROR_CODE,
    UPDATE_HINT,
    VERIFY_HINT,
    get_error,
    error_dict,
    get_error_img,
    get_error_type,
)

__all__ = [
    "CHAR_HINT",
    "CK_HINT",
    "ERROR_CODE",
    "MYS_HINT",
    "SK_HINT",
    "UID_HINT",
    "UPDATE_HINT",
    "VERIFY_HINT",
    "draw_error_img",
    "error_dict",
    "get_error",
    "get_error_img",
    "get_error_type",
]
