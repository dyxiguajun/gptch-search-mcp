<h1 align="center">GPTCH Search MCP</h1>

<p align="center">搜索中文社区，挑中结果后再取正文、代码块或字幕。</p>

<p align="center">
  <a href="#先跑一次搜索">命令行试用</a> ·
  <a href="plugins/gptch-search/README.md">Codex 插件</a> ·
  <a href="docs/validation.md">平台验证记录</a>
</p>

例如在掘金搜一组关键词，先看命中标题，再选几篇读正文和代码块。也可以给 MCP 客户端一个请求预算，让它查询任务进度，再从本机 SQLite 归档读回已采集的内容。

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

调用 `deep_search` 时为一次任务选一个平台。把 `max_items` 设为 `0` 可先看候选，再用 `content_ids` 指定要采集的结果。用 `get_task` 查看任务状态，任务部分成功时也能用 `fetch_content` 读回已归档的内容。

[架构](ARCHITECTURE.md) · [维护指南](MAINTENANCE.md) · [MIT + NO CLAUDE (MITNC-1.0)](LICENSE) · [第三方许可证](LICENSES.md)
