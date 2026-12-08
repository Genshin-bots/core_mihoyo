"""每日定时清理米游社查询缓存表 GsCache。"""

from __future__ import annotations

from gsuid_core.aps import scheduler
from gsuid_core.i18n import t
from gsuid_core.logger import logger

from ..database.models import GsUser, GsCache


@scheduler.scheduled_job("cron", hour=0, minute=2)
async def clear_mihoyo_cache() -> None:
    """每日 00:02 清理米游社查询缓存表。"""
    await GsCache.delete_all_cache(GsUser)
    logger.success(t("log.core.gscore_cache_cleanup"))
