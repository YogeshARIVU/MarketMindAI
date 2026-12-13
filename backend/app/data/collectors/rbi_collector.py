
import logging
from datetime import datetime, timezone

import requests
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)

RBI_HOME = "https://www.rbi.org.in/"


def fetch_rbi_context() -> dict:
    """
    Fetch RBI policy context.

    Does not guess repo rates. If the official page cannot be
    reliably parsed, the rate is returned as unavailable.
    """

    result = {
        "source": RBI_HOME,
        "repo_rate_percent": None,
        "policy_date": None,
        "policy_summary": None,
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "status": "UNVERIFIED"
    }

    try:
        response = requests.get(
            RBI_HOME,
            timeout=15,
            headers={"User-Agent": "MarketMindAI/1.0"}
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        text = " ".join(soup.stripped_strings)

        if "Reserve Bank of India" in text:
            result["status"] = "SOURCE_REACHABLE"
            result["policy_summary"] = (
                "RBI website reachable. Repo rate requires "
                "verification from the latest monetary policy release."
            )

        logger.info("RBI source status: %s", result["status"])

        return result

    except requests.RequestException:
        logger.exception("Unable to fetch RBI website")
        result["status"] = "SOURCE_UNAVAILABLE"
        return result
