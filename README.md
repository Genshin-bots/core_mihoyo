<p align="center">
  <a href="https://github.com/Genshin-bots/core_mihoyo/">
    <img src="./ICON.png" width="256" height="256" alt="core_mihoyo">
  </a>
</p>

<h1 align="center">core_mihoyo 0.1.0</h1>
<h4 align="center">米游社 API、账号数据、扫码登录与第三方游戏数据站 API 基础设施</h4>

<div align="center">
  <a href="https://docs.sayu-bot.com/" target="_blank">安装文档</a> &nbsp; · &nbsp;
  <a href="https://github.com/Genshin-bots/core_mihoyo/issues">问题反馈</a> &nbsp; · &nbsp;
  <a href="https://github.com/Genshin-bots/core_mihoyo/pulls">贡献代码</a>
</div>

> [!WARNING]
> 本仓库是 GsCore 元插件（`[tool.gsuid] kind = "meta"`），不是 NoneBot2 或其他 Bot 平台的独立插件。
> 业务插件应通过 `require_plugins` 声明依赖后使用本插件提供的 API。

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

## 自定义扫码登录卡片

`qrcode_login` 支持 `render=` 钩子：插件自行绘制品牌海报，框架只发这一张图（不发默认文字与免责声明）。

```python
from PIL import Image
from core_mihoyo.api import qrcode_login
from gsuid_core.utils.image.qrcode import make_qrcode

async def render_card(url: str) -> Image.Image:
    poster = Image.open("my_login_card.png").convert("RGBA")
    qr = make_qrcode(url, fill_color=(92, 64, 40), back_color=None, size=300, error_correction="H")
    poster.paste(qr, (150, 80), qr)  # back_color=None 返回透明 RGBA, 以自身作 mask 粘贴
    return poster

await qrcode_login(bot, ev, user_id, render=render_card)
```

## 数据安全

> [!CAUTION]
> 提交 Issue、Pull Request 或日志前，删除 Cookie、Stoken、UID 与真实账号信息。

## 丨其他

+ 如果对本插件有功能建议或 Bug 报告，欢迎提交 Issue 或 Pull Request。
+ 如果本插件对你有帮助，欢迎为仓库点 Star。
