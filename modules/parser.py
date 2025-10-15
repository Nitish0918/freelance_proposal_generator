# modules/parser.py
import re

def extract_budget_and_timeline(text: str) -> dict:
    """
    Heuristic extraction of budget and timeline from job post text.
    Returns a dict: {"budget_min": int|None, "budget_max": int|None, "currency": str|None, "timeline_days": int|None}
    """
    result = {"budget_min": None, "budget_max": None, "currency": None, "timeline_days": None}

    # Budget detection (e.g., "$300", "USD 300-500", "₹10,000", "100-200 USD")
    money_patterns = [
        r"([\$\£\€₹])\s?([\d,]+(?:\.\d+)?)",
        r"(USD|EUR|GBP|INR)\s?[-:]?\s?([\d,]+(?:\.\d+)?)",
        r"([\d,]+(?:\.\d+)?)\s?(USD|EUR|GBP|INR)"
    ]
    vals = []
    currency = None
    for pat in money_patterns:
        for m in re.finditer(pat, text, flags=re.I):
            groups = m.groups()
            # Normalize
            if groups[0] and groups[0].strip() in ["$", "£", "€", "₹"]:
                currency = groups[0].strip()
                num = groups[1].replace(",", "")
            elif groups[0] and groups[0].upper() in ["USD","EUR","GBP","INR"]:
                currency = groups[0].upper()
                num = groups[1].replace(",", "")
            else:
                num = groups[0].replace(",", "")
                currency = groups[1] if len(groups) > 1 else currency
            try:
                vals.append(float(num))
            except:
                pass
    if vals:
        result["budget_min"] = int(min(vals))
        result["budget_max"] = int(max(vals))
        result["currency"] = currency

    # Timeline detection (days, weeks)
    tmatch = re.search(r"(\d+)\s*(day|days|week|weeks|month|months)", text, flags=re.I)
    if tmatch:
        n = int(tmatch.group(1))
        unit = tmatch.group(2).lower()
        days = n * (7 if "week" in unit else 30 if "month" in unit else 1)
        result["timeline_days"] = days

    return result

def summarize_requirements(text: str, max_chars: int = 800) -> str:
    """Return the first meaningful chunk as a quick requirements summary (fallback)."""
    # Try to find bullet list or lines that look like requirements
    bullets = re.findall(r"[-•\*]\s*(.+)", text)
    if bullets:
        summary = "; ".join(bullets[:8])
        return summary[:max_chars]
    # fallback: first 800 chars (trim)
    cleaned = " ".join(text.split())
    return cleaned[:max_chars]
