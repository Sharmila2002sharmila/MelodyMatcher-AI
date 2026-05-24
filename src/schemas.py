from __future__ import annotations

from pydantic import BaseModel


class MatchResponse(BaseModel):
    filename: str
    duration: float
    tempo: float
    voiced_ratio: float
    pitch_midi: list[float]
    energy: list[float]
    matches: list[dict]
    history_item: dict
