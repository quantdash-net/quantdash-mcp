import re, os, json
from datetime import datetime, timezone
from typing import Literal, Annotated
from pydantic import Field
from mcp.server.fastmcp import FastMCP
from quantdash import QuantDash
import pandas as pd

app = FastMCP("QuantDash")
Count = Annotated[int, Field(ge=1, le=200)]
Period = Literal["1d", "1w", "1M", "1m", "5m", "15m", "30m", "60m"]
Adjust = Literal["none", "forward", "backward"]


def codes(items):
    if not 1 <= len(items) <= 20 or not all(
        re.fullmatch(r"[A-Z0-9.-]{1,15}\.(SH|SZ|BJ|US|HK)", s) for s in items
    ):
        raise ValueError("需 1–20 个含市场后缀的代码，例如 600519.SH")
    return list(dict.fromkeys(items))


def run(fn):
    if not os.getenv("QUANTDASH_API_KEY"):
        raise ValueError("请在本地进程配置 QUANTDASH_API_KEY，不要在聊天中发送。")
    try:
        with QuantDash(timeout=15, max_retries=1) as q:
            result = fn(q)
        if isinstance(result, pd.DataFrame):
            result = json.loads(result.tail(200).to_json(orient="records"))
        text = json.dumps(result, ensure_ascii=False, allow_nan=False)
        if len(text) > 100000:
            raise ValueError()
        return dict(
            source="QuantDash",
            queried_utc=datetime.now(timezone.utc).isoformat(),
            data=result,
        )
    except Exception as exc:
        status = getattr(exc, "status_code", None)
        raise ValueError(
            {
                401: "请核验本地密钥",
                403: "检查对应市场和接口权限",
                429: "请降低调用频率",
            }.get(status, "查询或校验失败，请检查参数、权限、连接或缩小查询范围")
        ) from None


@app.tool()
def get_quotes(symbols: list[str]) -> dict:
    """按代码查询最新快照，非逐笔。"""
    return run(lambda q: q.quotes.get(symbols=codes(symbols)))


@app.tool()
def get_klines(
    symbol: str, period: Period = "1d", count: Count = 30, adjust: Adjust = "none"
) -> dict:
    """按时间升序返回历史 K 线，分钟周期请先核验市场权限。"""
    return run(
        lambda q: q.klines.get(
            codes([symbol])[0],
            period=period,
            count=count,
            adjust=adjust,
            to_dataframe=True,
        ).sort_values("timestamp")
    )


@app.tool()
def get_intraday(
    symbol: str,
    period: Literal["1m", "5m", "15m", "30m", "60m"] = "5m",
    count: Count = 50,
) -> dict:
    """查询当日分时片段。"""
    return run(
        lambda q: q.klines.intraday(
            codes([symbol])[0], period=period, count=count, to_dataframe=True
        )
    )


@app.tool()
def get_market_depth(symbol: str) -> dict:
    """单标的五档盘口，非成交。"""
    return run(lambda q: q.depth.get(codes([symbol])[0]))


@app.tool()
def get_instruments(symbols: list[str]) -> dict:
    """核对证券名称、类型及市场。"""
    return run(lambda q: q.instruments.get(codes(symbols)))


@app.tool()
def get_adjustment_factors(symbol: str) -> dict:
    """查询单个标的除权因子，最多展示返回的末 200 行。"""
    return run(lambda q: q.klines.ex_factors(codes([symbol]), to_dataframe=True))


@app.tool()
def compare_stocks(
    symbols: list[str], count: Annotated[int, Field(ge=2, le=200)] = 21
) -> dict:
    """逐个比较各自最近 N 根前复权日线首尾变化，区间可能不同，缺样本不估计。"""

    def compare(q):
        out = {}
        for s in codes(symbols):
            df = q.klines.get(
                s, period="1d", count=count, adjust="forward", to_dataframe=True
            ).sort_values("timestamp")
            out[s] = {"rows": len(df)}
            if (
                len(df) == count
                and df.timestamp.is_unique
                and df.close.notna().all()
                and df.close.iloc[0] > 0
            ):
                out[s].update(
                    start_ms=int(df.timestamp.iloc[0]),
                    end_ms=int(df.timestamp.iloc[-1]),
                    change_pct=float((df.close.iloc[-1] / df.close.iloc[0] - 1) * 100),
                )
        return out

    return run(compare)


@app.tool()
def get_market_overview(
    universe: Literal["CN_Stock", "CN_ETF", "HK_Stock", "US_Stock"] = "CN_Stock",
) -> dict:
    """按池汇总快照涨跌家数，需标的池查询权限，缺值单列。"""

    def summary(q):
        d = q.quotes.get(universes=universe, to_dataframe=True).drop_duplicates(
            "symbol", keep=False
        )
        p = d.last_price.where(d.last_price > 0) - d.prev_close.where(d.prev_close > 0)
        return dict(
            universe=universe,
            up=int((p > 0).sum()),
            down=int((p < 0).sum()),
            flat=int((p == 0).sum()),
            missing=int(p.isna().sum()),
            latest_ms=int(d.timestamp.max())
            if "timestamp" in d and d.timestamp.notna().any()
            else None,
        )

    return run(summary)


def main():
    app.run(transport="stdio")


if __name__ == "__main__":
    main()
