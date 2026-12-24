from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

router = APIRouter()

SAVE_DIR = Path("data")
SAVE_FILE = SAVE_DIR / "focus_hq.json"


class HQPayload(BaseModel):
    data: dict[str, Any]


@router.get("/api/hq/state")
async def get_hq_state():
    if not SAVE_FILE.exists():
        return {"ok": True, "data": None}
    try:
        return {"ok": True, "data": json.loads(SAVE_FILE.read_text(encoding="utf-8"))}
    except Exception:
        return {"ok": False, "data": None}


@router.post("/api/hq/state")
async def save_hq_state(payload: HQPayload):
    try:
        SAVE_DIR.mkdir(parents=True, exist_ok=True)
        SAVE_FILE.write_text(json.dumps(payload.data, indent=2), encoding="utf-8")
        return {"ok": True}
    except Exception:
        return {"ok": False, "error": "Disk save unavailable; kept in browser storage."}


HQ_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Focus HQ // JARVIS</title>
<style>
  :root {
    --bg: #090d16;
    --panel: #0f172a;
    --card: #162032;
    --border: rgba(148, 163, 184, 0.2);
    --text: #e2e8f0;
    --muted: #94a3b8;
    --accent: #a78bfa;
    --cyan: #38bdf8;
    --green: #34d399;
    --amber: #fbbf24;
    --red: #f87171;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0; min-height: 100%;
    background: var(--bg); color: var(--text);
    font-family: Inter, system-ui, -apple-system, Segoe UI, sans-serif;
  }
  .topbar {
    position: sticky; top: 0; z-index: 10;
    display: flex; align-items: center; justify-content: space-between;
    padding: 12px 18px; background: rgba(15, 23, 42, 0.9);
    backdrop-filter: blur(12px); border-bottom: 1px solid var(--border);
  }
  .brand { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 15px; }
  .brand a {
    color: var(--muted); text-decoration: none; font-size: 12px; font-weight: 600;
    border: 1px solid var(--border); border-radius: 8px; padding: 4px 9px;
  }
  .brand a:hover { color: #fff; border-color: var(--accent); }
  .save-badge { font-size: 12px; color: var(--green); }

  .layout {
    max-width: 1280px; margin: 0 auto; padding: 18px;
    display: grid; grid-template-columns: 320px 1fr; gap: 18px;
  }
  @media (max-width: 920px) { .layout { grid-template-columns: 1fr; } }

  .panel {
    background: var(--panel); border: 1px solid var(--border);
    border-radius: 16px; padding: 16px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
  }
  .panel h2 {
    margin: 0 0 12px; font-size: 13px; text-transform: uppercase;
    letter-spacing: 0.08em; color: var(--muted);
  }

  /* Timer */
  .timer-display {
    font-size: 54px; font-weight: 800; text-align: center;
    letter-spacing: 0.04em; margin: 10px 0 14px;
    font-variant-numeric: tabular-nums; color: #f8fafc;
  }
  .row { display: flex; gap: 8px; flex-wrap: wrap; justify-content: center; }
  .btn {
    background: rgba(255,255,255,0.06); color: var(--text);
    border: 1px solid var(--border); border-radius: 9px;
    padding: 7px 12px; font-size: 12px; font-weight: 700; cursor: pointer;
    transition: all 0.12s ease;
  }
  .btn:hover { border-color: var(--accent); background: rgba(167,139,250,0.16); }
  .btn.active { background: var(--accent); color: #090d16; border-color: var(--accent); }
  .btn.primary { background: var(--cyan); color: #090d16; border-color: var(--cyan); }

  /* Ambient */
  .slider-row {
    display: flex; align-items: center; justify-content: space-between;
    gap: 10px; margin-bottom: 10px; font-size: 13px;
  }
  .slider-row input[type="range"] { flex: 1; accent-color: var(--accent); }

  /* Habits */
  .habit-add { display: flex; gap: 6px; margin-bottom: 10px; }
  .input {
    flex: 1; background: rgba(255,255,255,0.05); color: var(--text);
    border: 1px solid var(--border); border-radius: 8px; padding: 7px 10px; font-size: 13px;
    outline: none;
  }
  .input:focus { border-color: var(--accent); }
  .habit-item {
    display: flex; align-items: center; justify-content: space-between;
    gap: 8px; padding: 8px 10px; border-radius: 10px;
    background: var(--card); border: 1px solid var(--border); margin-bottom: 6px;
    font-size: 13px;
  }
  .habit-item label { display: flex; align-items: center; gap: 8px; cursor: pointer; flex: 1; }
  .habit-item input[type="checkbox"] { width: 16px; height: 16px; accent-color: var(--green); }
  .habit-item.done span { text-decoration: line-through; color: var(--muted); }
  .del-btn {
    background: none; border: none; color: var(--muted); cursor: pointer; font-size: 14px;
  }
  .del-btn:hover { color: var(--red); }

  /* Kanban */
  .kanban-head {
    display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap;
  }
  select.input { flex: 0 0 auto; max-width: 120px; }
  .board {
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px;
  }
  @media (max-width: 720px) { .board { grid-template-columns: 1fr; } }
  .col {
    background: rgba(2, 6, 23, 0.45); border: 1px solid var(--border);
    border-radius: 14px; padding: 10px; min-height: 360px;
    display: flex; flex-direction: column; gap: 8px;
  }
  .col.drag-over { border-color: var(--accent); background: rgba(167,139,250,0.08); }
  .col-title {
    display: flex; align-items: center; justify-content: space-between;
    font-size: 12px; font-weight: 800; text-transform: uppercase;
    letter-spacing: 0.06em; padding: 2px 4px 6px; color: var(--muted);
  }
  .count {
    background: rgba(255,255,255,0.08); padding: 2px 7px; border-radius: 999px; font-size: 11px;
  }
  .task {
    background: var(--card); border: 1px solid var(--border); border-radius: 11px;
    padding: 10px; cursor: grab; display: flex; flex-direction: column; gap: 6px;
  }
  .task:active { cursor: grabbing; }
  .task-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
  .task-text { font-size: 13px; line-height: 1.4; }
  .tag {
    font-size: 10px; font-weight: 700; text-transform: uppercase;
    padding: 2px 7px; border-radius: 999px; align-self: flex-start;
  }
  .tag.high { background: rgba(248,113,113,0.18); color: var(--red); }
  .tag.med { background: rgba(251,191,36,0.18); color: var(--amber); }
  .tag.low { background: rgba(52,211,153,0.18); color: var(--green); }
  .task-moves { display: flex; gap: 4px; }
  .mini-btn {
    background: rgba(255,255,255,0.05); color: var(--muted);
    border: 1px solid var(--border); border-radius: 6px;
    font-size: 10px; padding: 2px 6px; cursor: pointer;
  }
  .mini-btn:hover { color: #fff; border-color: var(--accent); }
</style>
</head>
<body>
<div class="topbar">
  <div class="brand">
    <a href="/launcher">← Apps</a>
    <span>🎯 Focus HQ</span>
  </div>
  <div class="save-badge" id="save-badge">Saved</div>
</div>

<div class="layout">
  <div style="display:flex;flex-direction:column;gap:18px;">
    <!-- Pomodoro -->
    <div class="panel">
      <h2>Pomodoro Timer</h2>
      <div class="row" style="margin-bottom:6px;">
        <button class="btn active" id="pm-focus" onclick="setTimerMode('focus', 25)">Focus</button>
        <button class="btn" id="pm-short" onclick="setTimerMode('short', 5)">Short</button>
        <button class="btn" id="pm-long" onclick="setTimerMode('long', 15)">Long</button>
      </div>
      <div class="timer-display" id="timer">25:00</div>
      <div class="row">
        <button class="btn primary" id="btn-start" onclick="toggleTimer()">Start</button>
        <button class="btn" onclick="resetTimer()">Reset</button>
      </div>
      <div style="text-align:center;font-size:12px;color:var(--muted);margin-top:10px;">
        Sessions today: <strong id="sess-count" style="color:var(--text);">0</strong>
      </div>
    </div>

    <!-- Ambient Sound -->
    <div class="panel">
      <h2>Ambient Mixer</h2>
      <div class="slider-row">
        <span>🌧️ Rain</span>
        <input type="range" min="0" max="100" value="0" id="vol-rain" oninput="setAmbient('rain', this.value)" />
      </div>
      <div class="slider-row">
        <span>🌊 Noise</span>
        <input type="range" min="0" max="100" value="0" id="vol-brown" oninput="setAmbient('brown', this.value)" />
      </div>
      <div class="slider-row">
        <span>✨ Hum</span>
        <input type="range" min="0" max="100" value="0" id="vol-hum" oninput="setAmbient('hum', this.value)" />
      </div>
      <div style="font-size:11px;color:var(--muted);">Drag any slider up to start synthesized focus audio.</div>
    </div>

    <!-- Daily Habits -->
    <div class="panel">
      <h2>Daily Checklist</h2>
      <div class="habit-add">
        <input class="input" id="habit-in" placeholder="Add daily habit..." onkeydown="if(event.key==='Enter')addHabit()" />
        <button class="btn" onclick="addHabit()">+</button>
      </div>
      <div id="habit-list"></div>
    </div>
  </div>

  <!-- Kanban -->
  <div class="panel">
    <h2>Project Kanban Board</h2>
    <div class="kanban-head">
      <input class="input" id="task-in" placeholder="Add a new task..." onkeydown="if(event.key==='Enter')addTask()" />
      <select class="input" id="task-prio">
        <option value="med">Medium</option>
        <option value="high">High</option>
        <option value="low">Low</option>
      </select>
      <button class="btn primary" onclick="addTask()">+ Add Task</button>
    </div>
    <div class="board">
      <div class="col" data-col="todo" ondragover="onDragOver(event)" ondragleave="onDragLeave(event)" ondrop="onDrop(event,'todo')">
        <div class="col-title"><span>To Do</span><span class="count" id="cnt-todo">0</span></div>
        <div id="col-todo" style="display:flex;flex-direction:column;gap:8px;"></div>
      </div>
      <div class="col" data-col="doing" ondragover="onDragOver(event)" ondragleave="onDragLeave(event)" ondrop="onDrop(event,'doing')">
        <div class="col-title"><span>Doing</span><span class="count" id="cnt-doing">0</span></div>
        <div id="col-doing" style="display:flex;flex-direction:column;gap:8px;"></div>
      </div>
      <div class="col" data-col="done" ondragover="onDragOver(event)" ondragleave="onDragLeave(event)" ondrop="onDrop(event,'done')">
        <div class="col-title"><span>Done</span><span class="count" id="cnt-done">0</span></div>
        <div id="col-done" style="display:flex;flex-direction:column;gap:8px;"></div>
      </div>
    </div>
  </div>
</div>

<script>
(() => {
  const LS_KEY = "jarvis_focus_hq_v1";
  let state = {
    tasks: [
      { id: "t1", text: "Outline next JARVIS app", prio: "high", col: "todo" },
      { id: "t2", text: "Organize notes in Markdown Vault", prio: "med", col: "doing" },
      { id: "t3", text: "Ship Focus HQ to /launcher", prio: "low", col: "done" },
    ],
    habits: [
      { id: "h1", text: "25 min deep focus block", done: false },
      { id: "h2", text: "Drink water", done: false },
      { id: "h3", text: "Review tomorrow's tasks", done: false },
    ],
    sessions: 0,
  };
  let saveTimer = null;
  let draggedId = null;

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function persist() {
    localStorage.setItem(LS_KEY, JSON.stringify(state));
    const badge = document.getElementById("save-badge");
    badge.textContent = "Saving...";
    clearTimeout(saveTimer);
    saveTimer = setTimeout(async () => {
      try {
        await fetch("/api/hq/state", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ data: state }),
        });
      } catch (e) {}
      badge.textContent = "Saved";
    }, 350);
  }

  // Timer
  let modeMins = 25;
  let remaining = 25 * 60;
  let running = false;
  let tickInt = null;

  function fmtTime(sec) {
    const m = String(Math.floor(sec / 60)).padStart(2, "0");
    const s = String(sec % 60).padStart(2, "0");
    return `${m}:${s}`;
  }
  function renderTimer() {
    document.getElementById("timer").textContent = fmtTime(remaining);
    document.getElementById("btn-start").textContent = running ? "Pause" : "Start";
    document.getElementById("sess-count").textContent = state.sessions || 0;
  }
  function chime() {
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.frequency.value = 660;
      gain.gain.setValueAtTime(0.18, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.7);
      osc.connect(gain); gain.connect(ctx.destination);
      osc.start(); osc.stop(ctx.currentTime + 0.72);
    } catch (e) {}
  }
  window.setTimerMode = (id, mins) => {
    running = false; clearInterval(tickInt);
    modeMins = mins; remaining = mins * 60;
    ["focus", "short", "long"].forEach(k => document.getElementById("pm-" + k).classList.toggle("active", k === id));
    renderTimer();
  };
  window.toggleTimer = () => {
    if (running) {
      running = false; clearInterval(tickInt); renderTimer(); return;
    }
    running = true;
    tickInt = setInterval(() => {
      remaining--;
      if (remaining <= 0) {
        remaining = 0; running = false; clearInterval(tickInt);
        if (modeMins === 25) { state.sessions = (state.sessions || 0) + 1; persist(); }
        chime();
      }
      renderTimer();
    }, 1000);
    renderTimer();
  };
  window.resetTimer = () => {
    running = false; clearInterval(tickInt);
    remaining = modeMins * 60; renderTimer();
  };

  // Ambient Web Audio synthesizer
  let audioCtx = null;
  const ambientGains = {};
  function ensureAudio() {
    if (audioCtx) return audioCtx;
    audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    const bufSize = audioCtx.sampleRate * 2;

    // Rain (filtered white noise)
    const wBuf = audioCtx.createBuffer(1, bufSize, audioCtx.sampleRate);
    const wData = wBuf.getChannelData(0);
    for (let i = 0; i < bufSize; i++) wData[i] = Math.random() * 2 - 1;
    const rainSrc = audioCtx.createBufferSource();
    rainSrc.buffer = wBuf; rainSrc.loop = true;
    const rainFilter = audioCtx.createBiquadFilter();
    rainFilter.type = "bandpass"; rainFilter.frequency.value = 1100; rainFilter.Q.value = 0.6;
    const rainGain = audioCtx.createGain(); rainGain.gain.value = 0;
    rainSrc.connect(rainFilter); rainFilter.connect(rainGain); rainGain.connect(audioCtx.destination);
    rainSrc.start();
    ambientGains.rain = rainGain;

    // Brown noise
    const bBuf = audioCtx.createBuffer(1, bufSize, audioCtx.sampleRate);
    const bData = bBuf.getChannelData(0);
    let last = 0;
    for (let i = 0; i < bufSize; i++) {
      const white = Math.random() * 2 - 1;
      bData[i] = (last + 0.02 * white) / 1.02;
      last = bData[i];
      bData[i] *= 3.0;
    }
    const brownSrc = audioCtx.createBufferSource();
    brownSrc.buffer = bBuf; brownSrc.loop = true;
    const brownGain = audioCtx.createGain(); brownGain.gain.value = 0;
    brownSrc.connect(brownGain); brownGain.connect(audioCtx.destination);
    brownSrc.start();
    ambientGains.brown = brownGain;

    // Soft Hum
    const humOsc = audioCtx.createOscillator();
    humOsc.type = "sine"; humOsc.frequency.value = 136.1;
    const humGain = audioCtx.createGain(); humGain.gain.value = 0;
    humOsc.connect(humGain); humGain.connect(audioCtx.destination);
    humOsc.start();
    ambientGains.hum = humGain;

    return audioCtx;
  }
  window.setAmbient = (kind, val) => {
    const v = Number(val) / 100;
    if (v === 0 && !audioCtx) return;
    ensureAudio();
    if (audioCtx.state === "suspended") audioCtx.resume();
    const scale = kind === "hum" ? 0.06 : kind === "rain" ? 0.16 : 0.22;
    ambientGains[kind].gain.setTargetAtTime(v * scale, audioCtx.currentTime, 0.05);
  };

  // Habits
  function renderHabits() {
    const el = document.getElementById("habit-list");
    el.innerHTML = state.habits.map(h => `
      <div class="habit-item ${h.done ? "done" : ""}">
        <label>
          <input type="checkbox" ${h.done ? "checked" : ""} onchange="toggleHabit('${h.id}')" />
          <span>${esc(h.text)}</span>
        </label>
        <button class="del-btn" onclick="delHabit('${h.id}')">×</button>
      </div>
    `).join("");
  }
  window.addHabit = () => {
    const inp = document.getElementById("habit-in");
    const t = inp.value.trim();
    if (!t) return;
    state.habits.push({ id: "h_" + Date.now(), text: t, done: false });
    inp.value = "";
    renderHabits(); persist();
  };
  window.toggleHabit = (id) => {
    const h = state.habits.find(x => x.id === id);
    if (h) { h.done = !h.done; renderHabits(); persist(); }
  };
  window.delHabit = (id) => {
    state.habits = state.habits.filter(x => x.id !== id);
    renderHabits(); persist();
  };

  // Kanban
  function renderBoard() {
    ["todo", "doing", "done"].forEach(col => {
      const items = state.tasks.filter(t => t.col === col);
      document.getElementById("cnt-" + col).textContent = items.length;
      document.getElementById("col-" + col).innerHTML = items.map(t => `
        <div class="task" draggable="true" ondragstart="onDragStart('${t.id}')">
          <div class="task-top">
            <div class="task-text">${esc(t.text)}</div>
            <button class="del-btn" onclick="delTask('${t.id}')">×</button>
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span class="tag ${t.prio}">${t.prio}</span>
            <div class="task-moves">
              ${col !== "todo" ? `<button class="mini-btn" onclick="moveTask('${t.id}','todo')">←</button>` : ""}
              ${col === "todo" ? `<button class="mini-btn" onclick="moveTask('${t.id}','doing')">→</button>` : ""}
              ${col === "doing" ? `<button class="mini-btn" onclick="moveTask('${t.id}','done')">✓</button>` : ""}
            </div>
          </div>
        </div>
      `).join("");
    });
  }
  window.addTask = () => {
    const inp = document.getElementById("task-in");
    const t = inp.value.trim();
    if (!t) return;
    const prio = document.getElementById("task-prio").value;
    state.tasks.unshift({ id: "t_" + Date.now(), text: t, prio, col: "todo" });
    inp.value = "";
    renderBoard(); persist();
  };
  window.delTask = (id) => {
    state.tasks = state.tasks.filter(x => x.id !== id);
    renderBoard(); persist();
  };
  window.moveTask = (id, col) => {
    const t = state.tasks.find(x => x.id === id);
    if (t) { t.col = col; renderBoard(); persist(); }
  };
  window.onDragStart = (id) => { draggedId = id; };
  window.onDragOver = (e) => { e.preventDefault(); e.currentTarget.classList.add("drag-over"); };
  window.onDragLeave = (e) => { e.currentTarget.classList.remove("drag-over"); };
  window.onDrop = (e, col) => {
    e.preventDefault();
    e.currentTarget.classList.remove("drag-over");
    if (draggedId) { moveTask(draggedId, col); draggedId = null; }
  };

  async function init() {
    let loaded = null;
    try {
      const r = await fetch("/api/hq/state");
      if (r.ok) {
        const d = await r.json();
        if (d.ok && d.data) loaded = d.data;
      }
    } catch (e) {}
    if (!loaded) {
      const raw = localStorage.getItem(LS_KEY);
      if (raw) { try { loaded = JSON.parse(raw); } catch (e) {} }
    }
    if (loaded) state = { ...state, ...loaded };
    renderTimer(); renderHabits(); renderBoard();
  }
  init();
})();
</script>
</body>
</html>
"""


@router.get("/hq", response_class=HTMLResponse)
async def hq_home():
    return HTMLResponse(HQ_HTML)
