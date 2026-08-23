from __future__ import annotations

import random
import re
import unicodedata
from decimal import Decimal, InvalidOperation
from typing import Any, Iterable


_NUMBER_PATTERN = re.compile(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)")


def build_crt_item_order(item_ids: Iterable[str], *, n_items: int, seed: int) -> list[str]:
    """Schedule CRT items without replacement using a stable block seed."""

    items = [str(item).strip() for item in item_ids if str(item).strip()]
    if not items:
        raise ValueError("CRT item_ids cannot be empty")
    if n_items < 1 or n_items > len(items):
        raise ValueError(f"n_items must be between 1 and {len(items)}, got {n_items}")
    shuffled = list(items)
    random.Random(int(seed)).shuffle(shuffled)
    return shuffled[:n_items]


def parse_numeric_response(value: Any) -> Decimal | None:
    """Extract one normalized decimal number from a participant response."""

    text = unicodedata.normalize("NFKC", str(value or "")).strip().replace(",", "")
    match = _NUMBER_PATTERN.search(text)
    if match is None:
        return None
    try:
        return Decimal(match.group(0))
    except InvalidOperation:
        return None


def classify_response(
    response_text: Any,
    *,
    correct_value: Any,
    intuitive_value: Any,
    timed_out: bool = False,
) -> str:
    """Classify an open response without conflating lure errors and other errors."""

    if timed_out:
        return "timeout"
    parsed = parse_numeric_response(response_text)
    if parsed is None:
        return "other"
    if parsed == Decimal(str(correct_value)):
        return "correct"
    if parsed == Decimal(str(intuitive_value)):
        return "intuitive"
    return "other"


def summarize_crt_trials(rows: Iterable[dict[str, Any]]) -> dict[str, Any]:
    """Return the canonical 0-3 score and auditable response-category counts."""

    records = list(rows)
    categories = [str(row.get("response_category", "other")) for row in records]
    response_times = [
        float(row["response_rt"])
        for row in records
        if isinstance(row.get("response_rt"), (int, float))
    ]
    return {
        "total_items": len(records),
        "correct_count": categories.count("correct"),
        "intuitive_count": categories.count("intuitive"),
        "other_count": categories.count("other"),
        "timeout_count": categories.count("timeout"),
        "mean_response_time_s": (
            sum(response_times) / len(response_times) if response_times else None
        ),
    }
