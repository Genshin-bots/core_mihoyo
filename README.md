# core_mihoyo

GsCore 米哈游基础设施元插件（`[tool.gsuid] kind = "meta"`）。

## 提供的能力

- **数据模型**：`GsBind`、`GsUser`、`GsCache`、`GsPush`、`GsUID`（复用 `core_db` 与既有表结构，零历史数据迁移）
- **区服映射**：`SERVER`、`SR_SERVER`、`ZZZ_SERVER`
- **米游社 API**：`mys_api`、`MysApi`、`BaseMysApi`、`ApiEndpoint`、全部响应模型与签名工具
- **账号与登录**：`deal_ck`、`deal_fp`、`qrcode_login`、`get_ck_by_stoken`、`get_ck_by_all_stoken` 等，以及「扫码登陆 / 添加CK / 刷新CK / 校验Cookies / 校验Stoken / 绑定设备」指令
- **签到与帖子**：`sign_in`、`daily_sign`、`sign_error`、`get_post_img`、`soup_to_img`
- **第三方游戏数据站 API**：`enka`、`ambr`、`akashadata`、`hakush`、`hhw`、`minigg`
- **WebConsole 后台与配置**：`CK管理`、`绑定管理`、`推送管理`、`缓存管理` 与验证配置（复用 `data/configs/pass_config.json`）

## 插件接入方式

1. 在业务插件 `pyproject.toml` 中声明强制依赖：

```toml
[tool.gsuid]
require_plugins = [
    { id = "core_mihoyo", min_version = "0.1.0", reason = "提供米游社 API、账号与推送数据表及扫码登录" },
]
```

2. 通过稳定公开门面导入：

```python
from core_mihoyo.api import GsBind, GsUser, _MysApi, mys_api, sign_in, get_post_img, get_error, get_error_img
from core_mihoyo.api.thirdparty import enka, ambr, akashadata, hakush, hhw, minigg
# 细粒度响应模型 / 端点常量 / 第三方数据站子模块同样可直接通过短路径导入：
from core_mihoyo.mys.models import IndexData, MihoyoAvatar
from core_mihoyo.thirdparty_api.ambr.request import get_ambr_event_info
```
