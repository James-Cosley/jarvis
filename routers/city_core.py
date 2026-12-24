from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

router = APIRouter()

SAVE_DIR = Path("data")
SAVE_FILE = SAVE_DIR / "minicity_saves.json"


class CitySaveIn(BaseModel):
    slot: str = Field(default="default", min_length=1, max_length=40)
    name: str = Field(default="My City", min_length=1, max_length=60)
    state: dict[str, Any]


def _load_all_saves() -> dict[str, Any]:
    if not SAVE_FILE.exists():
        return {}
    try:
        return json.loads(SAVE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _write_all_saves(data: dict[str, Any]) -> None:
    SAVE_DIR.mkdir(parents=True, exist_ok=True)
    SAVE_FILE.write_text(json.dumps(data), encoding="utf-8")


@router.get("/api/city/saves")
async def city_list_saves():
    saves = _load_all_saves()
    return {
        "ok": True,
        "saves": [
            {"slot": k, "name": v.get("name", k)}
            for k, v in saves.items()
        ],
    }


@router.get("/api/city/saves/{slot}")
async def city_get_save(slot: str):
    saves = _load_all_saves()
    if slot not in saves:
        raise HTTPException(status_code=404, detail="Save slot not found")
    return {"ok": True, "slot": slot, **saves[slot]}


@router.post("/api/city/saves")
async def city_put_save(payload: CitySaveIn):
    saves = _load_all_saves()
    saves[payload.slot] = {"name": payload.name, "state": payload.state}
    try:
        _write_all_saves(saves)
    except Exception:
        return {"ok": False, "error": "Disk save unavailable; use browser save."}
    return {"ok": True, "slot": payload.slot, "name": payload.name}


CITY_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Mini-City // Grid Architect</title>
<style>
  :root {
    --bg: #0b1220;
    --panel: rgba(15, 23, 42, 0.88);
    --border: rgba(148, 163, 184, 0.22);
    --text: #e2e8f0;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --green: #34d399;
    --amber: #fbbf24;
    --red: #f87171;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0; width: 100%; height: 100%;
    overflow: hidden; background: var(--bg); color: var(--text);
    font-family: Inter, system-ui, -apple-system, Segoe UI, sans-serif;
    user-select: none;
  }
  canvas { display: block; width: 100%; height: 100%; cursor: crosshair; }

  .hud-top {
    position: fixed; top: 12px; left: 12px; right: 12px;
    display: flex; align-items: center; justify-content: space-between;
    gap: 10px; pointer-events: none; z-index: 10; flex-wrap: wrap;
  }
  .pill {
    pointer-events: auto;
    background: var(--panel); border: 1px solid var(--border);
    backdrop-filter: blur(12px); border-radius: 14px;
    padding: 8px 14px; display: flex; align-items: center; gap: 14px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.35);
    font-size: 13px;
  }
  .brand { font-weight: 800; letter-spacing: 0.02em; display: flex; align-items: center; gap: 8px; }
  .brand a {
    color: var(--muted); text-decoration: none; font-weight: 600; font-size: 12px;
    border: 1px solid var(--border); border-radius: 8px; padding: 3px 8px;
  }
  .brand a:hover { color: #fff; border-color: var(--accent); }
  .stat { display: flex; flex-direction: column; line-height: 1.1; }
  .stat .lbl { font-size: 10px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.06em; }
  .stat .val { font-weight: 700; font-size: 13px; margin-top: 2px; }
  .val.good { color: var(--green); }
  .val.warn { color: var(--amber); }
  .val.bad { color: var(--red); }

  .controls { display: flex; align-items: center; gap: 6px; }
  .btn {
    background: rgba(255,255,255,0.06); color: var(--text);
    border: 1px solid var(--border); border-radius: 9px;
    padding: 6px 10px; font-size: 12px; font-weight: 600; cursor: pointer;
    transition: all 0.12s ease;
  }
  .btn:hover { border-color: var(--accent); background: rgba(56,189,248,0.14); }
  .btn.active { background: var(--accent); color: #0b1220; border-color: var(--accent); }

  .dock {
    position: fixed; bottom: 14px; left: 50%; transform: translateX(-50%);
    background: var(--panel); border: 1px solid var(--border);
    backdrop-filter: blur(12px); border-radius: 18px;
    padding: 8px; display: flex; align-items: center; gap: 6px;
    box-shadow: 0 12px 40px rgba(0,0,0,0.45); z-index: 10;
    max-width: calc(100vw - 24px); overflow-x: auto;
  }
  .tool {
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    min-width: 72px; padding: 8px 10px; border-radius: 12px;
    border: 1px solid transparent; background: rgba(255,255,255,0.04);
    color: var(--text); cursor: pointer; transition: all 0.12s ease; gap: 2px;
  }
  .tool:hover { background: rgba(255,255,255,0.1); }
  .tool.active { border-color: var(--accent); background: rgba(56,189,248,0.2); }
  .tool .ico { font-size: 18px; line-height: 1; }
  .tool .nm { font-size: 11px; font-weight: 700; white-space: nowrap; }
  .tool .cost { font-size: 10px; color: var(--muted); }

  .toast {
    position: fixed; bottom: 92px; left: 50%; transform: translateX(-50%);
    background: rgba(15,23,42,0.95); border: 1px solid var(--accent);
    color: #fff; padding: 8px 14px; border-radius: 999px; font-size: 12px;
    font-weight: 600; opacity: 0; pointer-events: none; transition: opacity 0.2s ease;
    z-index: 20;
  }
  .toast.show { opacity: 1; }

  .hint {
    position: fixed; bottom: 14px; right: 14px; z-index: 9;
    font-size: 11px; color: var(--muted); background: rgba(15,23,42,0.65);
    border: 1px solid var(--border); padding: 6px 10px; border-radius: 10px;
    pointer-events: none;
  }
  @media (max-width: 900px) { .hint { display: none; } }
</style>
</head>
<body>
<canvas id="c"></canvas>

<div class="hud-top">
  <div class="pill">
    <div class="brand">
      <a href="/launcher">← Apps</a>
      <span>🏙️ Mini-City</span>
    </div>
    <div class="stat"><span class="lbl">Funds</span><span class="val good" id="s-money">$2,500</span></div>
    <div class="stat"><span class="lbl">Pop</span><span class="val" id="s-pop">0</span></div>
    <div class="stat"><span class="lbl">Power</span><span class="val" id="s-pwr">0/0</span></div>
    <div class="stat"><span class="lbl">Water</span><span class="val" id="s-wtr">0/0</span></div>
    <div class="stat"><span class="lbl">Happy</span><span class="val" id="s-hap">80%</span></div>
    <div class="stat"><span class="lbl">Day</span><span class="val" id="s-day">1 • 12:00</span></div>
  </div>
  <div class="pill controls">
    <button class="btn" id="spd-0" onclick="setSpeed(0)">⏸</button>
    <button class="btn active" id="spd-1" onclick="setSpeed(1)">1×</button>
    <button class="btn" id="spd-2" onclick="setSpeed(2)">2×</button>
    <button class="btn" id="btn-cycle" onclick="toggleNightMode()">Cycle: Auto</button>
    <button class="btn" onclick="loadStarter()">Starter</button>
    <button class="btn" onclick="saveCity()">Save</button>
    <button class="btn" onclick="loadCity()">Load</button>
    <button class="btn" onclick="resetCity()">Clear</button>
  </div>
</div>

<div class="dock" id="dock"></div>
<div class="toast" id="toast"></div>
<div class="hint">Left-drag: Build • Right-drag / WASD: Pan • Scroll: Zoom</div>

<script>
(() => {
  const GRID = 24;
  const TILE_W = 58;
  const TILE_H = 29;

  const TOOLS = [
    { id: "road", name: "Road", ico: "🛣️", cost: 10 },
    { id: "res", name: "Homes", ico: "🏠", cost: 50 },
    { id: "com", name: "Shops", ico: "🏬", cost: 80 },
    { id: "ind", name: "Factory", ico: "🏭", cost: 100 },
    { id: "power", name: "Power", ico: "⚡", cost: 220 },
    { id: "water", name: "Water", ico: "💧", cost: 180 },
    { id: "park", name: "Park", ico: "🌳", cost: 40 },
    { id: "bulldoze", name: "Clear", ico: "🧨", cost: 5 },
  ];

  const EMPTY = () => ({ type: "grass", lvl: 0, pwr: false, wtr: false, growth: 0 });
  let grid = Array.from({ length: GRID }, () => Array.from({ length: GRID }, EMPTY));

  let money = 2500;
  let day = 1;
  let hour = 10.5;
  let speed = 1;
  let nightMode = "auto"; // auto | day | night
  let activeTool = "road";
  let hover = null;
  let cars = [];
  let pop = 0, pwrCap = 0, pwrUse = 0, wtrCap = 0, wtrUse = 0, happiness = 80;

  const cam = { x: 0, y: 120, zoom: 1.0 };
  const canvas = document.getElementById("c");
  const ctx = canvas.getContext("2d");

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = innerWidth * dpr;
    canvas.height = innerHeight * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  addEventListener("resize", resize);
  resize();

  function toast(msg) {
    const el = document.getElementById("toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(() => el.classList.remove("show"), 1800);
  }

  // Render dock
  const dock = document.getElementById("dock");
  TOOLS.forEach(t => {
    const b = document.createElement("button");
    b.className = "tool" + (t.id === activeTool ? " active" : "");
    b.dataset.id = t.id;
    b.innerHTML = `<span class="ico">${t.ico}</span><span class="nm">${t.name}</span><span class="cost">$${t.cost}</span>`;
    b.onclick = () => {
      activeTool = t.id;
      dock.querySelectorAll(".tool").forEach(x => x.classList.toggle("active", x.dataset.id === activeTool));
    };
    dock.appendChild(b);
  });

  function isoToScreen(gx, gy) {
    const sx = (gx - gy) * (TILE_W / 2) * cam.zoom + innerWidth / 2 + cam.x;
    const sy = (gx + gy) * (TILE_H / 2) * cam.zoom + cam.y;
    return [sx, sy];
  }

  function screenToIso(sx, sy) {
    const dx = (sx - innerWidth / 2 - cam.x) / cam.zoom;
    const dy = (sy - cam.y) / cam.zoom;
    const gx = Math.floor((dx / (TILE_W / 2) + dy / (TILE_H / 2)) / 2);
    const gy = Math.floor((dy / (TILE_H / 2) - dx / (TILE_W / 2)) / 2);
    if (gx >= 0 && gx < GRID && gy >= 0 && gy < GRID) return { x: gx, y: gy };
    return null;
  }

  function neighbors(x, y) {
    const res = [];
    if (x > 0) res.push([x - 1, y]);
    if (x < GRID - 1) res.push([x + 1, y]);
    if (y > 0) res.push([x, y - 1]);
    if (y < GRID - 1) res.push([x, y + 1]);
    return res;
  }

  function recomputeGrids() {
    pwrCap = 0; pwrUse = 0; wtrCap = 0; wtrUse = 0; pop = 0;
    let parks = 0, indCount = 0, zoneCount = 0;
    let poweredZones = 0, wateredZones = 0;

    for (let y = 0; y < GRID; y++) {
      for (let x = 0; x < GRID; x++) {
        const c = grid[y][x];
        c.pwr = false;
        c.wtr = false;
        if (c.type === "power") pwrCap += 40;
        if (c.type === "water") wtrCap += 40;
        if (c.type === "park") parks++;
        if (c.type === "ind") indCount++;
      }
    }

    const propagate = (sourceType, prop) => {
      const q = [];
      const seen = new Set();
      for (let y = 0; y < GRID; y++) {
        for (let x = 0; x < GRID; x++) {
          if (grid[y][x].type === sourceType) {
            grid[y][x][prop] = true;
            q.push([x, y]);
            seen.add(x + "," + y);
          }
        }
      }
      while (q.length) {
        const [x, y] = q.shift();
        for (const [nx, ny] of neighbors(x, y)) {
          const k = nx + "," + ny;
          if (seen.has(k)) continue;
          const t = grid[ny][nx].type;
          if (t !== "grass") {
            seen.add(k);
            grid[ny][nx][prop] = true;
            q.push([nx, ny]);
          }
        }
      }
    };
    propagate("power", "pwr");
    propagate("water", "wtr");

    for (let y = 0; y < GRID; y++) {
      for (let x = 0; x < GRID; x++) {
        const c = grid[y][x];
        if (c.type === "res" || c.type === "com" || c.type === "ind") {
          zoneCount++;
          const use = Math.max(1, c.lvl);
          if (c.pwr) { pwrUse += use; poweredZones++; }
          if (c.wtr) { wtrUse += use; wateredZones++; }
          if (c.type === "res") pop += c.lvl * 12;
        }
      }
    }

    const pRatio = zoneCount ? poweredZones / zoneCount : 1;
    const wRatio = zoneCount ? wateredZones / zoneCount : 1;
    const parkBonus = Math.min(25, parks * 4);
    const pollPenalty = Math.min(25, indCount * 2);
    const brownout = (pwrUse > pwrCap && pwrCap >= 0) ? 18 : 0;
    const drought = (wtrUse > wtrCap && wtrCap >= 0) ? 18 : 0;
    happiness = Math.max(10, Math.min(100, Math.round(45 + pRatio * 20 + wRatio * 20 + parkBonus - pollPenalty - brownout - drought)));

    updateHud();
  }

  function updateHud() {
    const mEl = document.getElementById("s-money");
    mEl.textContent = "$" + Math.floor(money).toLocaleString();
    mEl.className = "val " + (money >= 300 ? "good" : money >= 0 ? "warn" : "bad");

    document.getElementById("s-pop").textContent = pop.toLocaleString();
    const pEl = document.getElementById("s-pwr");
    pEl.textContent = `${pwrUse}/${pwrCap}`;
    pEl.className = "val " + (pwrUse <= pwrCap ? "good" : "bad");

    const wEl = document.getElementById("s-wtr");
    wEl.textContent = `${wtrUse}/${wtrCap}`;
    wEl.className = "val " + (wtrUse <= wtrCap ? "good" : "bad");

    const hEl = document.getElementById("s-hap");
    hEl.textContent = `${happiness}%`;
    hEl.className = "val " + (happiness >= 70 ? "good" : happiness >= 45 ? "warn" : "bad");

    const hh = String(Math.floor(hour) % 24).padStart(2, "0");
    const mm = String(Math.floor((hour % 1) * 60)).padStart(2, "0");
    document.getElementById("s-day").textContent = `${day} • ${hh}:${mm}`;
  }

  function placeAt(x, y) {
    const tool = TOOLS.find(t => t.id === activeTool);
    if (!tool) return;
    const cell = grid[y][x];
    if (activeTool === "bulldoze") {
      if (cell.type === "grass") return;
      if (money < tool.cost) return;
      money -= tool.cost;
      grid[y][x] = EMPTY();
      recomputeGrids();
      return;
    }
    if (cell.type === activeTool) return;
    if (cell.type !== "grass") return;
    if (money < tool.cost) { toast("Not enough funds!"); return; }
    money -= tool.cost;
    grid[y][x] = {
      type: activeTool,
      lvl: (activeTool === "res" || activeTool === "com" || activeTool === "ind") ? 1 : 0,
      pwr: false, wtr: false, growth: 0
    };
    recomputeGrids();
  }

  // Economy & growth tick
  let econAcc = 0;
  function simTick(dt) {
    if (speed === 0) return;
    const s = dt * speed;
    hour += s * 0.45;
    if (hour >= 24) { hour -= 24; day++; }

    econAcc += s;
    if (econAcc >= 2.0) {
      econAcc -= 2.0;
      let income = 0, upkeep = 0;
      for (let y = 0; y < GRID; y++) {
        for (let x = 0; x < GRID; x++) {
          const c = grid[y][x];
          if (c.type === "power") upkeep += 8;
          if (c.type === "water") upkeep += 6;
          if (c.type === "park") upkeep += 2;
          if (c.type === "road") upkeep += 0.3;

          if (c.type === "res" || c.type === "com" || c.type === "ind") {
            const supplied = c.pwr && c.wtr && pwrUse <= pwrCap && wtrUse <= wtrCap;
            const rate = c.type === "res" ? 5 : c.type === "com" ? 8 : 10;
            income += supplied ? c.lvl * rate : c.lvl * 1.5;

            if (supplied && c.lvl < 3) {
              const adjRoad = neighbors(x, y).some(([nx, ny]) => grid[ny][nx].type === "road");
              if (adjRoad && Math.random() < (happiness / 300)) {
                c.growth += 1;
                if (c.growth >= 3) { c.lvl++; c.growth = 0; }
              }
            }
          }
        }
      }
      money += Math.round(income - upkeep);
      recomputeGrids();
      spawnCars();
    }

    // Move cars
    for (let i = cars.length - 1; i >= 0; i--) {
      const car = cars[i];
      car.t += s * car.spd;
      if (car.t >= 1) {
        car.x = car.nx; car.y = car.ny; car.t = 0;
        const opts = neighbors(car.x, car.y).filter(([nx, ny]) => grid[ny][nx].type === "road");
        if (!opts.length) { cars.splice(i, 1); continue; }
        const pick = opts[Math.floor(Math.random() * opts.length)];
        car.nx = pick[0]; car.ny = pick[1];
      }
    }
    updateHud();
  }

  function spawnCars() {
    const roads = [];
    for (let y = 0; y < GRID; y++)
      for (let x = 0; x < GRID; x++)
        if (grid[y][x].type === "road") roads.push([x, y]);
    const target = Math.min(28, Math.floor(roads.length / 2.2));
    while (cars.length < target && roads.length > 1) {
      const [rx, ry] = roads[Math.floor(Math.random() * roads.length)];
      const opts = neighbors(rx, ry).filter(([nx, ny]) => grid[ny][nx].type === "road");
      if (!opts.length) break;
      const [nx, ny] = opts[Math.floor(Math.random() * opts.length)];
      const colors = ["#f8fafc", "#38bdf8", "#fbbf24", "#f87171", "#34d399"];
      cars.push({ x: rx, y: ry, nx, ny, t: Math.random(), spd: 0.7 + Math.random() * 0.6, col: colors[Math.floor(Math.random() * colors.length)] });
    }
    if (cars.length > target) cars.length = target;
  }

  // Drawing helpers
  function drawDiamond(sx, sy, w, h, fill, stroke) {
    ctx.beginPath();
    ctx.moveTo(sx, sy);
    ctx.lineTo(sx + w / 2, sy + h / 2);
    ctx.lineTo(sx, sy + h);
    ctx.lineTo(sx - w / 2, sy + h / 2);
    ctx.closePath();
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 1; ctx.stroke(); }
  }

  function drawBox(sx, sy, w, h, bh, topCol, leftCol, rightCol, windows) {
    // Top
    drawDiamond(sx, sy - bh, w, h, topCol, "rgba(0,0,0,0.18)");
    // Left face
    ctx.beginPath();
    ctx.moveTo(sx - w / 2, sy + h / 2 - bh);
    ctx.lineTo(sx, sy + h - bh);
    ctx.lineTo(sx, sy + h);
    ctx.lineTo(sx - w / 2, sy + h / 2);
    ctx.closePath();
    ctx.fillStyle = leftCol; ctx.fill();
    // Right face
    ctx.beginPath();
    ctx.moveTo(sx + w / 2, sy + h / 2 - bh);
    ctx.lineTo(sx, sy + h - bh);
    ctx.lineTo(sx, sy + h);
    ctx.lineTo(sx + w / 2, sy + h / 2);
    ctx.closePath();
    ctx.fillStyle = rightCol; ctx.fill();

    if (windows > 0 && bh > 10 * cam.zoom) {
      ctx.fillStyle = windows > 0.5 ? "rgba(254,240,138,0.92)" : "rgba(186,230,253,0.45)";
      const rows = Math.max(1, Math.floor(bh / (11 * cam.zoom)));
      for (let r = 0; r < rows; r++) {
        const wy = sy + h - bh + (r + 0.55) * (bh / rows) - 2 * cam.zoom;
        ctx.fillRect(sx - w * 0.28, wy - 5 * cam.zoom, 3.2 * cam.zoom, 4 * cam.zoom);
        ctx.fillRect(sx + w * 0.16, wy - 5 * cam.zoom, 3.2 * cam.zoom, 4 * cam.zoom);
      }
    }
  }

  function getNightAmount() {
    if (nightMode === "day") return 0;
    if (nightMode === "night") return 0.92;
    const h = hour % 24;
    if (h >= 7 && h <= 17) return 0;
    if (h >= 20 || h <= 5) return 0.88;
    if (h > 17 && h < 20) return ((h - 17) / 3) * 0.88;
    return ((7 - h) / 2) * 0.88;
  }

  function render() {
    const night = getNightAmount();
    const grad = ctx.createLinearGradient(0, 0, 0, innerHeight);
    if (night > 0.4) {
      grad.addColorStop(0, "#050a14");
      grad.addColorStop(1, "#0f172a");
    } else {
      grad.addColorStop(0, "#1e3a5f");
      grad.addColorStop(1, "#0b192c");
    }
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, innerWidth, innerHeight);

    const w = TILE_W * cam.zoom;
    const h = TILE_H * cam.zoom;

    for (let y = 0; y < GRID; y++) {
      for (let x = 0; x < GRID; x++) {
        const [sx, sy] = isoToScreen(x, y);
        const c = grid[y][x];
        const grass = ((x + y) % 2 === 0) ? "#1f5a3f" : "#1b5138";
        drawDiamond(sx, sy, w, h, c.type === "road" ? "#334155" : grass, "rgba(255,255,255,0.06)");

        if (c.type === "road") {
          ctx.fillStyle = "rgba(250,204,21,0.55)";
          ctx.beginPath(); ctx.arc(sx, sy + h / 2, 1.8 * cam.zoom, 0, Math.PI * 2); ctx.fill();
        } else if (c.type === "park") {
          drawDiamond(sx, sy + 2 * cam.zoom, w * 0.78, h * 0.78, "#16a34a");
          ctx.fillStyle = "#14532d";
          ctx.beginPath(); ctx.arc(sx, sy + h * 0.25, 7 * cam.zoom, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = "#22c55e";
          ctx.beginPath(); ctx.arc(sx - 2 * cam.zoom, sy + h * 0.16, 6 * cam.zoom, 0, Math.PI * 2); ctx.fill();
        } else if (c.type === "res") {
          const bh = (12 + c.lvl * 14) * cam.zoom;
          drawBox(sx, sy, w * 0.68, h * 0.68, bh, "#4ade80", "#16a34a", "#15803d", night > 0.25 ? 1 : 0.25);
        } else if (c.type === "com") {
          const bh = (16 + c.lvl * 18) * cam.zoom;
          drawBox(sx, sy, w * 0.72, h * 0.72, bh, "#38bdf8", "#0284c7", "#0369a1", night > 0.25 ? 1 : 0.35);
        } else if (c.type === "ind") {
          const bh = (14 + c.lvl * 10) * cam.zoom;
          drawBox(sx, sy, w * 0.76, h * 0.76, bh, "#fbbf24", "#d97706", "#b45309", night > 0.25 ? 0.8 : 0.2);
        } else if (c.type === "power") {
          drawBox(sx, sy, w * 0.76, h * 0.76, 22 * cam.zoom, "#fef08a", "#eab308", "#a16207", 0.9);
          ctx.font = `${Math.max(10, Math.round(13 * cam.zoom))}px sans-serif`;
          ctx.textAlign = "center"; ctx.fillText("⚡", sx, sy - 20 * cam.zoom);
        } else if (c.type === "water") {
          drawBox(sx, sy, w * 0.7, h * 0.7, 24 * cam.zoom, "#bae6fd", "#0ea5e9", "#0369a1", 0.6);
          ctx.font = `${Math.max(10, Math.round(13 * cam.zoom))}px sans-serif`;
          ctx.textAlign = "center"; ctx.fillText("💧", sx, sy - 22 * cam.zoom);
        }

        // Utility warning badges
        if ((c.type === "res" || c.type === "com" || c.type === "ind") && (!c.pwr || !c.wtr)) {
          ctx.font = `${Math.max(9, Math.round(11 * cam.zoom))}px sans-serif`;
          ctx.textAlign = "center";
          ctx.fillText(!c.pwr ? "⚡" : "💧", sx, sy - (16 + c.lvl * 14) * cam.zoom);
        }

        if (hover && hover.x === x && hover.y === y) {
          drawDiamond(sx, sy, w, h, "rgba(56,189,248,0.22)", "#38bdf8");
        }
      }
    }

    // Draw cars
    cars.forEach(car => {
      const gx = car.x + (car.nx - car.x) * car.t;
      const gy = car.y + (car.ny - car.y) * car.t;
      const [sx, sy] = isoToScreen(gx, gy);
      ctx.fillStyle = car.col;
      ctx.beginPath();
      ctx.arc(sx, sy + h / 2, Math.max(2, 3.2 * cam.zoom), 0, Math.PI * 2);
      ctx.fill();
    });

    if (night > 0.02) {
      ctx.fillStyle = `rgba(2, 6, 23, ${night * 0.42})`;
      ctx.fillRect(0, 0, innerWidth, innerHeight);
    }
  }

  // Input
  let dragging = false, panning = false, lastX = 0, lastY = 0;
  const keys = new Set();
  canvas.addEventListener("contextmenu", e => e.preventDefault());
  canvas.addEventListener("mousedown", e => {
    lastX = e.clientX; lastY = e.clientY;
    if (e.button === 2 || e.button === 1 || e.shiftKey) { panning = true; return; }
    dragging = true;
    const t = screenToIso(e.clientX, e.clientY);
    if (t) placeAt(t.x, t.y);
  });
  addEventListener("mouseup", () => { dragging = false; panning = false; });
  addEventListener("mousemove", e => {
    if (panning) {
      cam.x += e.clientX - lastX; cam.y += e.clientY - lastY;
      lastX = e.clientX; lastY = e.clientY;
      return;
    }
    hover = screenToIso(e.clientX, e.clientY);
    if (dragging && hover) placeAt(hover.x, hover.y);
  });
  canvas.addEventListener("wheel", e => {
    e.preventDefault();
    cam.zoom = Math.max(0.55, Math.min(2.0, cam.zoom * (e.deltaY < 0 ? 1.08 : 0.92)));
  }, { passive: false });
  addEventListener("keydown", e => keys.add(e.key.toLowerCase()));
  addEventListener("keyup", e => keys.delete(e.key.toLowerCase()));

  // Controls
  window.setSpeed = s => {
    speed = s;
    [0, 1, 2].forEach(i => document.getElementById("spd-" + i).classList.toggle("active", i === s));
  };
  window.toggleNightMode = () => {
    nightMode = nightMode === "auto" ? "day" : nightMode === "day" ? "night" : "auto";
    document.getElementById("btn-cycle").textContent = "Cycle: " + nightMode[0].toUpperCase() + nightMode.slice(1);
  };
  window.saveCity = async () => {
    const state = { grid, money, day, hour };
    localStorage.setItem("jarvis_minicity_save", JSON.stringify(state));
    try {
      await fetch("/api/city/saves", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ slot: "default", name: "My City", state })
      });
    } catch (e) {}
    toast("City saved!");
  };
  window.loadCity = async () => {
    let state = null;
    try {
      const r = await fetch("/api/city/saves/default");
      if (r.ok) { const d = await r.json(); state = d.state; }
    } catch (e) {}
    if (!state) {
      const raw = localStorage.getItem("jarvis_minicity_save");
      if (raw) state = JSON.parse(raw);
    }
    if (!state) { toast("No saved city yet."); return; }
    grid = state.grid; money = state.money; day = state.day; hour = state.hour;
    recomputeGrids(); spawnCars(); toast("City loaded!");
  };
  window.resetCity = () => {
    grid = Array.from({ length: GRID }, () => Array.from({ length: GRID }, EMPTY));
    money = 2500; day = 1; hour = 10.5; cars = [];
    recomputeGrids(); toast("Cleared map.");
  };
  window.loadStarter = () => {
    grid = Array.from({ length: GRID }, () => Array.from({ length: GRID }, EMPTY));
    for (let i = 6; i <= 17; i++) { grid[11][i].type = "road"; grid[i][11].type = "road"; }
    const set = (x, y, t, l = 1) => { grid[y][x] = { type: t, lvl: l, pwr: false, wtr: false, growth: 0 }; };
    set(10, 10, "res", 2); set(9, 10, "res", 1); set(8, 10, "res", 1);
    set(10, 12, "res", 2); set(9, 12, "res", 1);
    set(12, 10, "com", 2); set(13, 10, "com", 1); set(12, 12, "com", 1);
    set(15, 10, "ind", 1); set(16, 10, "ind", 1);
    set(15, 12, "power", 0); set(14, 12, "water", 0);
    set(10, 9, "park", 0); set(12, 9, "park", 0);
    money = 2500; day = 1; hour = 10.5;
    recomputeGrids(); spawnCars(); toast("Starter town loaded!");
  };

  loadStarter();
  let last = performance.now();
  function loop(now) {
    const dt = Math.min(0.1, (now - last) / 1000);
    last = now;
    const pSpd = 380 * dt;
    if (keys.has("w") || keys.has("arrowup")) cam.y += pSpd;
    if (keys.has("s") || keys.has("arrowdown")) cam.y -= pSpd;
    if (keys.has("a") || keys.has("arrowleft")) cam.x += pSpd;
    if (keys.has("d") || keys.has("arrowright")) cam.x -= pSpd;
    simTick(dt);
    render();
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
})();
</script>
</body>
</html>
"""


@router.get("/city", response_class=HTMLResponse)
async def city_home():
    return HTMLResponse(CITY_HTML)
