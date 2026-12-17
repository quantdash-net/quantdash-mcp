import asyncio, unittest, os
from unittest.mock import patch
import pandas as pd
import qd_server as s


class Tests(unittest.TestCase):
    def test_tools(self):
        self.assertEqual(len(asyncio.run(s.app.list_tools())), 8)
        with (
            patch.dict(os.environ, {"QUANTDASH_API_KEY": "mock"}),
            patch.object(s, "QuantDash") as client,
        ):
            q = client.return_value.__enter__.return_value
            sym = "AAPL.US"
            for f in [
                q.depth.get,
                q.instruments.get,
                q.quotes.get,
                q.klines.ex_factors,
                q.klines.intraday,
            ]:
                f.return_value = [{"symbol": sym}]
            for f, arg in [
                (s.get_quotes, [sym]),
                (s.get_market_depth, sym),
                (s.get_instruments, [sym]),
                (s.get_adjustment_factors, sym),
                (s.get_intraday, sym),
            ]:
                self.assertEqual(f(arg)["data"][0]["symbol"], sym)
            q.klines.get.return_value = pd.DataFrame(
                dict(timestamp=[2, 1], close=[3, 2])
            )
            self.assertEqual(s.get_klines(sym)["data"][0]["close"], 2)
            self.assertEqual(s.compare_stocks([sym], 2)["data"][sym]["change_pct"], 50)
            q.quotes.get.return_value = pd.DataFrame(
                dict(symbol=[sym], prev_close=[1], last_price=[2])
            )
            self.assertEqual(s.get_market_overview()["data"]["up"], 1)

    def test_limits(self):
        with self.assertRaises(ValueError):
            s.codes(["AAPL.US"] * 21)
