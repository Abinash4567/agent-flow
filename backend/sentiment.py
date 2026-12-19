"""
Standalone FinBERT Sentiment Module (Zero Exchange Dependency).
Safe to import from Freqtrade/FreqAI on a VPS without triggering
backend/bot.py authentication or sys.exit().
"""

import logging
import os
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import requests
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

repo_root = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=repo_root / ".env")

_sentiment_pipeline = None
_sentiment_cache: Dict[str, Tuple[float, float]] = {}

DEFAULT_TTL_SECONDS = int(os.getenv("SENTIMENT_CACHE_TTL_SECONDS", "3600"))
PLACEHOLDER_TOKENS = {"", "YOUR_API_KEY", "your_cryptopanic_api_token_here"}


def fetch_latest_news(asset: str = "BTC") -> List[str]:
    """
    Fetches up to 5 recent headlines via CryptoPanic API, falling back to
    CoinTelegraph RSS. Returns [] on failure so live trading defaults safely
    to neutral instead of synthetic headlines.
    """
    auth_token = os.getenv("CRYPTOPANIC_API_KEY", "").strip()

    # 1. CryptoPanic API (if configured with a real token)
    if auth_token and auth_token not in PLACEHOLDER_TOKENS:
        url = (
            f"https://cryptopanic.com/api/v1/posts/"
            f"?auth_token={auth_token}&currencies={asset}&kind=news"
        )
        try:
            resp = requests.get(
                url,
                headers={"User-Agent": "agent-flow/1.0 (TradingBot)"},
                timeout=5,
            )
            if resp.status_code == 200:
                data = resp.json()
                headlines = [
                    post["title"]
                    for post in data.get("results", [])[:5]
                    if post.get("title")
                ]
                if headlines:
                    logger.info(
                        "Fetched %d headlines from CryptoPanic (%s).",
                        len(headlines),
                        asset,
                    )
                    return headlines
            else:
                logger.warning(
                    "CryptoPanic returned %s for %s; falling back to RSS.",
                    resp.status_code,
                    asset,
                )
        except Exception as e:
            logger.warning("CryptoPanic fetch failed (%s); falling back to RSS.", e)

    # 2. CoinTelegraph RSS fallback (free, no quota)
    try:
        resp = requests.get(
            "https://cointelegraph.com/rss",
            headers={"User-Agent": "Mozilla/5.0 (compatible; agent-flow/1.0)"},
            timeout=5,
        )
        if resp.status_code == 200:
            root = ET.fromstring(resp.content)
            headlines: List[str] = []
            for item in root.findall(".//item"):
                title_el = item.find("title")
                if title_el is not None and title_el.text:
                    headlines.append(title_el.text.strip())
                if len(headlines) >= 5:
                    break
            if headlines:
                logger.info(
                    "Fetched %d headlines from CoinTelegraph RSS.", len(headlines)
                )
                return headlines
    except Exception as e:
        logger.warning("CoinTelegraph RSS fetch failed: %s", e)

    return []


def _get_pipeline():
    """Lazy-loads local ProsusAI/finbert sentiment classifier."""
    global _sentiment_pipeline
    if _sentiment_pipeline is None:
        logger.info("Loading local FinBERT model (ProsusAI/finbert)...")
        from transformers import pipeline

        _sentiment_pipeline = pipeline("sentiment-analysis", model="ProsusAI/finbert")
    return _sentiment_pipeline


def score_headlines(headlines: List[str]) -> float:
    """
    Scores headlines via local FinBERT.
    Returns +1.0 (positive), 0.0 (neutral), or -1.0 (negative).
    """
    if not headlines:
        return 0.0

    results = _get_pipeline()(headlines)
    score = 0
    for res in results:
        label = str(res.get("label", "")).lower()
        if label == "positive":
            score += 1
        elif label == "negative":
            score -= 1

    if score > 0:
        return 1.0
    if score < 0:
        return -1.0
    return 0.0


def get_cached_sentiment(
    asset: str = "BTC",
    ttl_seconds: Optional[int] = None,
) -> float:
    """
    Returns TTL-cached FinBERT sentiment score (+1.0, 0.0, -1.0).
    Defaults to 3600s (1 hour) to protect API quotas and CPU.
    """
    ttl = DEFAULT_TTL_SECONDS if ttl_seconds is None else max(0, int(ttl_seconds))
    key = asset.upper()
    now = time.monotonic()

    cached = _sentiment_cache.get(key)
    if cached is not None and (now - cached[1]) < ttl:
        return cached[0]

    try:
        headlines = fetch_latest_news(key)
        score = score_headlines(headlines)
    except Exception as e:
        logger.warning("FinBERT sentiment evaluation failed (%s); using neutral.", e)
        score = 0.0

    _sentiment_cache[key] = (score, now)
    logger.info("Updated cached FinBERT sentiment for %s: %+.1f (TTL %ds)", key, score, ttl)
    return score


def peek_cached_sentiment(asset: str = "BTC") -> float:
    """Instant non-blocking lookup of the cached sentiment score (0.0 if unset)."""
    cached = _sentiment_cache.get(asset.upper())
    return cached[0] if cached is not None else 0.0
