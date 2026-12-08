"""米哈游表的幂等增量列迁移钩子。"""

from __future__ import annotations

from gsuid_core.server import on_core_start_before
from gsuid_core.utils.database.bind import run_migration_statements
from gsuid_core.utils.database.base_models import async_maker

MIHOYO_MIGRATIONS: list[str] = [
    "ALTER TABLE gsbind ADD COLUMN pp_uid VARCHAR DEFAULT NULL;",
    "ALTER TABLE gsuser ADD COLUMN pp_uid VARCHAR DEFAULT NULL;",
]


@on_core_start_before(priority=-80)
async def migrate_mihoyo_tables() -> None:
    await run_migration_statements(async_maker, MIHOYO_MIGRATIONS)
