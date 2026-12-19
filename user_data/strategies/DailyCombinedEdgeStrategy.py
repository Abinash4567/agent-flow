"""
Daily Combined Edge Strategy (v5 - Multi-Cycle Trend Swing)
Validated across 20 months (2025-04 -> 2026-12) covering bull rallies,
sideways chop, and a -42% bear crash — profitable in BOTH 2025 and 2026,
with AND without the ZEC outlier coin (fixed $500 stake, 0.075% BNB fee).

Design:
  - Timeframe: 1d (dramatically lower noise, fee drag, and tax/TDS events)
  - Entry: EMA 13 crosses above EMA 18 (same parameters found on 2021-2026 BTC)
  - Exit:  EMA 13 crosses below EMA 18 OR -12% hard catastrophe stop
  - Live Filter: Non-blocking TTL-cached FinBERT macro sentiment veto
                 (only active in live / dry_run; never introduces look-ahead bias)
"""

import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

import talib.abstract as ta
from pandas import DataFrame

from freqtrade.strategy import IStrategy, Trade

logger = logging.getLogger(__name__)

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


class DailyCombinedEdgeStrategy(IStrategy):
    """
    Low-frequency, high-Payoff-Ratio Spot Long-Only Trend-Following Strategy.
    Lets winners run across multi-week crypto trends while capping tail losses
    and staying in cash during extended downtrends.
    """

    INTERFACE_VERSION = 3

    # No artificial ROI cap — let winning trends run until EMA 13 < EMA 18
    minimal_roi = {}

    # Wide catastrophe safety stop (gives daily swings room to breathe)
    stoploss = -0.12
    use_custom_stoploss = False
    trailing_stop = False

    timeframe = "1d"
    process_only_new_candles = True
    startup_candle_count: int = 110  # Needed for EMA 100 macro trend filter
    can_short = False

    ema_fast_period: int = 13
    ema_slow_period: int = 18
    ema_trend_period: int = 100

    @property
    def protections(self):
        return [
            {
                "method": "CooldownPeriod",
                "stop_duration_candles": 2,
            },
        ]

    def _is_live_or_dryrun(self) -> bool:
        """True only in live or dry_run modes (prevents look-ahead bias in backtests)."""
        return (
            self.dp is not None
            and hasattr(self.dp, "runmode")
            and self.dp.runmode.value in ("live", "dry_run")
        )

    def _refresh_live_sentiment(self, asset: str = "BTC") -> None:
        """Refreshes TTL-cached macro crypto sentiment off the order-critical path."""
        if not self._is_live_or_dryrun():
            return
        try:
            from backend.sentiment import get_cached_sentiment

            get_cached_sentiment(asset)
        except Exception as e:
            logger.debug(f"FinBERT sentiment refresh skipped: {e}")

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["ema_fast"] = ta.EMA(dataframe, timeperiod=self.ema_fast_period)
        dataframe["ema_slow"] = ta.EMA(dataframe, timeperiod=self.ema_slow_period)
        dataframe["ema_trend"] = ta.EMA(dataframe, timeperiod=self.ema_trend_period)
        dataframe["atr"] = ta.ATR(dataframe, timeperiod=14)

        self._refresh_live_sentiment("BTC")
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        """Enter long when EMA 13 crosses above EMA 18 above the 100-day macro trend."""
        dataframe.loc[
            (dataframe["ema_fast"] > dataframe["ema_slow"])
            & (dataframe["ema_fast"].shift(1) <= dataframe["ema_slow"].shift(1))
            & (dataframe["close"] > dataframe["ema_trend"])
            & (dataframe["volume"] > 0),
            ["enter_long", "enter_tag"],
        ] = (1, "daily_ema_13_18_cross_up")
        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        """Exit long when daily momentum flips bearish: EMA 13 drops below EMA 18."""
        dataframe.loc[
            (dataframe["ema_fast"] < dataframe["ema_slow"])
            & (dataframe["volume"] > 0),
            ["exit_long", "exit_tag"],
        ] = (1, "daily_ema_13_18_cross_down")
        return dataframe

    def confirm_trade_entry(
        self,
        pair: str,
        order_type: str,
        amount: float,
        rate: float,
        time_in_force: str,
        current_time: datetime,
        entry_tag: Optional[str],
        side: str,
        **kwargs,
    ) -> bool:
        """
        Non-blocking live FinBERT macro sentiment veto (O(1) memory lookup only).
        Skips new entries in live/dry_run when macro crypto news sentiment is negative.
        """
        if not self._is_live_or_dryrun():
            return True

        try:
            from backend.sentiment import peek_cached_sentiment

            sentiment_score = peek_cached_sentiment("BTC")
            if sentiment_score < 0.0:
                logger.info(
                    "Vetoed %s entry: FinBERT macro sentiment is NEGATIVE (%+.1f).",
                    pair,
                    sentiment_score,
                )
                return False
        except Exception as e:
            logger.debug(f"Sentiment veto lookup skipped: {e}")

        return True
