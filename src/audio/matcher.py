from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from src.audio.features import MelodyFeatures
from src.data.reference_library import ReferenceSong, reference_songs


@dataclass(frozen=True)
class MatchResult:
    title: str
    artist: str
    mood: str
    genre: str
    confidence: float
    reason: str


def rank_matches(features: MelodyFeatures, limit: int = 5) -> list[MatchResult]:
    query = np.array(features.fingerprint, dtype=np.float32).reshape(1, -1)
    results = [score_song(query, features, song) for song in reference_songs()]
    return sorted(results, key=lambda item: item.confidence, reverse=True)[:limit]


def score_song(query: np.ndarray, features: MelodyFeatures, song: ReferenceSong) -> MatchResult:
    candidate = np.array(song.fingerprint, dtype=np.float32).reshape(1, -1)
    cosine_score = float(cosine_similarity(query, candidate)[0][0])
    tempo_score = max(0.0, 1.0 - abs(features.tempo - song.tempo) / 140)
    voiced_score = max(0.0, 1.0 - abs(features.voiced_ratio - song.voiced_ratio))
    confidence = (0.68 * cosine_score) + (0.2 * tempo_score) + (0.12 * voiced_score)

    if features.tempo >= song.tempo + 20:
        reason = "Your melody has a brighter tempo than this track, but the pitch shape is close."
    elif features.tempo <= song.tempo - 20:
        reason = "Your melody is slower, with a similar tonal center and contour."
    else:
        reason = "Tempo, contour, and chroma balance are aligned."

    return MatchResult(
        title=song.title,
        artist=song.artist,
        mood=song.mood,
        genre=song.genre,
        confidence=round(float(np.clip(confidence, 0, 1)) * 100, 2),
        reason=reason,
    )
