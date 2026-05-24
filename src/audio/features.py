from __future__ import annotations

from dataclasses import dataclass

import librosa
import numpy as np


@dataclass(frozen=True)
class MelodyFeatures:
    pitch_hz: list[float]
    pitch_midi: list[float]
    energy: list[float]
    chroma_mean: list[float]
    tempo: float
    fingerprint: list[float]
    voiced_ratio: float


def extract_melody_features(samples: np.ndarray, sample_rate: int) -> MelodyFeatures:
    frame_length = 2048
    hop_length = 256

    pitch, voiced_flag, voiced_probability = librosa.pyin(
        samples,
        fmin=librosa.note_to_hz("C2"),
        fmax=librosa.note_to_hz("C7"),
        sr=sample_rate,
        frame_length=frame_length,
        hop_length=hop_length,
    )

    pitch = np.nan_to_num(pitch, nan=0.0)
    pitch_midi = np.where(pitch > 0, librosa.hz_to_midi(pitch), 0.0)
    pitch_midi = smooth_sequence(pitch_midi)

    rms = librosa.feature.rms(y=samples, frame_length=frame_length, hop_length=hop_length)[0]
    chroma = librosa.feature.chroma_cqt(y=samples, sr=sample_rate, hop_length=hop_length)
    tempo, _ = librosa.beat.beat_track(y=samples, sr=sample_rate, hop_length=hop_length)

    fingerprint = build_fingerprint(pitch_midi, rms, chroma)
    voiced_ratio = float(np.mean(voiced_probability > 0.55)) if voiced_probability.size else 0.0

    return MelodyFeatures(
        pitch_hz=round_series(pitch),
        pitch_midi=round_series(pitch_midi),
        energy=round_series(rms),
        chroma_mean=round_series(chroma.mean(axis=1)),
        tempo=float(np.asarray(tempo).mean()),
        fingerprint=round_series(fingerprint),
        voiced_ratio=round(voiced_ratio, 4),
    )


def smooth_sequence(values: np.ndarray, window: int = 5) -> np.ndarray:
    if values.size < window:
        return values

    kernel = np.ones(window) / window
    smoothed = np.convolve(values, kernel, mode="same")
    smoothed[values == 0] = 0
    return smoothed


def build_fingerprint(pitch_midi: np.ndarray, energy: np.ndarray, chroma: np.ndarray) -> np.ndarray:
    voiced_pitch = pitch_midi[pitch_midi > 0]
    if voiced_pitch.size == 0:
        pitch_summary = np.zeros(8)
    else:
        intervals = np.diff(voiced_pitch)
        pitch_summary = np.array(
            [
                voiced_pitch.mean(),
                voiced_pitch.std(),
                voiced_pitch.min(),
                voiced_pitch.max(),
                np.percentile(voiced_pitch, 25),
                np.percentile(voiced_pitch, 75),
                np.mean(np.abs(intervals)) if intervals.size else 0,
                np.std(intervals) if intervals.size else 0,
            ]
        )

    energy_summary = np.array([energy.mean(), energy.std(), energy.max()])
    chroma_summary = chroma.mean(axis=1)
    return np.concatenate([pitch_summary, energy_summary, chroma_summary]).astype(np.float32)


def round_series(values: np.ndarray, decimals: int = 4) -> list[float]:
    return np.round(values.astype(float), decimals=decimals).tolist()
