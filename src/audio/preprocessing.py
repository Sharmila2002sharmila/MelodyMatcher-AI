from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import librosa
import numpy as np
from scipy.signal import butter, sosfiltfilt


SUPPORTED_FORMATS = {".mp3", ".wav"}


@dataclass(frozen=True)
class AudioSignal:
    samples: np.ndarray
    sample_rate: int
    duration: float


def validate_audio_file(path: Path) -> None:
    if path.suffix.lower() not in SUPPORTED_FORMATS:
        allowed = ", ".join(sorted(SUPPORTED_FORMATS))
        raise ValueError(f"Unsupported file type. Upload one of: {allowed}")


def load_audio(path: Path, target_sr: int = 22050) -> AudioSignal:
    validate_audio_file(path)
    samples, sample_rate = librosa.load(path, sr=target_sr, mono=True)
    if samples.size == 0:
        raise ValueError("The uploaded audio file is empty.")

    samples = normalize_audio(samples)
    return AudioSignal(samples=samples, sample_rate=sample_rate, duration=samples.size / sample_rate)


def normalize_audio(samples: np.ndarray) -> np.ndarray:
    peak = np.max(np.abs(samples))
    if peak == 0:
        return samples.astype(np.float32)
    return (samples / peak).astype(np.float32)


def denoise_audio(samples: np.ndarray, sample_rate: int) -> np.ndarray:
    filtered = bandpass_filter(samples, sample_rate)
    gated = noise_gate(filtered)
    return normalize_audio(gated)


def bandpass_filter(samples: np.ndarray, sample_rate: int) -> np.ndarray:
    nyquist = sample_rate / 2
    low = 80 / nyquist
    high = min(5000 / nyquist, 0.98)
    sos = butter(8, [low, high], btype="bandpass", output="sos")
    return sosfiltfilt(sos, samples).astype(np.float32)


def noise_gate(samples: np.ndarray, threshold_ratio: float = 0.08) -> np.ndarray:
    frame_size = 1024
    hop = 256
    output = samples.copy()
    rms_values = librosa.feature.rms(y=samples, frame_length=frame_size, hop_length=hop)[0]
    threshold = max(float(np.median(rms_values) * 1.8), threshold_ratio * float(np.max(rms_values)))

    for index, rms in enumerate(rms_values):
        start = index * hop
        end = min(start + frame_size, output.size)
        if rms < threshold:
            output[start:end] *= 0.18

    return output.astype(np.float32)
