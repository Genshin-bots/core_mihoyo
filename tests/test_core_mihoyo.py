"""core_mihoyo 元插件单元测试（全离线、全脱敏）。"""

from __future__ import annotations

from pathlib import Path
from http.cookies import SimpleCookie

from gsuid_core.plugin_registry import read_plugin_manifest, read_meta_plugin_info


def test_core_mihoyo_manifest_and_meta_detection() -> None:
    plugin_root = Path(__file__).resolve().parents[1]
    meta = read_meta_plugin_info(plugin_root)
    assert meta is not None
    assert meta.kind == "meta"
    assert meta.provides == "core_mihoyo"
    assert meta.plugin_name == "core_mihoyo"

    manifest = read_plugin_manifest(plugin_root)
    assert manifest.kind == "meta"
    assert manifest.provides == "core_mihoyo"
    assert manifest.version == "0.1.0"


def test_core_mihoyo_api_surface_and_table_names() -> None:
    from core_mihoyo import api

    assert api.GsBind.__tablename__ == "gsbind"
    assert api.GsUser.__tablename__ == "gsuser"
    assert api.GsCache.__tablename__ == "gscache"
    assert api.GsPush.__tablename__ == "gspush"
    assert api.GsUID.__tablename__ == "gsuid"

    assert api.SERVER["1"] == "cn_gf01"
    assert api.SR_SERVER["1"] == "prod_gf_cn"
    assert api.ZZZ_SERVER["10"] == "prod_gf_us"

    assert api.mys_api is not None
    assert api.pass_config.config_name == "CoreMihoyo验证配置"
    assert api.pass_config.CONFIG_PATH.name == "pass_config.json"

    assert api.get_error(-100) == "您的cookie已经失效, 请重新获取!"
    assert api.enka is not None
    assert api.ambr is not None
    assert api.akashadata is not None
    assert api.hakush is not None
    assert api.hhw is not None
    assert api.minigg is not None

    ck = SimpleCookie()
    ck.load("account_id=100000001; cookie_token=demo_token_abc")
    persisted = api.get_persist_cookie_data(ck)
    assert persisted["account_id"] == "100000001"
    assert persisted["cookie_token"] == "demo_token_abc"
