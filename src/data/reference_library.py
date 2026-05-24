from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ReferenceSong:
    title: str
    artist: str
    genre: str
    mood: str
    tempo: float
    voiced_ratio: float
    fingerprint: list[float]


def reference_songs() -> list[ReferenceSong]:
    return [
        ReferenceSong(
            title="Neon Raaga",
            artist="MelodyMatcher Studio",
            genre="Electro Indian Pop",
            mood="Bright",
            tempo=118.0,
            voiced_ratio=0.72,
            fingerprint=[62.1, 6.2, 51.4, 74.8, 57.0, 67.2, 2.4, 3.8, 0.13, 0.07, 0.42, 0.31, 0.18, 0.09, 0.11, 0.44, 0.26, 0.16, 0.2, 0.37, 0.22, 0.19, 0.13],
        ),
        ReferenceSong(
            title="Midnight Hummingbird",
            artist="MelodyMatcher Studio",
            genre="Lo-fi",
            mood="Calm",
            tempo=86.0,
            voiced_ratio=0.64,
            fingerprint=[58.2, 4.8, 49.1, 68.0, 55.0, 61.5, 1.8, 2.7, 0.10, 0.04, 0.27, 0.22, 0.16, 0.12, 0.18, 0.29, 0.35, 0.22, 0.17, 0.21, 0.26, 0.15, 0.19],
        ),
        ReferenceSong(
            title="Festival Pulse",
            artist="MelodyMatcher Studio",
            genre="Dance",
            mood="Energetic",
            tempo=132.0,
            voiced_ratio=0.77,
            fingerprint=[65.4, 7.0, 52.6, 78.1, 61.0, 70.5, 3.2, 4.5, 0.18, 0.09, 0.58, 0.25, 0.14, 0.08, 0.09, 0.31, 0.28, 0.19, 0.23, 0.41, 0.18, 0.12, 0.16],
        ),
        ReferenceSong(
            title="Rain Window Theme",
            artist="MelodyMatcher Studio",
            genre="Acoustic",
            mood="Melancholic",
            tempo=74.0,
            voiced_ratio=0.58,
            fingerprint=[55.6, 5.1, 46.0, 66.4, 52.0, 59.2, 2.2, 3.3, 0.09, 0.05, 0.22, 0.18, 0.28, 0.15, 0.2, 0.24, 0.16, 0.31, 0.19, 0.14, 0.2, 0.18, 0.23],
        ),
        ReferenceSong(
            title="Skyline Hook",
            artist="MelodyMatcher Studio",
            genre="Synth Pop",
            mood="Confident",
            tempo=104.0,
            voiced_ratio=0.69,
            fingerprint=[60.3, 5.9, 50.5, 72.4, 56.6, 64.1, 2.6, 3.7, 0.14, 0.06, 0.39, 0.2, 0.19, 0.13, 0.16, 0.36, 0.24, 0.21, 0.22, 0.29, 0.25, 0.14, 0.18],
        ),
    ]
