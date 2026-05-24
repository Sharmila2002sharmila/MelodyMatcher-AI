# MelodyMatcher AI

**MelodyMatcher AI** is an original ML-powered music project by **V. Sharmila**. It turns a hummed or sung audio clip into a melody fingerprint, filters background noise, visualizes the melody curve, and ranks similar reference songs through audio feature matching.

This project is inspired by the broad idea of human melody recognition, but it has been rebuilt with a new architecture, web UI, ML pipeline, feature extraction workflow, branding, documentation, and folder structure.

## Author

- **Name:** V. Sharmila
- **GitHub:** [Sharmila2002sharmila](https://github.com/Sharmila2002sharmila)
- **Email:** sharmilasharmila9498@gmail.com

## Core Features

- Web-based upload UI instead of CLI-only interaction
- MP3 and WAV upload support
- Audio denoising with band-pass filtering and noise gating
- Melody feature extraction using pitch, tempo, RMS energy, and chroma
- ML-style similarity ranking using cosine similarity, tempo alignment, and voiced-signal confidence
- Melody visualization graph for pitch and energy
- Upload history stored locally on the server
- Original branding, UI, layout, and documentation

## Tech Stack

- **Backend:** FastAPI
- **ML/audio:** Librosa, NumPy, SciPy, Scikit-learn
- **Frontend:** HTML, CSS, JavaScript, Canvas API
- **Storage:** JSON-based local upload history
- **Supported audio:** `.mp3`, `.wav`

## Project Structure

```text
MelodyMatcherAI/
  src/
    app.py                     # FastAPI app and API routes
    history.py                 # Upload history storage
    schemas.py                 # API response models
    audio/
      preprocessing.py         # File validation, loading, denoising
      features.py              # Pitch/chroma/tempo/fingerprint extraction
      matcher.py               # ML-style similarity scoring
    data/
      reference_library.py     # Demo reference melody library
    ui/
      templates/index.html     # Web UI
      static/app.js            # Upload, graph, history, API calls
      static/styles.css        # Original visual design
  docs/
  requirements.txt
  pyproject.toml
  README.md
```

## How It Works

1. User uploads an MP3 or WAV humming clip.
2. The backend validates and loads audio with Librosa.
3. The preprocessing layer normalizes audio, applies a vocal-friendly band-pass filter, and reduces low-energy noise.
4. The feature extractor estimates pitch with `pyin`, extracts tempo, RMS energy, and chroma.
5. A melody fingerprint is generated from pitch statistics, pitch movement, energy, and chroma balance.
6. The matcher compares that fingerprint against a reference library and returns ranked matches.
7. The frontend draws the pitch and energy graph and saves the analysis in upload history.

## Setup Instructions

Create and activate a virtual environment:

```bash
cd MelodyMatcherAI
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
uvicorn src.app:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

## API Endpoints

```text
GET  /
GET  /api/history
POST /api/match
```

For `/api/match`, send a multipart form request with a `file` field containing an MP3 or WAV file.

## Fresh GitHub Upload Commands

Use these commands to upload this as a fresh repository with no old commit history:

```bash
cd "D:\Full Stack project\MelodyMatcherAI"

git init
git branch -M main
git config user.name "V. Sharmila"
git config user.email "sharmilasharmila9498@gmail.com"

git add .
git commit -m "Initial commit for MelodyMatcher AI"

git remote add origin https://github.com/Sharmila2002sharmila/MelodyMatcher-AI.git
git push -u origin main
```

Create an empty GitHub repo named `MelodyMatcher-AI` before running the final push.

## Deployment Options

### Render

Use Render for the easiest FastAPI deployment.

- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn src.app:app --host 0.0.0.0 --port $PORT`
- Runtime: Python 3.10+

### Hugging Face Spaces

Good for ML demos and portfolio sharing.

- Use a Docker Space or Python Space.
- Keep sample audio small.
- Add a model card explaining the melody matching pipeline.

### Railway

Useful for quick web API deployment.

- Add `requirements.txt`.
- Use start command: `uvicorn src.app:app --host 0.0.0.0 --port $PORT`

## Tech Stack Improvements

- Replace the demo reference library with a real labeled song database.
- Store embeddings in PostgreSQL with `pgvector`.
- Use Celery/RQ for background audio processing.
- Add S3 or Cloudinary for uploaded audio storage.
- Add authentication so each user has private upload history.
- Add Docker for repeatable deployment.

## Unique AI/Music Feature Ideas

- Train a Siamese neural network for melody similarity.
- Add humming-to-MIDI conversion.
- Add key detection and automatic transposition before matching.
- Add lyric-free query by humming with top-k retrieval.
- Add genre and mood classification from melody features.
- Add vocal quality scoring: pitch stability, range, and rhythm consistency.
- Add automatic accompaniment generation from detected key and tempo.
- Add a recommender that learns from user-selected correct matches.
- Add spectrogram and chromagram visualizations.
- Add multilingual music search with Indian classical raga-style tags.

## Originality Note

MelodyMatcher AI is a new project authored for V. Sharmila. It uses a fresh ML architecture, web workflow, feature pipeline, UI, branding, folder structure, and README.
