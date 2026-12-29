<h1 align="center">GPTCH Search MCP</h1>

<p align="center">先看搜索结果，再按需读取中文社区文章、代码块或视频字幕。</p>

<p align="center">
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/Python-306998?style=flat&amp;logo=python&amp;logoColor=white" alt="Python"></a>
  <a href="src/personal_search/server.py"><img src="https://img.shields.io/badge/MCP-3F4662?style=flat&amp;logo=modelcontextprotocol&amp;logoColor=white" alt="MCP"></a>
  <a href="src/personal_search/storage.py"><img src="https://img.shields.io/badge/SQLite-19567A?style=flat&amp;logo=sqlite&amp;logoColor=white" alt="SQLite"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/Playwright-276849?style=flat" alt="Playwright"></a>
</p>

<p align="center">
  <a href="#先跑一次搜索">命令行试用</a> ·
  <a href="plugins/gptch-search/README.md">Codex 插件</a> ·
  <a href="docs/validation.md">平台验证记录</a> ·
  <a href="#技术栈与源码">技术栈与源码</a>
</p>

| 想做什么 | MCP 调用 | 返回内容 |
| --- | --- | --- |
| 提交搜索 | `deep_search`，在 `request` 中设 `max_items=0` | 成功创建后返回 `task_id` 和任务状态 |
| 查看候选 | 任务有结果后，用搜索任务的 `task_id` 调用 `get_task`，设置 `view="candidates"` | `candidates` 中的标题和 ID |
| 采集选中内容 | 再次调用 `deep_search`，在 `request` 中指定同一平台和 `content_ids` | 新的采集任务 ID |
| 查看采集结果 | `get_task`，传入采集任务的 `task_id` 和 `view="items"` | 已保存的内容摘要和 ID |
| 阅读正文或字幕 | `fetch_content`，传入采集任务的 `task_id`、`content_id` 和 `section` | 指定类型的已归档内容 |

## 先跑一次搜索

需要读取技术文章里的代码块时，建议使用 `main` 分支。它修复了部分逐行高亮的代码块只读出第一行的问题。[v0.5.0 的 wheel](https://github.com/dyxiguajun/gptch-search-mcp/releases/tag/v0.5.0) 支持 Python 3.11 及以上，但不包含这项修复。

装好 [uv](https://docs.astral.sh/uv/) 后，在仓库根目录运行。源码安装脚本使用 Python 3.12。

```sh
bash scripts/setup.sh
uv run gptch-search --data-dir ./storage search "Python asyncio" --platform juejin --depth quick
```

也可以双击 `安装 Windows.bat` 或 `安装 macOS.command` 代替第一条命令。脚本会生成 `config/mcp.local.json` 和 `config/mcp.local.toml`，按客户端需要选择一份 stdio 配置。移动仓库后，在新位置执行 `uv run gptch-search --data-dir ./storage config` 更新路径。

## 各平台能读什么

| 平台 | 0.5.0 的能力和实测限制 |
| --- | --- |
| 哔哩哔哩 | 搜索视频，读取详情、可用 CC 字幕、评论和弹幕。符合条件的视频可以取帧。 |
| 掘金、SegmentFault 思否 | 搜索文章，读取正文和代码块。 |
| 小红书、百度贴吧 | 登录后搜索，读取小红书笔记说明或贴吧主帖。 |
| 知乎 | 实验适配器。已核验登录，网关搜索实测返回 HTTP 403。 |
| 微信公众号 | 可通过搜狗微信索引找候选。实测打开原文时遇到验证码。 |

在 MCP 客户端调用 `get_capabilities` 查看本机能力。登录可调用 `open_login_panel`，或运行 `uv run gptch-search --data-dir ./storage auth panel`。浏览器平台需要本机 Chrome，视频取帧需要 FFmpeg。会话和归档存放在本机数据目录。

如果只是想复制 B 站字幕或下载 SRT，可以从 [Bili CC](https://github.com/dyxiguajun/bili-cc-extractor#选择版本) 选本机版或服务端版。

## 在 MCP 里分两步读

1. **搜索候选。** `deep_search` 每次只选一个平台。用 `get_task` 查询任务，默认的 `view="summary"` 只返回摘要。要列出候选，请指定 `view="candidates"`。
2. **采集并阅读。** 新建采集任务时填写 `query`，并沿用上一步的 `platforms`。省略平台时会默认选择哔哩哔哩。把选中的 ID 放进 `content_ids`，省略 `max_items`，让网关按所选内容数量采集。用新任务的 ID 读取结果。`fetch_content` 默认只返回元数据，文章正文用 `section="body"`，视频字幕用 `section="subtitles"`。部分成功的任务也可以读取已归档的条目。

## 技术栈与源码

| 功能 | 实现 |
| --- | --- |
| 工具入口 | [MCP 服务](src/personal_search/server.py) 和 [CLI](src/personal_search/cli.py) 提供两种调用方式。 |
| 任务与存储 | [任务管理](src/personal_search/manager.py) 跟踪采集进度。[SQLite 存储](src/personal_search/storage.py) 保存任务与结果。 |
| 读取内容 | [分页逻辑](src/personal_search/results.py) 按内容类型整理归档，浏览器和取帧依赖见[平台验证记录](docs/validation.md)。 |

[架构](ARCHITECTURE.md) · [维护指南](MAINTENANCE.md) · [MIT + NO CLAUDE (MITNC-1.0)](LICENSE) · [第三方许可证](LICENSES.md)
