const form = document.querySelector("#uploadForm");
const fileInput = document.querySelector("#audioFile");
const fileName = document.querySelector("#fileName");
const statusText = document.querySelector("#statusText");
const matches = document.querySelector("#matches");
const historyList = document.querySelector("#historyList");
const tempoBadge = document.querySelector("#tempoBadge");
const voiceBadge = document.querySelector("#voiceBadge");
const canvas = document.querySelector("#melodyChart");
const ctx = canvas.getContext("2d");

fileInput.addEventListener("change", () => {
  fileName.textContent = fileInput.files[0]?.name || "Drop or select a humming clip";
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!fileInput.files[0]) return;

  const formData = new FormData();
  formData.append("file", fileInput.files[0]);
  statusText.textContent = "Analyzing audio and extracting melody features...";
  matches.innerHTML = "";

  try {
    const response = await fetch("/api/match", { method: "POST", body: formData });
    const payload = await response.json();

    if (!response.ok) {
      throw new Error(payload.detail || "Unable to analyze this audio file.");
    }

    statusText.textContent = `Analyzed ${payload.filename} in ${payload.duration}s.`;
    tempoBadge.textContent = `Tempo: ${payload.tempo} BPM`;
    voiceBadge.textContent = `Voiced signal: ${Math.round(payload.voiced_ratio * 100)}%`;
    drawMelody(payload.pitch_midi, payload.energy);
    renderMatches(payload.matches);
    await renderHistory();
  } catch (error) {
    statusText.textContent = error.message;
  }
});

function drawMelody(pitch, energy) {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "#fff8ee";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  drawGrid();
  drawSeries(energy, "#2dd4bf", 0.55, true);
  drawSeries(pitch, "#ff5a5f", 1, false);
}

function drawGrid() {
  ctx.strokeStyle = "#e4d6c7";
  ctx.lineWidth = 1;
  for (let x = 0; x <= canvas.width; x += 90) {
    ctx.beginPath();
    ctx.moveTo(x, 0);
    ctx.lineTo(x, canvas.height);
    ctx.stroke();
  }
  for (let y = 0; y <= canvas.height; y += 68) {
    ctx.beginPath();
    ctx.moveTo(0, y);
    ctx.lineTo(canvas.width, y);
    ctx.stroke();
  }
}

function drawSeries(values, color, alpha, fill) {
  const clean = values.filter((value) => Number.isFinite(value));
  if (!clean.length) return;

  const max = Math.max(...clean);
  const min = Math.min(...clean);
  const range = max - min || 1;

  ctx.beginPath();
  values.forEach((value, index) => {
    const x = (index / Math.max(values.length - 1, 1)) * canvas.width;
    const normalized = (value - min) / range;
    const y = canvas.height - normalized * (canvas.height - 36) - 18;
    if (index === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  });

  ctx.globalAlpha = alpha;
  ctx.strokeStyle = color;
  ctx.lineWidth = fill ? 2 : 3;
  ctx.stroke();
  ctx.globalAlpha = 1;
}

function renderMatches(items) {
  matches.innerHTML = items.map((item) => `
    <article class="match-card">
      <span>${item.genre}</span>
      <h3>${item.title}</h3>
      <p>${item.artist} / ${item.mood}</p>
      <strong>${item.confidence}% match</strong>
      <small>${item.reason}</small>
    </article>
  `).join("");
}

async function renderHistory() {
  const response = await fetch("/api/history");
  const payload = await response.json();
  const items = payload.history || [];

  historyList.innerHTML = items.length
    ? items.map((item) => `
        <article>
          <strong>${item.filename}</strong>
          <span>${item.top_match} / ${item.confidence}%</span>
          <small>${new Date(item.created_at).toLocaleString()}</small>
        </article>
      `).join("")
    : "<article>No uploads analyzed yet.</article>";
}

drawMelody([50, 54, 57, 59, 57, 62, 64, 63, 60, 58], [0.2, 0.4, 0.7, 0.5, 0.8, 0.9, 0.45, 0.3]);
renderHistory();
