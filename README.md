# QuantDash MCP · 本地只读行情

<!-- profile-summary: 在 AI 客户端查行情、看五档盘口和对比股票 -->
<!-- 项目功能变更时，同步核对并更新上方的主页简介。 -->

在支持 stdio 的客户端查 A 股、ETF、港股和美股。Python 3.11+，克隆后在虚拟环境运行：

```sh
python -m pip install .
python -m unittest
```

将客户端的启动命令设为虚拟环境中 quantdash-mcp 的绝对路径。也可配置如下，将路径换为实际路径。凭据通过宿主安全配置传入子进程环境变量 QUANTDASH_API_KEY。无需部署公网服务；未发布 PyPI。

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
