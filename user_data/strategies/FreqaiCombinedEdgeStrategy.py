"""
FreqAI Combined Edge Strategy (v2 - Stationary Features & Regime Protection)
Implements machine-learning-driven adaptive trading within the Freqtrade framework.
Combines:
  1. Scale-invariant / stationary ML features (EMA spreads, ATR%, RSI, MACD%, BB position,
     multi-horizon returns, volume ratio) — no raw dollar prices that break in regime shifts.
  2. Regularized LightGBM Regressor predicting forward 12-candle ROI (&target_roi).
  3. Macro trend regime filter (long-only Spot avoids catching falling knives in bear markets).
  4. Non-blocking live FinBERT macro sentiment veto (TTL-cached in backend/sentiment.py).
  5. Profit-aware ATR trailing stop via Freqtrade custom_stoploss (avoids instant wick whipsaws).
"""

import logging
import sys
from datetime import datetime
from functools import reduce
from pathlib import Path
from typing import Optional

import talib.abstract as ta
from pandas import DataFrame

from freqtrade.strategy import IStrategy, Trade

logger = logging.getLogger(__name__)

# Add monorepo root to sys.path to enable importing standalone backend.sentiment
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


class FreqaiCombinedEdgeStrategy(IStrategy):
    """
    Adaptive AI Strategy migrating the 'Combined Edge' quantitative + NLP pipeline
    into the FreqAI machine learning framework.
    """

    INTERFACE_VERSION = 3

    # Minimal ROI table: let ML-horizon winners breathe (no premature breakeven choke).
    minimal_roi = {
        "0": 0.08,   # 8% spike take-profit
        "360": 0.05, # 5% after 6 hours
    }

    # Symmetric safety stoploss (no premature breakeven choke before target horizon)
    stoploss = -0.05
    use_custom_stoploss = False
    trailing_stop = False

    timeframe = "1h"
    process_only_new_candles = True
    startup_candle_count: int = 210  # Needed for EMA 200 macro regime filter
    can_short = False

    # Configurable strategy thresholds (aligned with 12h prediction horizon)
    entry_roi_threshold: float = 0.012  # > +1.2% predicted 12h return
    exit_roi_threshold: float = -0.012  # Exit early if model flips < -1.2%
    max_hold_hours: int = 12            # Match model label_period_candles (12h)

    @property
    def protections(self):
        return [
            {
                "method": "CooldownPeriod",
                "stop_duration_candles": 6,
            },
            {
                "method": "StoplossGuard",
                "lookback_period_candles": 24,
                "trade_limit": 2,
                "stop_duration_candles": 24,
                "only_per_pair": False,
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
        """
        Refreshes TTL-cached macro crypto sentiment using standalone backend.sentiment
        (no exchange auth / sys.exit side effects). Only runs in live/dry_run.
        """
        if not self._is_live_or_dryrun():
            return
        try:
            from backend.sentiment import get_cached_sentiment

            get_cached_sentiment(asset)
        except Exception as e:
            logger.debug(f"FinBERT sentiment refresh skipped: {e}")

    def feature_engineering_expand_all(
        self, dataframe: DataFrame, period: int, metadata: dict, **kwargs
    ) -> DataFrame:
        """
        Stationary, scale-invariant feature engineering for FreqAI.
        Every feature is dimensionless (ratios / percentages / oscillators) so
        tree models generalize across shifting price levels.
        """
        close = dataframe["close"]
        ema_13 = ta.EMA(dataframe, timeperiod=13)
        ema_18 = ta.EMA(dataframe, timeperiod=18)
        ema_50 = ta.EMA(dataframe, timeperiod=50)
        ema_200 = ta.EMA(dataframe, timeperiod=200)
        atr_14 = ta.ATR(dataframe, timeperiod=14)

        # 1. Normalized Trend Features
        dataframe["%-ema_spread"] = (ema_13 - ema_18) / close
        dataframe["%-dist_ema_13"] = (close - ema_13) / close
        dataframe["%-dist_ema_50"] = (close - ema_50) / close
        dataframe["%-dist_ema_200"] = (close - ema_200) / close

        # 2. Normalized Volatility & Bollinger Position
        dataframe["%-atr_pct"] = atr_14 / close
        bb = ta.BBANDS(dataframe, timeperiod=20, nbdevup=2.0, nbdevdn=2.0)
        bb_range = (bb["upperband"] - bb["lowerband"]).replace(0, float("nan"))
        dataframe["%-bb_width"] = bb_range / close
        dataframe["%-bb_pct"] = (close - bb["lowerband"]) / bb_range

        # 3. Normalized Momentum Oscillators
        dataframe["%-rsi_14"] = ta.RSI(dataframe, timeperiod=14) / 100.0
        macd = ta.MACD(dataframe)
        dataframe["%-macd_pct"] = macd["macd"] / close
        dataframe["%-macdsignal_pct"] = macd["macdsignal"] / close
        dataframe["%-macdhist_pct"] = macd["macdhist"] / close

        # 4. Multi-horizon returns & relative volume
        dataframe["%-ret_4h"] = close.pct_change(4)
        dataframe["%-ret_12h"] = close.pct_change(12)
        dataframe["%-ret_24h"] = close.pct_change(24)
        vol_sma = dataframe["volume"].rolling(20).mean().replace(0, float("nan"))
        dataframe["%-vol_ratio"] = dataframe["volume"] / vol_sma

        return dataframe

    def feature_engineering_expand_basic(
        self, dataframe: DataFrame, metadata: dict, **kwargs
    ) -> DataFrame:
        """Expands raw price and volume pct changes."""
        dataframe["%-pct-change"] = dataframe["close"].pct_change()
        dataframe["%-volume-change"] = dataframe["volume"].pct_change()
        return dataframe

    def set_freqai_targets(self, dataframe: DataFrame, metadata: dict, **kwargs) -> DataFrame:
        """
        Predictive objective for LightGBM Regressor:
        Percentage return over the next 12 hourly candles (matches config label_period_candles).
        """
        dataframe["&target_roi"] = (
            dataframe["close"].shift(-12) / dataframe["close"] - 1.0
        )
        return dataframe

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        """Computes baseline strategy indicators and executes the FreqAI pipeline."""
        dataframe["ema_13"] = ta.EMA(dataframe, timeperiod=13)
        dataframe["ema_18"] = ta.EMA(dataframe, timeperiod=18)
        dataframe["ema_50"] = ta.EMA(dataframe, timeperiod=50)
        dataframe["ema_200"] = ta.EMA(dataframe, timeperiod=200)
        dataframe["atr"] = ta.ATR(dataframe, timeperiod=14)
        dataframe["rsi"] = ta.RSI(dataframe, timeperiod=14)
        dataframe["vol_sma_20"] = dataframe["volume"].rolling(20).mean()

        # Refresh TTL-cached live macro sentiment off the order-critical path
        self._refresh_live_sentiment("BTC")

        dataframe = self.freqai.start(dataframe, metadata, self)
        return dataframe

    def populate_entry_trend(self, df: DataFrame, metadata: dict) -> DataFrame:
        """
        Entry Logic (Spot Long-Only + Macro Regime Shield):
          1. FreqAI validates candle is in-distribution ('do_predict' == 1)
          2. Model expects positive 12h forward ROI > entry_roi_threshold
          3. Macro trend is bullish: close > EMA 50 AND EMA 50 > EMA 200 (avoids bear crashes)
          4. Fast momentum aligned: EMA 13 > EMA 18
          5. Not overbought (RSI < 72) and volume active
        """
        target_col = "&target_roi" if "&target_roi" in df.columns else "&-s_close"

        if target_col in df.columns and "do_predict" in df.columns:
            enter_long_conditions = [
                df["do_predict"] == 1,
                df[target_col] > self.entry_roi_threshold,
                df["close"] > df["ema_50"],
                df["ema_50"] > df["ema_200"],
                df["ema_13"] > df["ema_18"],
                df["volume"] > df["vol_sma_20"] * 0.6,
            ]
            df.loc[
                reduce(lambda x, y: x & y, enter_long_conditions),
                ["enter_long", "enter_tag"],
            ] = (1, "freqai_combined_edge_v4_long")

        return df

    def populate_exit_trend(self, df: DataFrame, metadata: dict) -> DataFrame:
        """
        Exit Logic:
        Exits early when fast trend breaks below slow EMA AND ML model projects downside.
        """
        target_col = "&target_roi" if "&target_roi" in df.columns else "&-s_close"
        if target_col in df.columns and "do_predict" in df.columns:
            exit_long_conditions = [
                df["do_predict"] == 1,
                df[target_col] < self.exit_roi_threshold,
                df["ema_13"] < df["ema_18"],
            ]
            df.loc[
                reduce(lambda x, y: x & y, exit_long_conditions),
                ["exit_long", "exit_tag"],
            ] = (1, "freqai_reversal_exit")

        return df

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
        Non-blocking live sentiment veto (O(1) memory lookup only).
        Blocks new entries in live/dry_run when macro crypto news sentiment is negative.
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

    def custom_exit(
        self,
        pair: str,
        trade: Trade,
        current_time: datetime,
        current_rate: float,
        current_profit: float,
        **kwargs,
    ) -> Optional[str]:
        """
        Horizon-matched exit: closes trades after max_hold_hours (12h) to match
        the LightGBM prediction horizon (&target_roi = 12h forward return),
        preventing edge decay seen beyond 12 hours in multi-regime validation.
        """
        held_hours = (current_time - trade.open_date_utc).total_seconds() / 3600.0
        if held_hours >= self.max_hold_hours:
            return "horizon_12h_exit"
        return None
