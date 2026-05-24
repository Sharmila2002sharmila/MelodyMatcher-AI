from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


HISTORY_PATH = Path("artifacts/upload_history.json")


@dataclass(frozen=True)
class HistoryItem:
    id: str
    filename: str
    created_at: str
    duration: float
    top_match: str
    confidence: float


def load_history() -> list[dict]:
    if not HISTORY_PATH.exists():
        return []
    return json.loads(HISTORY_PATH.read_text(encoding="utf-8"))


def save_history_item(filename: str, duration: float, top_match: str, confidence: float) -> HistoryItem:
    HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)
    item = HistoryItem(
        id=str(uuid4()),
        filename=filename,
        created_at=datetime.now(timezone.utc).isoformat(),
        duration=round(duration, 2),
        top_match=top_match,
        confidence=confidence,
    )
    history = load_history()
    history.insert(0, asdict(item))
    HISTORY_PATH.write_text(json.dumps(history[:30], indent=2), encoding="utf-8")
    return item
