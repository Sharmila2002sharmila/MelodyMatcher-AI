# MelodyMatcher AI Model Card

## Intended Use

MelodyMatcher AI is intended for educational and portfolio use. It demonstrates how a hummed melody can be transformed into interpretable audio features and compared with a reference library.

## Current Model

The current version uses classical audio ML features:

- Fundamental frequency estimation with `librosa.pyin`
- RMS energy extraction
- Chroma feature extraction
- Tempo estimation
- Melody fingerprint construction
- Cosine similarity scoring with tempo and voiced-signal adjustments

## Limitations

- The included reference library is a small demo dataset.
- Accuracy depends on audio quality and clear humming.
- Polyphonic music and heavy background noise can reduce pitch detection quality.
- This is not yet trained on a large production music corpus.

## Responsible Improvements

- Add a larger licensed dataset.
- Add evaluation metrics such as top-k accuracy and mean reciprocal rank.
- Add privacy controls for uploaded user audio.
- Add model versioning for repeatable experiments.
