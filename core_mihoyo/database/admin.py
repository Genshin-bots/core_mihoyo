"""米哈游 4 张后台管理表（注册在 core_mihoyo 插件页下，复用原有数据库表）。"""

from __future__ import annotations

from gsuid_core.webconsole.mount_app import PageSchema, GsAdminModel, site

from .models import GsBind, GsPush, GsUser, GsCache


class CKAdmin(GsAdminModel):
    pk_name = "id"
    page_schema = PageSchema(label="CK管理", icon="fa fa-database")
    model = GsUser


class PushAdmin(GsAdminModel):
    pk_name = "id"
    page_schema = PageSchema(label="推送管理", icon="fa fa-bullhorn")
    model = GsPush


class CacheAdmin(GsAdminModel):
    pk_name = "id"
    page_schema = PageSchema(label="缓存管理", icon="fa fa-recycle")
    model = GsCache


class BindAdmin(GsAdminModel):
    pk_name = "id"
    page_schema = PageSchema(label="绑定管理", icon="fa fa-users")
    model = GsBind


site.register_admin(CKAdmin, BindAdmin, PushAdmin, CacheAdmin)

__all__ = ["BindAdmin", "CKAdmin", "CacheAdmin", "PushAdmin"]
