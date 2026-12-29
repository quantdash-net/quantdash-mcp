# QuantDash MCP · 本地只读行情

<!-- profile-summary: 从 PyPI 安装 8 个只读行情工具，在 AI 客户端查行情、看五档和对比股票 -->
<!-- 项目功能变更时，同步核对并更新上方的主页简介。 -->

<!-- mcp-name: io.github.quantdash-net/quantdash-mcp -->

## 在 VS Code 中安装

先安装 [uv](https://docs.astral.sh/uv/)，再点击 [在 VS Code 中添加 QuantDash MCP 0.1.0](https://vscode.dev/redirect/mcp/install?name=quantdash&config=%7B%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22quantdash-mcp%3D%3D0.1.0%22%5D%2C%22env%22%3A%7B%22QUANTDASH_API_KEY%22%3A%22%24%7Binput%3Aquantdash-key%7D%22%7D%7D&inputs=%5B%7B%22type%22%3A%22promptString%22%2C%22id%22%3A%22quantdash-key%22%2C%22description%22%3A%22QuantDash%20API%20Key%22%2C%22password%22%3Atrue%7D%5D)。确认启动命令为 `uvx quantdash-mcp==0.1.0` 后再允许安装。首次启动时在 VS Code 的密码输入框填写个人 API Key，勿将密钥发到聊天或写入仓库。已配置同名服务时无需重复安装。

没有 Key 可先[注册 QuantDash](https://quantdash.net/auth/register/?utm_source=github&utm_campaign=vscode-mcp)，实际行情范围取决于[账户权限](https://quantdash.net/pricing/)。可先在工具列表核对 `get_quotes` 和 `get_klines`，再查询行情。

## 直接接入 AI 客户端

[PyPI](https://pypi.org/project/quantdash-mcp/) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=quantdash-mcp)

安装 [uv](https://docs.astral.sh/uv/) 后可直接运行 `uvx quantdash-mcp`。服务通过标准输入输出等待客户端连接。用宿主的凭据设置向子进程提供 `QUANTDASH_API_KEY`。在支持 stdio 的客户端合并以下配置。首次启动联网下载软件包及依赖。核对来源后再允许启动。

```json
{
  "mcpServers": {
    "quantdash": {
      "command": "uvx",
      "args": ["quantdash-mcp"]
    }
  }
}
```

连接后应看到 8 个工具。先问「用 get_klines 查 600519.SH 最近 5 根不复权日线，列出交易日期和收盘价」。能列出工具表示已连接，拿到非空日线才算取数成功。未配置 Key 时可先[免注册试用模拟行情](https://quantdash-marketlab.pages.dev/?template=api&utm_source=github)。港美股和按池查询需另核对权限。也可通过 [Claude Code 插件市场](https://github.com/quantdash-net/quantdash-skills) 安装，避免重复配置同一服务。

## 在 Glama 查看项目

[QuantDash MCP on Glama](https://glama.ai/mcp/servers/quantdash-net/quantdash-mcp) · [![QuantDash MCP server](https://glama.ai/mcp/servers/quantdash-net/quantdash-mcp/badges/score.svg)](https://glama.ai/mcp/servers/quantdash-net/quantdash-mcp)

QuantDash provides eight read-only tools for mainland China, Hong Kong and US equities. Run locally with `uvx quantdash-mcp` over stdio. Live data requires a personal API key and market permissions.

## 源码安装

在支持 stdio 的客户端查 A 股、ETF、港股和美股。Python 3.11+，克隆后在虚拟环境运行：

```sh
python -m pip install .
python -m unittest
```

将客户端的启动命令设为虚拟环境中 quantdash-mcp 的绝对路径。也可配置如下，将路径换为实际路径。凭据通过宿主安全配置传入子进程环境变量 QUANTDASH_API_KEY。无需部署公网服务。

```json
{"mcpServers":{"quantdash":{"command":"/absolute/path/.venv/bin/quantdash-mcp"}}}
```

| 试着问 | 工具 |
|---|---|
| 查 600519.SH 和 510300.SH 快照 | get_quotes |
| 查 00700.HK 最近 30 根日线 | get_klines |
| 取今天 5 分钟走势 | get_intraday |
| 查单只五档 | get_market_depth |
| 核对 AAPL.US 元数据 | get_instruments |
| 列出除权因子 | get_adjustment_factors |
| 比较两只股票各自 21 根前复权收盘价变化 | compare_stocks |
| 统计 CN_Stock 快照涨跌家数 | get_market_overview |

每次最多 20 个代码。比较可能逐只调用；统计需标的池权限。查询时间不等于报价时间，注意空值、未收盘日线及跨市场日期差异。工具结果会交给宿主，勿在聊天中提供密钥。测试使用模拟响应。仅供研究，不交易。

[获取个人 Key](https://quantdash.net/auth/register/?utm_source=github&utm_campaign=mcp) · [权限](https://quantdash.net/pricing/) · [文档](https://docs.quantdash.net/)

## 许可与数据权限

本仓库的代码和配套文档采用 [MIT 许可证](LICENSE)。允许商用、修改和再分发，复制全部或实质部分时请保留版权和许可声明。第三方依赖遵循各自许可。

行情、API 访问权限和品牌使用权不在代码授权范围内。使用个人凭据并遵守数据提供方的条款。向第三方展示、转发或销售行情前，请单独确认相应数据授权。
