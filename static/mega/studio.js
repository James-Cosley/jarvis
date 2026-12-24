/* JARVIS Mega OS — Part 5/5: DAW & Pixel Art Studio */
(function () {
  if (!window.MegaWM) return;

  if (!document.getElementById("mega-studio-style")) {
    const st = document.createElement("style");
    st.id = "mega-studio-style";
    st.textContent = `
      .st-root{display:flex;flex-direction:column;height:100%;background:#111318;color:#e8eaed;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display",sans-serif;overflow:hidden}
      .st-bar{display:flex;align-items:center;gap:6px;padding:7px 10px;background:#1b1e26;border-bottom:1px solid rgba(255,255,255,.08);overflow-x:auto;flex-shrink:0}
      .st-tab{border:none;border-radius:8px;padding:5px 12px;background:rgba(255,255,255,.08);color:#9aa0a6;font-size:12px;font-weight:700;cursor:pointer;white-space:nowrap}
      .st-tab.act{background:#0a84ff;color:#fff}
      .st-btn{border:none;border-radius:8px;padding:5px 10px;background:rgba(255,255,255,.09);color:#e8eaed;font-size:11.5px;font-weight:700;cursor:pointer;white-space:nowrap;flex-shrink:0}
      .st-btn:hover{background:rgba(255,255,255,.17)}
      .st-btn.play{background:#30d158;color:#061a0c}
      .st-btn.stop{background:#ff453a;color:#fff}
      .st-btn.pri{background:#0a84ff;color:#fff}
      .st-sel,.st-inp{background:#111318;border:1px solid rgba(255,255,255,.15);color:#fff;border-radius:8px;padding:4px 8px;font-size:11.5px;outline:none}
      .st-pane{flex:1;display:none;flex-direction:column;min-height:0;overflow:auto;padding:12px;gap:12px}
      .st-pane.act{display:flex}
      .st-grid-wrap{overflow-x:auto;background:#161920;border:1px solid rgba(255,255,255,.08);border-radius:12px;padding:10px}
      .st-row{display:flex;align-items:center;gap:4px;margin-bottom:5px}
      .st-row:last-child{margin-bottom:0}
      .st-lbl{width:54px;font-size:11px;font-weight:700;color:#c9d1d9;flex-shrink:0}
      .st-step{width:28px;height:28px;border-radius:6px;border:1px solid rgba(255,255,255,.08);background:#222630;cursor:pointer;flex-shrink:0;transition:transform .08s,background .08s}
      .st-step.beat{border-color:rgba(255,255,255,.22)}
      .st-step.on{background:#0a84ff;box-shadow:0 0 8px rgba(10,132,255,.45)}
      .st-step.cur{outline:2px solid #ffd60a;outline-offset:1px;transform:scale(1.06)}
      .st-keys{display:flex;gap:3px;overflow-x:auto;padding-bottom:4px}
      .st-key{flex:1;min-width:34px;height:78px;border-radius:0 0 8px 8px;border:1px solid rgba(255,255,255,.16);background:#f5f5f7;color:#111;font-size:10px;font-weight:800;display:flex;align-items:flex-end;justify-content:center;padding-bottom:6px;cursor:pointer;user-select:none}
      .st-key.sharp{background:#1e222b;color:#e8eaed;height:54px;min-width:26px}
      .st-key:active,.st-key.down{background:#0a84ff;color:#fff}
      .px-wrap{display:flex;gap:14px;flex:1;min-height:0;align-items:flex-start;justify-content:center;flex-wrap:wrap}
      .px-canvas-box{background:#1a1d24;border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:10px;display:flex;align-items:center;justify-content:center}
      .px-canvas{image-rendering:pixelated;cursor:crosshair;touch-action:none;background:#111}
      .px-side{display:flex;flex-direction:column;gap:10px;min-width:190px;background:#161920;border:1px solid rgba(255,255,255,.08);border-radius:12px;padding:12px}
      .px-pal{display:grid;grid-template-columns:repeat(6,1fr);gap:5px}
      .px-sw{width:24px;height:24px;border-radius:6px;border:2px solid transparent;cursor:pointer}
      .px-sw.act{border-color:#fff;transform:scale(1.1)}
    `;
    document.head.appendChild(st);
  }

  const TRACKS = ["Kick", "Snare", "HiHat", "Clap", "Bass", "Synth"];
  const PRESETS = {
    house: [
      [1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0],
      [0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0],
      [0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0],
      [0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0],
      [1,0,0,1,0,0,1,0,0,1,0,0,1,0,0,0],
      [0,0,1,0,0,0,0,1,0,0,1,0,0,0,0,1],
    ],
    hiphop: [
      [1,0,0,0,0,0,0,1,1,0,1,0,0,0,0,0],
      [0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0],
      [1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,1],
      [0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0],
      [1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0],
      [0,0,0,1,0,0,0,0,0,0,0,1,0,0,1,0],
    ],
    trap: [
      [1,0,0,1,0,0,1,0,0,0,1,0,0,0,0,0],
      [0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0],
      [1,1,1,1,1,1,0,1,1,1,1,1,1,0,1,1],
      [0,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0],
      [1,0,0,0,0,0,0,0,1,0,0,1,0,0,0,0],
      [0,0,1,0,0,1,0,0,0,0,1,0,0,1,0,0],
    ],
  };
  const NOTES = [
    ["C4",261.63,0],["C#",277.18,1],["D4",293.66,0],["D#",311.13,1],["E4",329.63,0],
    ["F4",349.23,0],["F#",369.99,1],["G4",392.00,0],["G#",415.30,1],["A4",440.00,0],
    ["A#",466.16,1],["B4",493.88,0],["C5",523.25,0],
  ];
  const PALETTE = [
    "#000000","#ffffff","#ff453a","#ff9f0a","#ffd60a","#30d158",
    "#64d2ff","#0a84ff","#5e5ce6","#bf5af2","#ff375f","#8e8e93",
  ];

  window.MegaWM.register("studio", {
    title: "DAW & Pixel Studio",
    icon: "🎹",
    width: 900,
    height: 560,
    render(body) {
      body.style.padding = "0";
      body.innerHTML = `
        <div class="st-root">
          <div class="st-bar">
            <button class="st-tab act" data-tab="daw">Beat Sequencer</button>
            <button class="st-tab" data-tab="pixel">Pixel Art Studio</button>
          </div>

          <div class="st-pane act" data-pane="daw">
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
              <button class="st-btn play" id="daw-play">▶ Play</button>
              <label style="font-size:11.5px;display:flex;align-items:center;gap:5px;">
                BPM <input class="st-inp" id="daw-bpm" type="number" min="60" max="200" value="120" style="width:62px">
              </label>
              <select class="st-sel" id="daw-preset">
                <option value="house">Preset: House</option>
                <option value="hiphop">Preset: Hip-Hop</option>
                <option value="trap">Preset: Trap</option>
                <option value="clear">Clear Pattern</option>
              </select>
              <select class="st-sel" id="daw-wave">
                <option value="sawtooth">Synth: Sawtooth</option>
                <option value="square">Synth: Square</option>
                <option value="triangle">Synth: Triangle</option>
                <option value="sine">Synth: Sine</option>
              </select>
              <button class="st-btn" id="daw-fx">Delay: OFF</button>
            </div>
            <div class="st-grid-wrap" id="daw-grid"></div>
            <div>
              <div style="font-size:11px;font-weight:700;opacity:.65;margin-bottom:6px;">Mini Synth (C4 – C5)</div>
              <div class="st-keys" id="daw-keys"></div>
            </div>
          </div>

          <div class="st-pane" data-pane="pixel">
            <div class="px-wrap">
              <div class="px-canvas-box">
                <canvas class="px-canvas" id="px-cv" width="384" height="384"></canvas>
              </div>
              <div class="px-side">
                <div style="display:flex;align-items:center;justify-content:space-between;">
                  <strong style="font-size:12px;">Color</strong>
                  <input type="color" id="px-col" value="#0a84ff" style="border:none;background:none;width:36px;height:28px;cursor:pointer;">
                </div>
                <div class="px-pal" id="px-pal"></div>
                <div style="display:flex;gap:5px;flex-wrap:wrap;">
                  <button class="st-btn pri" data-tool="draw">Pencil</button>
                  <button class="st-btn" data-tool="erase">Eraser</button>
                  <button class="st-btn" data-tool="fill">Fill</button>
                </div>
                <div style="display:flex;gap:6px;align-items:center;">
                  <span style="font-size:11px;opacity:.7;">Grid:</span>
                  <select class="st-sel" id="px-size" style="flex:1;">
                    <option value="16">16 × 16</option>
                    <option value="32">32 × 32</option>
                  </select>
                </div>
                <div style="display:flex;gap:5px;flex-wrap:wrap;">
                  <button class="st-btn" id="px-grid-tgl">Grid: ON</button>
                  <button class="st-btn" id="px-undo">Undo</button>
                  <button class="st-btn" id="px-clear">Clear</button>
                </div>
                <button class="st-btn play" id="px-export" style="width:100%;">⬇ Export PNG</button>
              </div>
            </div>
          </div>
        </div>
      `;

      // --- Tab Switching ---
      body.querySelectorAll(".st-tab").forEach((tab) => {
        tab.onclick = () => {
          const target = tab.dataset.tab;
          body.querySelectorAll(".st-tab").forEach((t) => t.classList.toggle("act", t === tab));
          body.querySelectorAll(".st-pane").forEach((p) => p.classList.toggle("act", p.dataset.pane === target));
        };
      });

      // --- Web Audio Engine ---
      let actx = null;
      let delayOn = false;
      function getCtx() {
        if (!actx) actx = new (window.AudioContext || window.webkitAudioContext)();
        if (actx.state === "suspended") actx.resume();
        return actx;
      }
      function outNode(c) {
        if (!delayOn) return c.destination;
        const mix = c.createGain();
        const del = c.createDelay(0.5);
        del.delayTime.value = 0.22;
        const fb = c.createGain();
        fb.gain.value = 0.35;
        mix.connect(c.destination);
        mix.connect(del);
        del.connect(fb);
        fb.connect(del);
        del.connect(c.destination);
        return mix;
      }
      function playNote(freq, dur = 0.28, wave = null) {
        const c = getCtx();
        const osc = c.createOscillator();
        const g = c.createGain();
        osc.type = wave || body.querySelector("#daw-wave").value;
        osc.frequency.value = freq;
        g.gain.setValueAtTime(0.18, c.currentTime);
        g.gain.exponentialRampToValueAtTime(0.001, c.currentTime + dur);
        osc.connect(g);
        g.connect(outNode(c));
        osc.start();
        osc.stop(c.currentTime + dur);
      }
      function hitTrack(ti) {
        const c = getCtx();
        const dest = outNode(c);
        const now = c.currentTime;
        if (ti === 0) {
          const o = c.createOscillator(), g = c.createGain();
          o.frequency.setValueAtTime(145, now);
          o.frequency.exponentialRampToValueAtTime(38, now + 0.14);
          g.gain.setValueAtTime(0.45, now);
          g.gain.exponentialRampToValueAtTime(0.001, now + 0.16);
          o.connect(g); g.connect(dest); o.start(now); o.stop(now + 0.17);
        } else if (ti === 1 || ti === 3) {
          const buf = c.createBuffer(1, c.sampleRate * 0.12, c.sampleRate);
          const data = buf.getChannelData(0);
          for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
          const src = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
          src.buffer = buf; f.type = "highpass"; f.frequency.value = ti === 1 ? 900 : 1600;
          g.gain.setValueAtTime(ti === 1 ? 0.28 : 0.22, now);
          g.gain.exponentialRampToValueAtTime(0.001, now + 0.12);
          src.connect(f); f.connect(g); g.connect(dest); src.start(now);
        } else if (ti === 2) {
          const buf = c.createBuffer(1, c.sampleRate * 0.04, c.sampleRate);
          const data = buf.getChannelData(0);
          for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
          const src = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
          src.buffer = buf; f.type = "highpass"; f.frequency.value = 6500;
          g.gain.setValueAtTime(0.14, now);
          g.gain.exponentialRampToValueAtTime(0.001, now + 0.04);
          src.connect(f); f.connect(g); g.connect(dest); src.start(now);
        } else if (ti === 4) {
          playNote(65.41, 0.22, "triangle");
        } else {
          playNote(329.63, 0.18);
        }
      }

      // --- Sequencer State ---
      let grid = PRESETS.house.map((r) => [...r]);
      let step = -1;
      let timer = null;
      const gridEl = body.querySelector("#daw-grid");
      const playBtn = body.querySelector("#daw-play");

      function renderGrid() {
        gridEl.innerHTML = TRACKS.map((name, ti) => {
          const steps = grid[ti]
            .map((on, si) => `<div class="st-step ${si % 4 === 0 ? "beat" : ""} ${on ? "on" : ""} ${si === step ? "cur" : ""}" data-t="${ti}" data-s="${si}"></div>`)
            .join("");
          return `<div class="st-row"><div class="st-lbl">${name}</div>${steps}</div>`;
        }).join("");
        gridEl.querySelectorAll(".st-step").forEach((el) => {
          el.onclick = () => {
            const ti = +el.dataset.t, si = +el.dataset.s;
            grid[ti][si] = grid[ti][si] ? 0 : 1;
            el.classList.toggle("on", !!grid[ti][si]);
            if (grid[ti][si]) hitTrack(ti);
          };
        });
      }
      renderGrid();

      function stopSeq() {
        clearInterval(timer);
        timer = null;
        step = -1;
        playBtn.textContent = "▶ Play";
        playBtn.classList.remove("stop");
        playBtn.classList.add("play");
        renderGrid();
      }
      function startSeq() {
        const bpm = Math.max(60, Math.min(200, Number(body.querySelector("#daw-bpm").value) || 120));
        const ms = (60 / bpm / 4) * 1000;
        playBtn.textContent = "■ Stop";
        playBtn.classList.remove("play");
        playBtn.classList.add("stop");
        timer = setInterval(() => {
          step = (step + 1) % 16;
          grid.forEach((row, ti) => { if (row[step]) hitTrack(ti); });
          gridEl.querySelectorAll(".st-step").forEach((el) => {
            el.classList.toggle("cur", +el.dataset.s === step);
          });
        }, ms);
      }

      playBtn.onclick = () => (timer ? stopSeq() : startSeq());
      body.querySelector("#daw-preset").onchange = (e) => {
        const k = e.target.value;
        grid = k === "clear" ? TRACKS.map(() => Array(16).fill(0)) : PRESETS[k].map((r) => [...r]);
        renderGrid();
      };
      body.querySelector("#daw-fx").onclick = (e) => {
        delayOn = !delayOn;
        e.target.textContent = "Delay: " + (delayOn ? "ON" : "OFF");
        e.target.classList.toggle("pri", delayOn);
      };

      // Piano Keys
      const keysEl = body.querySelector("#daw-keys");
      keysEl.innerHTML = NOTES.map(([lbl, f, sh]) => `<div class="st-key ${sh ? "sharp" : ""}" data-f="${f}">${lbl}</div>`).join("");
      keysEl.querySelectorAll(".st-key").forEach((k) => {
        k.onpointerdown = () => {
          k.classList.add("down");
          playNote(Number(k.dataset.f), 0.35);
          setTimeout(() => k.classList.remove("down"), 180);
        };
      });

      // --- Pixel Art Studio ---
      const cv = body.querySelector("#px-cv");
      const ctx = cv.getContext("2d");
      const colIn = body.querySelector("#px-col");
      const palEl = body.querySelector("#px-pal");
      let dim = 16;
      let showGrid = true;
      let tool = "draw";
      let color = "#0a84ff";
      let painting = false;
      let cells = Array(dim * dim).fill("");
      const undoStack = [];

      function drawPx() {
        const sz = cv.width / dim;
        ctx.clearRect(0, 0, cv.width, cv.height);
        for (let y = 0; y < dim; y++) {
          for (let x = 0; x < dim; x++) {
            const c = cells[y * dim + x];
            ctx.fillStyle = c || ((x + y) % 2 === 0 ? "#1f232c" : "#181b22");
            ctx.fillRect(x * sz, y * sz, sz, sz);
            if (showGrid) {
              ctx.strokeStyle = "rgba(255,255,255,0.06)";
              ctx.strokeRect(x * sz, y * sz, sz, sz);
            }
          }
        }
      }

      function flood(x, y, target, fill) {
        if (target === fill) return;
        const stck = [[x, y]];
        while (stck.length) {
          const [cx, cy] = stck.pop();
          if (cx < 0 || cy < 0 || cx >= dim || cy >= dim) continue;
          const idx = cy * dim + cx;
          if (cells[idx] !== target) continue;
          cells[idx] = fill;
          stck.push([cx + 1, cy], [cx - 1, cy], [cx, cy + 1], [cx, cy - 1]);
        }
      }

      function applyAt(e) {
        const r = cv.getBoundingClientRect();
        const x = Math.floor(((e.clientX - r.left) / r.width) * dim);
        const y = Math.floor(((e.clientY - r.top) / r.height) * dim);
        if (x < 0 || y < 0 || x >= dim || y >= dim) return;
        const idx = y * dim + x;
        if (tool === "fill") {
          flood(x, y, cells[idx], color);
        } else {
          cells[idx] = tool === "erase" ? "" : color;
        }
        drawPx();
      }

      cv.addEventListener("pointerdown", (e) => {
        undoStack.push([...cells]);
        if (undoStack.length > 25) undoStack.shift();
        painting = true;
        cv.setPointerCapture(e.pointerId);
        applyAt(e);
      });
      cv.addEventListener("pointermove", (e) => { if (painting && tool !== "fill") applyAt(e); });
      cv.addEventListener("pointerup", () => { painting = false; });

      palEl.innerHTML = PALETTE.map((c) => `<div class="px-sw ${c === color ? "act" : ""}" data-c="${c}" style="background:${c}"></div>`).join("");
      palEl.querySelectorAll(".px-sw").forEach((sw) => {
        sw.onclick = () => {
          color = sw.dataset.c;
          colIn.value = color;
          palEl.querySelectorAll(".px-sw").forEach((x) => x.classList.toggle("act", x === sw));
        };
      });
      colIn.oninput = (e) => { color = e.target.value; };

      body.querySelectorAll("[data-tool]").forEach((btn) => {
        btn.onclick = () => {
          tool = btn.dataset.tool;
          body.querySelectorAll("[data-tool]").forEach((b) => b.classList.toggle("pri", b === btn));
        };
      });
      body.querySelector("#px-size").onchange = (e) => {
        dim = Number(e.target.value);
        cells = Array(dim * dim).fill("");
        undoStack.length = 0;
        drawPx();
      };
      body.querySelector("#px-grid-tgl").onclick = (e) => {
        showGrid = !showGrid;
        e.target.textContent = "Grid: " + (showGrid ? "ON" : "OFF");
        drawPx();
      };
      body.querySelector("#px-undo").onclick = () => {
        if (undoStack.length) { cells = undoStack.pop(); drawPx(); }
      };
      body.querySelector("#px-clear").onclick = () => {
        undoStack.push([...cells]);
        cells = Array(dim * dim).fill("");
        drawPx();
      };
      body.querySelector("#px-export").onclick = () => {
        const exp = document.createElement("canvas");
        exp.width = dim * 16;
        exp.height = dim * 16;
        const ec = exp.getContext("2d");
        for (let y = 0; y < dim; y++) {
          for (let x = 0; x < dim; x++) {
            if (!cells[y * dim + x]) continue;
            ec.fillStyle = cells[y * dim + x];
            ec.fillRect(x * 16, y * 16, 16, 16);
          }
        }
        const a = document.createElement("a");
        a.href = exp.toDataURL("image/png");
        a.download = `jarvis-pixel-${dim}x${dim}.png`;
        a.click();
      };

      drawPx();
    },
  });
})();
