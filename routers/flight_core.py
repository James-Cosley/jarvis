from __future__ import annotations

from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

FLIGHT_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Flight Deck // Landing Trainer</title>
<style>
  :root {
    --panel: rgba(10, 15, 28, 0.82);
    --border: rgba(56, 189, 248, 0.28);
    --accent: #38bdf8;
    --green: #34d399;
    --amber: #fbbf24;
    --red: #f87171;
    --text: #e2e8f0;
    --muted: #94a3b8;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0; width: 100%; height: 100%;
    overflow: hidden; background: #050a14; color: var(--text);
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    user-select: none;
  }
  canvas { display: block; width: 100%; height: 100%; }

  .topbar {
    position: fixed; top: 10px; left: 10px; right: 10px;
    display: flex; align-items: center; justify-content: space-between;
    gap: 8px; z-index: 10; pointer-events: none; flex-wrap: wrap;
  }
  .pill {
    pointer-events: auto;
    background: var(--panel); border: 1px solid var(--border);
    backdrop-filter: blur(10px); border-radius: 12px;
    padding: 6px 12px; display: flex; align-items: center; gap: 10px;
    font-size: 12px;
  }
  .pill a {
    color: var(--muted); text-decoration: none;
    border: 1px solid var(--border); border-radius: 7px; padding: 2px 7px;
  }
  .pill a:hover { color: #fff; border-color: var(--accent); }
  .btn {
    background: rgba(255,255,255,0.06); color: var(--text);
    border: 1px solid var(--border); border-radius: 8px;
    padding: 4px 9px; font-size: 11px; font-weight: 700; cursor: pointer;
    font-family: inherit;
  }
  .btn:hover { background: rgba(56,189,248,0.18); border-color: var(--accent); }
  .btn.active { background: var(--accent); color: #050a14; border-color: var(--accent); }

  .bottom-hud {
    position: fixed; bottom: 10px; left: 10px; right: 10px;
    display: flex; align-items: flex-end; justify-content: space-between;
    gap: 10px; pointer-events: none; z-index: 10;
  }
  .panel {
    background: var(--panel); border: 1px solid var(--border);
    backdrop-filter: blur(10px); border-radius: 12px; padding: 10px 12px;
    font-size: 11px; pointer-events: auto;
  }
  .grid-stats { display: grid; grid-template-columns: repeat(3, auto); gap: 6px 14px; }
  .lbl { color: var(--muted); font-size: 9px; text-transform: uppercase; letter-spacing: 0.08em; }
  .val { font-size: 14px; font-weight: 700; color: var(--green); }
  .val.warn { color: var(--amber); }
  .val.bad { color: var(--red); }

  .modal {
    position: fixed; inset: 0; background: rgba(2, 6, 23, 0.72);
    backdrop-filter: blur(6px); display: none; align-items: center; justify-content: center;
    z-index: 30;
  }
  .modal.show { display: flex; }
  .card {
    background: #0f172a; border: 1px solid var(--border); border-radius: 18px;
    padding: 22px 26px; width: min(400px, 92vw); text-align: center;
    box-shadow: 0 20px 60px rgba(0,0,0,0.6);
  }
  .grade { font-size: 56px; font-weight: 900; margin: 6px 0; color: var(--green); }
  .card p { color: var(--muted); font-size: 13px; margin: 6px 0; }
  .card .metrics {
    display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 14px 0;
    text-align: left; background: rgba(255,255,255,0.04); padding: 10px; border-radius: 10px;
    font-size: 12px;
  }
  .hint { color: var(--muted); font-size: 10px; margin-top: 6px; }
</style>
</head>
<body>
<canvas id="c"></canvas>

<div class="topbar">
  <div class="pill">
    <a href="/launcher">← Apps</a>
    <strong>✈️ FLIGHT DECK</strong>
    <span id="status-txt" style="color:var(--green)">ON APPROACH</span>
  </div>
  <div class="pill">
    <button class="btn active" id="wx-clear" onclick="setWeather('clear')">Clear</button>
    <button class="btn" id="wx-wind" onclick="setWeather('wind')">Crosswind</button>
    <button class="btn" id="wx-night" onclick="setWeather('night')">Night IFR</button>
    <button class="btn" id="wx-storm" onclick="setWeather('storm')">Storm</button>
    <button class="btn" onclick="resetFlight()">↻ Reset</button>
  </div>
</div>

<div class="bottom-hud">
  <div class="panel">
    <div class="grid-stats">
      <div><div class="lbl">IAS (KTS)</div><div class="val" id="v-spd">140</div></div>
      <div><div class="lbl">ALT (FT)</div><div class="val" id="v-alt">850</div></div>
      <div><div class="lbl">VSI (FPM)</div><div class="val" id="v-vsi">-420</div></div>
      <div><div class="lbl">HDG (°)</div><div class="val" id="v-hdg">360</div></div>
      <div><div class="lbl">THR (%)</div><div class="val" id="v-thr">55</div></div>
      <div><div class="lbl">DIST (NM)</div><div class="val" id="v-dst">2.4</div></div>
    </div>
    <div class="hint">W/S Pitch • A/D Roll • +/- Throttle • G Gear • F Flaps • B Brakes • R Reset</div>
  </div>
  <div class="panel" style="display:flex;align-items:center;gap:12px;">
    <div>
      <div class="lbl">Systems</div>
      <div style="margin-top:4px;display:flex;gap:6px;">
        <button class="btn active" id="btn-gear" onclick="toggleGear()">GEAR: DN</button>
        <button class="btn" id="btn-flaps" onclick="toggleFlaps()">FLAPS: 1</button>
        <button class="btn" id="btn-brake" onclick="toggleBrakes()">BRK: OFF</button>
      </div>
    </div>
    <canvas id="radar" width="96" height="96" style="width:96px;height:96px;border-radius:50%;border:1px solid var(--border);background:#020617;"></canvas>
  </div>
</div>

<div class="modal" id="modal">
  <div class="card">
    <div class="lbl" id="m-title">TOUCHDOWN REPORT</div>
    <div class="grade" id="m-grade">A</div>
    <p id="m-msg">Smooth landing on the centerline.</p>
    <div class="metrics" id="m-metrics"></div>
    <button class="btn active" style="padding:8px 18px;font-size:13px;" onclick="resetFlight()">Fly Again</button>
  </div>
</div>

<script>
(() => {
  const canvas = document.getElementById("c");
  const ctx = canvas.getContext("2d");
  const radar = document.getElementById("radar").getContext("2d");

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = innerWidth * dpr;
    canvas.height = innerHeight * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  addEventListener("resize", resize);
  resize();

  const WX = {
    clear: { skyTop: "#0b3b75", skyBot: "#6cb8ff", gnd: "#1e4620", windX: 0, fog: 0.0, rain: false, night: false },
    wind:  { skyTop: "#1e3a5f", skyBot: "#94a3b8", gnd: "#2a4728", windX: 16, fog: 0.12, rain: false, night: false },
    night: { skyTop: "#020617", skyBot: "#0f172a", gnd: "#090f18", windX: 4, fog: 0.25, rain: false, night: true },
    storm: { skyTop: "#090d16", skyBot: "#334155", gnd: "#14261c", windX: 24, fog: 0.42, rain: true, night: true },
  };
  let wxKey = "clear";
  let state;
  const keys = new Set();
  const rainDrops = Array.from({ length: 110 }, () => ({ x: Math.random(), y: Math.random(), l: 0.02 + Math.random() * 0.03 }));

  function resetFlight() {
    state = {
      x: (Math.random() - 0.5) * 180,  // lateral ft from centerline
      y: 780,                           // altitude ft
      z: -11500,                        // ft south of runway threshold (0 = threshold, +3500 = runway end)
      vx: 0, vy: -7, vz: 225,           // ft/s
      pitch: -2.0,                      // deg
      roll: 0,                          // deg
      hdg: 0,                           // deg (0 = north / runway heading)
      throttle: 0.52,
      gearDown: true,
      flaps: 1,                         // 0, 1, 2
      brakes: false,
      onGround: false,
      done: false,
      t: 0,
    };
    document.getElementById("modal").classList.remove("show");
    document.getElementById("status-txt").textContent = "ON APPROACH";
    document.getElementById("status-txt").style.color = "var(--green)";
    syncButtons();
  }
  window.resetFlight = resetFlight;

  window.setWeather = (k) => {
    wxKey = k;
    ["clear", "wind", "night", "storm"].forEach(id => {
      document.getElementById("wx-" + id).classList.toggle("active", id === k);
    });
  };
  window.toggleGear = () => {
    if (state.onGround) return;
    state.gearDown = !state.gearDown;
    syncButtons();
  };
  window.toggleFlaps = () => {
    state.flaps = (state.flaps + 1) % 3;
    syncButtons();
  };
  window.toggleBrakes = () => {
    state.brakes = !state.brakes;
    syncButtons();
  };

  function syncButtons() {
    const g = document.getElementById("btn-gear");
    g.textContent = "GEAR: " + (state.gearDown ? "DN" : "UP");
    g.classList.toggle("active", state.gearDown);
    const f = document.getElementById("btn-flaps");
    f.textContent = "FLAPS: " + state.flaps;
    f.classList.toggle("active", state.flaps > 0);
    const b = document.getElementById("btn-brake");
    b.textContent = "BRK: " + (state.brakes ? "ON" : "OFF");
    b.classList.toggle("active", state.brakes);
  }

  addEventListener("keydown", e => {
    const k = e.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", " "].includes(k)) e.preventDefault();
    keys.add(k);
    if (k === "g") toggleGear();
    if (k === "f") toggleFlaps();
    if (k === "b") toggleBrakes();
    if (k === "r") resetFlight();
  });
  addEventListener("keyup", e => keys.delete(e.key.toLowerCase()));

  function finish(grade, title, msg, color) {
    state.done = true;
    document.getElementById("status-txt").textContent = title;
    document.getElementById("status-txt").style.color = color;
    const modal = document.getElementById("modal");
    document.getElementById("m-title").textContent = title;
    const gEl = document.getElementById("m-grade");
    gEl.textContent = grade;
    gEl.style.color = color;
    document.getElementById("m-msg").textContent = msg;
    const vsi = Math.round(state.vy * 60);
    const speedKts = Math.round(Math.hypot(state.vx, state.vz) * 0.5925);
    document.getElementById("m-metrics").innerHTML = `
      <div>Vertical Speed: <b>${vsi} fpm</b></div>
      <div>Centerline Off: <b>${Math.round(Math.abs(state.x))} ft</b></div>
      <div>Touchdown Spd: <b>${speedKts} kts</b></div>
      <div>Gear: <b>${state.gearDown ? "DOWN" : "UP"}</b></div>
    `;
    modal.classList.add("show");
  }

  function step(dt) {
    if (state.done) return;
    state.t += dt;
    const wx = WX[wxKey];

    // Controls
    if (keys.has("w") || keys.has("arrowup")) state.pitch -= 24 * dt;
    if (keys.has("s") || keys.has("arrowdown")) state.pitch += 24 * dt;
    if (keys.has("a") || keys.has("arrowleft")) state.roll -= 52 * dt;
    if (keys.has("d") || keys.has("arrowright")) state.roll += 52 * dt;
    if (keys.has("=") || keys.has("+") || keys.has("e")) state.throttle = Math.min(1, state.throttle + 0.55 * dt);
    if (keys.has("-") || keys.has("q")) state.throttle = Math.max(0, state.throttle - 0.55 * dt);

    state.pitch = Math.max(-18, Math.min(20, state.pitch));
    state.roll = Math.max(-42, Math.min(42, state.roll));
    if (!keys.has("a") && !keys.has("d") && !keys.has("arrowleft") && !keys.has("arrowright")) {
      state.roll *= Math.pow(0.45, dt);
    }

    // Heading changes from bank
    state.hdg = (state.hdg + state.roll * 0.55 * dt + 360) % 360;
    const hdgRad = (state.hdg > 180 ? state.hdg - 360 : state.hdg) * Math.PI / 180;

    // Airspeed model (ft/s)
    const speed = Math.hypot(state.vx, state.vz);
    const drag = 0.045 + state.flaps * 0.022 + (state.gearDown ? 0.02 : 0) + (state.onGround && state.brakes ? 0.25 : 0);
    const thrust = state.throttle * 28;
    const gravityAlong = -Math.sin(state.pitch * Math.PI / 180) * 14;
    const newSpeed = Math.max(0, Math.min(340, speed + (thrust + gravityAlong - speed * drag) * dt));

    if (!state.onGround) {
      const liftFactor = (newSpeed / 195) * (1 + state.flaps * 0.16);
      const targetVy = (Math.sin(state.pitch * Math.PI / 180) * newSpeed * 0.85) + (liftFactor - 1.0) * 18 - (wx.rain ? 2.5 : 0);
      state.vy += (targetVy - state.vy) * Math.min(1, dt * 3.5);
      state.vx = Math.sin(hdgRad) * newSpeed + wx.windX;
      state.vz = Math.cos(hdgRad) * newSpeed;
    } else {
      state.vy = 0;
      state.pitch *= Math.pow(0.1, dt);
      state.roll *= Math.pow(0.05, dt);
      state.vx = Math.sin(hdgRad) * newSpeed;
      state.vz = Math.cos(hdgRad) * newSpeed;
      if (newSpeed < 22) {
        finish("A", "STOPPED SAFELY", "Full stop on the runway. Nice rollout!", "var(--green)");
        return;
      }
      if (state.z > 3800) {
        finish("C", "RUNWAY OVERRUN", "You rolled past the end of the runway — brake earlier next time!", "var(--amber)");
        return;
      }
    }

    state.x += state.vx * dt;
    state.y += state.vy * dt;
    state.z += state.vz * dt;

    // Ground / Runway contact
    if (state.y <= 0 && !state.onGround) {
      state.y = 0;
      const onRunway = state.z >= -100 && state.z <= 3600 && Math.abs(state.x) <= 135;
      const vsi = Math.abs(state.vy * 60);
      if (!state.gearDown) {
        finish("F", "GEAR-UP LANDING", "Oops — landing gear was retracted! Press G next time.", "var(--red)");
      } else if (!onRunway) {
        finish("D", "OFF-RUNWAY TOUCHDOWN", "You missed the paved runway. Watch the centerline radar!", "var(--red)");
      } else if (vsi > 950) {
        finish("F", "HARD CRASH", "Touchdown was way too hard. Flare gently with S / ↓.", "var(--red)");
      } else {
        state.onGround = true;
        state.throttle = 0;
        const off = Math.abs(state.x);
        let grade = "A", msg = "Smooth touchdown right on the numbers!";
        let col = "var(--green)";
        if (vsi <= 220 && off < 28) { grade = "S"; msg = "Butter! Airline-captain level landing."; }
        else if (vsi <= 450 && off < 65) { grade = "A"; msg = "Very smooth landing on the centerline."; }
        else if (vsi <= 700) { grade = "B"; msg = "Safe landing — a bit firm on touchdown."; col = "var(--amber)"; }
        else { grade = "C"; msg = "Rough bounce, but you made it down in one piece."; col = "var(--amber)"; }
        finish(grade, "TOUCHDOWN!", msg, col);
      }
    }

    // HUD text
    const kts = Math.round(newSpeed * 0.5925);
    const vsi = Math.round(state.vy * 60);
    const dst = Math.max(0, -state.z / 6076).toFixed(1);
    document.getElementById("v-spd").textContent = kts;
    document.getElementById("v-alt").textContent = Math.max(0, Math.round(state.y));
    const vEl = document.getElementById("v-vsi");
    vEl.textContent = vsi;
    vEl.className = "val " + (Math.abs(vsi) < 550 ? "" : Math.abs(vsi) < 850 ? "warn" : "bad");
    document.getElementById("v-hdg").textContent = String(Math.round(state.hdg)).padStart(3, "0");
    document.getElementById("v-thr").textContent = Math.round(state.throttle * 100);
    document.getElementById("v-dst").textContent = dst;
  }

  function project(wx, wy, wz) {
    const dx = wx - state.x;
    const dy = wy - state.y;
    const dz = wz - state.z;
    if (dz <= 25) return null;
    const hdgRad = -(state.hdg > 180 ? state.hdg - 360 : state.hdg) * Math.PI / 180;
    const rx = dx * Math.cos(hdgRad) - dz * Math.sin(hdgRad);
    const rz = dx * Math.sin(hdgRad) + dz * Math.cos(hdgRad);
    if (rz <= 25) return null;

    const fov = Math.min(innerWidth, innerHeight) * 0.95;
    let px = (rx / rz) * fov;
    let py = (-dy / rz) * fov + (state.pitch * 11);

    const rr = -state.roll * Math.PI / 180;
    const sx = px * Math.cos(rr) - py * Math.sin(rr) + innerWidth / 2;
    const sy = px * Math.sin(rr) + py * Math.cos(rr) + innerHeight / 2;
    return [sx, sy, rz];
  }

  function render() {
    const wx = WX[wxKey];
    const w = innerWidth, h = innerHeight;

    // Rotating sky/ground horizon
    ctx.save();
    ctx.translate(w / 2, h / 2);
    ctx.rotate(-state.roll * Math.PI / 180);
    const pitchPx = state.pitch * 11;

    const sg = ctx.createLinearGradient(0, -h, 0, pitchPx);
    sg.addColorStop(0, wx.skyTop);
    sg.addColorStop(1, wx.skyBot);
    ctx.fillStyle = sg;
    ctx.fillRect(-w * 1.5, -h * 1.5, w * 3, h * 1.5 + pitchPx);

    ctx.fillStyle = wx.gnd;
    ctx.fillRect(-w * 1.5, pitchPx, w * 3, h * 1.5);
    ctx.strokeStyle = "rgba(255,255,255,0.28)";
    ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(-w * 1.5, pitchPx); ctx.lineTo(w * 1.5, pitchPx); ctx.stroke();
    ctx.restore();

    // Ground grid lines
    ctx.strokeStyle = wx.night ? "rgba(56,189,248,0.09)" : "rgba(255,255,255,0.08)";
    ctx.lineWidth = 1;
    const zStart = Math.floor(state.z / 800) * 800;
    for (let z = zStart + 400; z < zStart + 16000; z += 800) {
      const a = project(-6000, 0, z), b = project(6000, 0, z);
      if (a && b) { ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
    }

    // Runway polygon
    const rw = 120;
    const p1 = project(-rw, 0, 0), p2 = project(rw, 0, 0), p3 = project(rw, 0, 3600), p4 = project(-rw, 0, 3600);
    if (p1 && p2 && p3 && p4) {
      ctx.fillStyle = "#1e293b";
      ctx.beginPath();
      ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]);
      ctx.lineTo(p3[0], p3[1]); ctx.lineTo(p4[0], p4[1]);
      ctx.closePath(); ctx.fill();
    }

    // Centerline stripes
    ctx.strokeStyle = "#f8fafc";
    ctx.lineWidth = 2;
    for (let z = 120; z < 3500; z += 320) {
      const a = project(0, 0, z), b = project(0, 0, z + 150);
      if (a && b) { ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
    }

    // Edge & approach lights
    for (let z = -1200; z <= 3600; z += 300) {
      if (z < 0) {
        const l = project(0, 0, z);
        if (l) {
          ctx.fillStyle = "#fbbf24";
          ctx.beginPath(); ctx.arc(l[0], l[1], Math.max(2, 1600 / l[2]), 0, Math.PI * 2); ctx.fill();
        }
      } else {
        const ll = project(-rw, 0, z), lr = project(rw, 0, z);
        const col = z === 0 ? "#34d399" : z >= 3300 ? "#f87171" : "#fef08a";
        [ll, lr].forEach(pt => {
          if (pt) {
            ctx.fillStyle = col;
            ctx.beginPath(); ctx.arc(pt[0], pt[1], Math.max(1.8, 1300 / pt[2]), 0, Math.PI * 2); ctx.fill();
          }
        });
      }
    }

    // Fog overlay
    if (wx.fog > 0) {
      ctx.fillStyle = `rgba(148,163,184,${wx.fog * 0.35})`;
      ctx.fillRect(0, 0, w, h);
    }

    // Rain
    if (wx.rain) {
      ctx.strokeStyle = "rgba(186,230,253,0.45)";
      ctx.lineWidth = 1;
      rainDrops.forEach(d => {
        d.y = (d.y + 0.035) % 1;
        d.x = (d.x - 0.008 + 1) % 1;
        const x = d.x * w, y = d.y * h;
        ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 10, y + d.l * h); ctx.stroke();
      });
    }

    // Center HUD reticle & pitch ladder
    ctx.strokeStyle = "rgba(52, 211, 153, 0.85)";
    ctx.lineWidth = 1.8;
    const cx = w / 2, cy = h / 2;
    ctx.beginPath();
    ctx.moveTo(cx - 28, cy); ctx.lineTo(cx - 10, cy);
    ctx.moveTo(cx + 10, cy); ctx.lineTo(cx + 28, cy);
    ctx.moveTo(cx, cy - 10); ctx.lineTo(cx, cy - 3);
    ctx.stroke();

    // Mini Radar
    radar.clearRect(0, 0, 96, 96);
    radar.strokeStyle = "rgba(56,189,248,0.22)";
    radar.beginPath(); radar.arc(48, 48, 34, 0, Math.PI * 2); radar.stroke();
    radar.beginPath(); radar.moveTo(48, 4); radar.lineTo(48, 92); radar.moveTo(4, 48); radar.lineTo(92, 48); radar.stroke();
    // Runway line on radar
    radar.strokeStyle = "#f8fafc"; radar.lineWidth = 2.5;
    radar.beginPath(); radar.moveTo(48, 22); radar.lineTo(48, 36); radar.stroke();
    // Plane blip
    const px = 48 + Math.max(-38, Math.min(38, state.x / 40));
    const py = 36 + Math.max(-24, Math.min(52, -state.z / 260));
    radar.fillStyle = "#34d399";
    radar.beginPath(); radar.arc(px, py, 3.5, 0, Math.PI * 2); radar.fill();
  }

  resetFlight();
  let last = performance.now();
  function loop(now) {
    const dt = Math.min(0.05, (now - last) / 1000);
    last = now;
    step(dt);
    render();
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
})();
</script>
</body>
</html>
"""


@router.get("/flight", response_class=HTMLResponse)
async def flight_home():
    return HTMLResponse(FLIGHT_HTML)
