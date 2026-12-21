import unittest

from src.analyzer import (
    analyze,
    calculate_returns,
    classify_market
)


class AnalyzerTests(unittest.TestCase):

    def test_returns(self):
        values = [
            100,
            110,
            121
        ]

        returns = calculate_returns(
            values
        )

        self.assertAlmostEqual(
            returns[0],
            0.10
        )

        self.assertAlmostEqual(
            returns[1],
            0.10
        )

    def test_returns_reject_non_positive_closing_prices(self):
        with self.assertRaisesRegex(
            ValueError,
            "Closing prices must be finite numbers greater than zero"
        ):
            calculate_returns([100, 0, 110])

    def test_analysis(self):
        candles = [
            {
                "open_time": 1,
                "open": 100,
                "high": 110,
                "low": 90,
                "close": 105,
                "volume": 10
            },
            {
                "open_time": 2,
                "open": 105,
                "high": 120,
                "low": 100,
                "close": 115,
                "volume": 20
            }
        ]

        result = analyze(
            candles
        )

        self.assertEqual(
            result["first_price"],
            105
        )

        self.assertEqual(
            result["last_price"],
            115
        )

        self.assertEqual(
            result["highest_price"],
            120
        )

        self.assertEqual(
            result["lowest_price"],
            90
        )

    def test_analyze_rejects_empty_candles(self):
        with self.assertRaisesRegex(
            ValueError,
            "No candle data available"
        ):
            analyze([])

    def test_analyze_requires_two_candles(self):
        candle = {
            "open_time": 1,
            "open": 100,
            "high": 110,
            "low": 90,
            "close": 105,
            "volume": 10
        }

        with self.assertRaisesRegex(
            ValueError,
            "At least two candles are required"
        ):
            analyze([candle])

    def test_market_classification(self):
        trend, volatility = classify_market(
            6,
            2
        )

        self.assertEqual(
            trend,
            "Strong upward movement"
        )

        self.assertEqual(
            volatility,
            "Moderate volatility"
        )


if __name__ == "__main__":
    unittest.main()
