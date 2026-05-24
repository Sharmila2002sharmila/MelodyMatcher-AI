from __future__ import annotations

import shutil
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from src.audio.features import extract_melody_features
from src.audio.matcher import rank_matches
from src.audio.preprocessing import denoise_audio, load_audio, validate_audio_file
from src.history import load_history, save_history_item


BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = Path("uploads")

app = FastAPI(
    title="MelodyMatcher AI",
    description="Web-based melody matching ML project by V. Sharmila.",
    version="1.0.0",
)

templates = Jinja2Templates(directory=str(BASE_DIR / "src" / "ui" / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "src" / "ui" / "static")), name="static")


@app.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/history")
def get_history() -> dict:
    return {"history": load_history()}


@app.post("/api/match")
async def match_melody(file: UploadFile = File(...)) -> dict:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Upload a valid MP3 or WAV file.")

    extension = Path(file.filename).suffix.lower()
    safe_name = f"upload{extension}"
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    destination = UPLOAD_DIR / safe_name

    try:
        validate_audio_file(Path(file.filename))
        with destination.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        signal = load_audio(destination)
        cleaned = denoise_audio(signal.samples, signal.sample_rate)
        features = extract_melody_features(cleaned, signal.sample_rate)
        matches = rank_matches(features)
        top = matches[0]
        history_item = save_history_item(
            filename=file.filename,
            duration=signal.duration,
            top_match=top.title,
            confidence=top.confidence,
        )

        return {
            "filename": file.filename,
            "duration": round(signal.duration, 2),
            "tempo": round(features.tempo, 2),
            "voiced_ratio": features.voiced_ratio,
            "pitch_midi": features.pitch_midi,
            "energy": features.energy,
            "matches": [match.__dict__ for match in matches],
            "history_item": history_item.__dict__,
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    finally:
        await file.close()
