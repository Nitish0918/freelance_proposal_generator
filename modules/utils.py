# modules/utils.py
import math

def estimate_price(budget_info: dict, hourly_rate: int = 25) -> dict:
    """
    Basic price suggestion logic.
    - If budget provided, suggest ranges and a recommended bid.
    - Else use hourly_rate and timeline to estimate.
    Returns dict with keys: recommended, low, high, currency
    """
    currency = budget_info.get("currency") or "USD"
    min_b = budget_info.get("budget_min")
    max_b = budget_info.get("budget_max")
    timeline_days = budget_info.get("timeline_days")

    if min_b and max_b:
        recommended = int((min_b + max_b) / 2)
        low = min_b
        high = max_b
    elif min_b and not max_b:
        recommended = int(min_b * 0.9)
        low = int(min_b * 0.8)
        high = int(min_b * 1.2)
    elif timeline_days:
        # assume 4 productive hours per day
        hours = timeline_days * 4
        recommended = int(hours * hourly_rate)
        low = int(recommended * 0.8)
        high = int(recommended * 1.5)
    else:
        recommended = int(hourly_rate * 8 * 5)  # default one-week work
        low = int(recommended * 0.7)
        high = int(recommended * 1.5)

    return {"recommended": recommended, "low": low, "high": high, "currency": currency}

def sanitize_text(text: str) -> str:
    return text.strip()
