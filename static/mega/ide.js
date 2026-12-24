/* JARVIS Mega OS — Part 4/5: Mini IDE & Code Playground */
(function () {
  if (!window.MegaWM) return;

  if (!document.getElementById("mega-ide-style")) {
    const st = document.createElement("style");
    st.id = "mega-ide-style";
    st.textContent = `
      .ide-root{display:flex;flex-direction:column;height:100%;background:#111318;color:#e8eaed;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display",sans-serif;overflow:hidden}
      .ide-bar{display:flex;align-items:center;gap:6px;padding:7px 10px;background:#1b1e26;border-bottom:1px solid rgba(255,255,255,.08);overflow-x:auto;flex-shrink:0}
      .ide-btn{border:none;border-radius:8px;padding:5px 10px;background:rgba(255,255,255,.09);color:#e8eaed;font-size:11.5px;font-weight:700;cursor:pointer;white-space:nowrap;flex-shrink:0}
      .ide-btn:hover{background:rgba(255,255,255,.17)}
      .ide-btn.pri{background:#0a84ff;color:#fff}
      .ide-btn.run{background:#30d158;color:#08160c}
      .ide-sel{background:#111318;border:1px solid rgba(255,255,255,.14);color:#e8eaed;border-radius:8px;padding:4px 8px;font-size:11.5px;outline:none;flex-shrink:0}
      .ide-main{flex:1;display:flex;min-height:0;overflow:hidden}
      .ide-left{flex:1;display:flex;flex-direction:column;min-width:220px;border-right:1px solid rgba(255,255,255,.1)}
      .ide-tabs{display:flex;align-items:center;gap:2px;padding:4px 8px 0;background:#161920;border-bottom:1px solid rgba(255,255,255,.08);flex-shrink:0}
      .ide-tab{border:none;background:transparent;color:#9aa0a6;padding:6px 12px;border-radius:8px 8px 0 0;font-size:11.5px;font-weight:700;cursor:pointer}
      .ide-tab.act{background:#0d0f14;color:#fff;border:1px solid rgba(255,255,255,.08);border-bottom:none}
      .ide-editor-wrap{flex:1;display:flex;position:relative;background:#0d0f14;min-height:0;overflow:hidden}
      .ide-lines{width:38px;padding:12px 6px;text-align:right;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;line-height:1.55;color:#4f5666;background:#0a0c10;user-select:none;overflow:hidden;flex-shrink:0}
      .ide-ta{flex:1;border:none;outline:none;resize:none;background:transparent;color:#e6edf3;padding:12px;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;line-height:1.55;tab-size:2;white-space:pre;overflow:auto}
      .ide-right{flex:1;display:flex;flex-direction:column;min-width:200px;background:#fff}
      .ide-preview{flex:1;width:100%;border:none;background:#fff;min-height:0}
      .ide-console{height:125px;background:#0d0f14;border-top:1px solid rgba(255,255,255,.12);display:flex;flex-direction:column;flex-shrink:0}
      .ide-con-head{display:flex;justify-content:space-between;align-items:center;padding:4px 10px;background:#161920;font-size:11px;font-weight:700;color:#9aa0a6;border-bottom:1px solid rgba(255,255,255,.07)}
      .ide-con-out{flex:1;overflow-y:auto;padding:6px 10px;font-family:ui-monospace,Menlo,monospace;font-size:11.5px;line-height:1.45}
      .ide-log{color:#e6edf3;border-bottom:1px solid rgba(255,255,255,.04);padding:2px 0;white-space:pre-wrap;word-break:break-word}
      .ide-log.warn{color:#ffd60a}
      .ide-log.error{color:#ff453a}
      .ide-modal{position:absolute;inset:0;background:rgba(0,0,0,.62);backdrop-filter:blur(6px);display:none;align-items:center;justify-content:center;padding:14px;z-index:10}
      .ide-modal.open{display:flex}
      .ide-card{width:min(94%,420px);max-height:80%;overflow-y:auto;background:#1b1e26;border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:8px}
      .ide-snip{display:flex;justify-content:space-between;align-items:center;padding:8px 10px;border-radius:9px;background:rgba(255,255,255,.06);font-size:12px;cursor:pointer}
      .ide-snip:hover{background:rgba(255,255,255,.12)}
      @media (max-width:680px){.ide-main{flex-direction:column}.ide-left{border-right:none;border-bottom:1px solid rgba(255,255,255,.1)}}
    `;
    document.head.appendChild(st);
  }

  const TEMPLATES = {
    card: {
      html: `<div class="card">\n  <h2>JARVIS Mini IDE</h2>\n  <p>Edit HTML, CSS, or JS and watch it update live.</p>\n  <button id="btn">Click Me</button>\n</div>`,
      css: `body{margin:0;height:100vh;display:grid;place-items:center;background:radial-gradient(circle at 20% 20%,#1b3a66,#090c12);font-family:-apple-system,sans-serif;color:#fff}\n.card{padding:26px 30px;border-radius:20px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.18);backdrop-filter:blur(16px);text-align:center;max-width:300px}\nbutton{margin-top:12px;border:none;border-radius:999px;padding:9px 18px;background:#0a84ff;color:#fff;font-weight:700;cursor:pointer}`,
      js: `let n = 0;\ndocument.getElementById("btn").onclick = (e) => {\n  n++;\n  e.target.textContent = "Clicked " + n + "x";\n  console.log("Button clicked:", n);\n};`,
    },
    ball: {
      html: `<canvas id="c"></canvas>`,
      css: `body{margin:0;overflow:hidden;background:#0a0c12}canvas{display:block}`,
      js: `const c = document.getElementById("c"), ctx = c.getContext("2d");\nc.width = innerWidth; c.height = innerHeight;\nlet x = 80, y = 80, vx = 4, vy = 3, r = 24;\nfunction loop(){\n  ctx.fillStyle = "rgba(10,12,18,0.22)";\n  ctx.fillRect(0,0,c.width,c.height);\n  x += vx; y += vy;\n  if(x < r || x > c.width - r) vx *= -1;\n  if(y < r || y > c.height - r) vy *= -1;\n  ctx.beginPath();\n  ctx.arc(x, y, r, 0, Math.PI * 2);\n  ctx.fillStyle = "#0a84ff";\n  ctx.fill();\n  requestAnimationFrame(loop);\n}\nloop();\nconsole.log("Animation started!");`,
    },
    counter: {
      html: `<div class="wrap">\n  <h1 id="val">0</h1>\n  <div class="row">\n    <button id="dec">−</button>\n    <button id="rst">Reset</button>\n    <button id="inc">+</button>\n  </div>\n</div>`,
      css: `body{margin:0;height:100vh;display:grid;place-items:center;background:#12141a;color:#fff;font-family:-apple-system,sans-serif}\n.wrap{text-align:center}h1{font-size:4rem;margin:0 0 16px}\n.row{display:flex;gap:10px}button{padding:10px 18px;border:none;border-radius:12px;background:#242938;color:#fff;font-size:1.1rem;font-weight:700;cursor:pointer}#inc{background:#30d158;color:#000}`,
      js: `let count = 0;\nconst val = document.getElementById("val");\nconst render = () => { val.textContent = count; console.log("count =", count); };\ndocument.getElementById("inc").onclick = () => { count++; render(); };\ndocument.getElementById("dec").onclick = () => { count--; render(); };\ndocument.getElementById("rst").onclick = () => { count = 0; render(); };`,
    },
    blank: {
      html: `<h1>Hello World</h1>`,
      css: `body{font-family:sans-serif;padding:24px}`,
      js: `console.log("Ready");`,
    },
  };

  window.MegaWM.register("ide", {
    title: "Mini IDE",
    icon: "💻",
    width: 980,
    height: 600,
    render(body) {
      const files = { ...TEMPLATES.card };
      let activeFile = "html";
      let autoRun = true;
      let timer = null;
      const msgChannel = "ide-" + Date.now() + "-" + Math.random().toString(36).slice(2, 6);

      body.style.padding = "0";
      body.style.position = "relative";
      body.innerHTML = `
        <div class="ide-root">
          <div class="ide-bar">
            <button class="ide-btn run" data-act="run">▶ Run</button>
            <button class="ide-btn pri" data-act="auto">Auto: ON</button>
            <select class="ide-sel" data-act="tpl">
              <option value="card">Template: Glass Card</option>
              <option value="ball">Template: Bouncing Ball</option>
              <option value="counter">Template: Counter App</option>
              <option value="blank">Template: Blank</option>
            </select>
            <button class="ide-btn" data-act="save">Save Snippet</button>
            <button class="ide-btn" data-act="load">Snippets</button>
            <button class="ide-btn" data-act="export">Export .html</button>
            <button class="ide-btn" data-act="popout">↗ Pop Out</button>
          </div>
          <div class="ide-main">
            <div class="ide-left">
              <div class="ide-tabs">
                <button class="ide-tab act" data-file="html">index.html</button>
                <button class="ide-tab" data-file="css">style.css</button>
                <button class="ide-tab" data-file="js">script.js</button>
              </div>
              <div class="ide-editor-wrap">
                <div class="ide-lines">1</div>
                <textarea class="ide-ta" spellcheck="false"></textarea>
              </div>
            </div>
            <div class="ide-right">
              <iframe class="ide-preview" sandbox="allow-scripts allow-modals"></iframe>
              <div class="ide-console">
                <div class="ide-con-head">
                  <span>Console</span>
                  <button class="ide-btn" data-act="clrcon" style="padding:2px 7px;font-size:10px;">Clear</button>
                </div>
                <div class="ide-con-out"></div>
              </div>
            </div>
          </div>
          <div class="ide-modal">
            <div class="ide-card">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <strong>Saved Snippets</strong>
                <button class="ide-btn" data-act="closem">✕</button>
              </div>
              <div class="ide-snip-list" style="display:flex;flex-direction:column;gap:6px;"></div>
            </div>
          </div>
        </div>
      `;

      const ta = body.querySelector(".ide-ta");
      const lines = body.querySelector(".ide-lines");
      const preview = body.querySelector(".ide-preview");
      const conOut = body.querySelector(".ide-con-out");
      const modal = body.querySelector(".ide-modal");
      const snipList = body.querySelector(".ide-snip-list");
      const autoBtn = body.querySelector('[data-act="auto"]');

      function updateLines() {
        const count = (ta.value || "").split("\n").length;
        lines.innerHTML = Array.from({ length: count }, (_, i) => i + 1).join("<br>");
      }

      function appendLog(level, args) {
        const div = document.createElement("div");
        div.className = "ide-log " + level;
        div.textContent = args
          .map((a) => (typeof a === "object" ? JSON.stringify(a) : String(a)))
          .join(" ");
        conOut.appendChild(div);
        conOut.scrollTop = conOut.scrollHeight;
      }

      function buildDoc(withBridge) {
        const bridge = withBridge
          ? `<script>(function(){
              const send=(level,args)=>{try{parent.postMessage({__ide:"${msgChannel}",level,args:args.map(a=>{if(a instanceof Error)return a.message;if(typeof a==="object")try{return JSON.stringify(a);}catch(_){return String(a);}return String(a);})},"*");}catch(_){}};
              ["log","warn","error"].forEach(k=>{const orig=console[k].bind(console);console[k]=(...a)=>{send(k,a);orig(...a);};});
              window.addEventListener("error",e=>send("error",[e.message]));
            })();<\/script>`
          : "";
        return `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${files.css}</style>${bridge}</head><body>${files.html}<script>try{${files.js}}catch(e){console.error(e);}<\/script></body></html>`;
      }

      function runPreview() {
        conOut.innerHTML = "";
        preview.srcdoc = buildDoc(true);
      }

      function switchFile(f) {
        files[activeFile] = ta.value;
        activeFile = f;
        ta.value = files[f];
        body.querySelectorAll(".ide-tab").forEach((b) => {
          b.classList.toggle("act", b.dataset.file === f);
        });
        updateLines();
      }

      window.addEventListener("message", (e) => {
        if (!e.data || e.data.__ide !== msgChannel) return;
        appendLog(e.data.level || "log", e.data.args || []);
      });

      ta.value = files[activeFile];
      updateLines();
      runPreview();

      ta.addEventListener("input", () => {
        files[activeFile] = ta.value;
        updateLines();
        if (autoRun) {
          clearTimeout(timer);
          timer = setTimeout(runPreview, 420);
        }
      });
      ta.addEventListener("scroll", () => { lines.scrollTop = ta.scrollTop; });
      ta.addEventListener("keydown", (e) => {
        if (e.key === "Tab") {
          e.preventDefault();
          const s = ta.selectionStart, end = ta.selectionEnd;
          ta.value = ta.value.slice(0, s) + "  " + ta.value.slice(end);
          ta.selectionStart = ta.selectionEnd = s + 2;
          files[activeFile] = ta.value;
          updateLines();
        }
      });

      body.querySelectorAll(".ide-tab").forEach((btn) => {
        btn.onclick = () => switchFile(btn.dataset.file);
      });
      body.querySelector('[data-act="run"]').onclick = runPreview;
      body.querySelector('[data-act="clrcon"]').onclick = () => (conOut.innerHTML = "");
      autoBtn.onclick = () => {
        autoRun = !autoRun;
        autoBtn.textContent = "Auto: " + (autoRun ? "ON" : "OFF");
        autoBtn.classList.toggle("pri", autoRun);
      };
      body.querySelector('[data-act="tpl"]').onchange = (e) => {
        const t = TEMPLATES[e.target.value];
        if (!t) return;
        files.html = t.html;
        files.css = t.css;
        files.js = t.js;
        ta.value = files[activeFile];
        updateLines();
        runPreview();
      };
      body.querySelector('[data-act="export"]').onclick = () => {
        const blob = new Blob([buildDoc(false)], { type: "text/html" });
        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "jarvis-playground.html";
        a.click();
      };
      body.querySelector('[data-act="popout"]').onclick = () => {
        const w = window.open("", "_blank");
        if (w) { w.document.open(); w.document.write(buildDoc(false)); w.document.close(); }
      };
      body.querySelector('[data-act="save"]').onclick = async () => {
        const title = prompt("Snippet name:");
        if (!title) return;
        try {
          await fetch("/api/mega/snippets", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ title, language: "bundle", code: JSON.stringify(files) }),
          });
          appendLog("log", ["Saved snippet:", title]);
        } catch (_) {
          appendLog("error", ["Failed to save snippet"]);
        }
      };
      body.querySelector('[data-act="load"]').onclick = async () => {
        modal.classList.add("open");
        snipList.innerHTML = `<div style="font-size:12px;opacity:.6;">Loading...</div>`;
        try {
          const r = await fetch("/api/mega/snippets");
          const d = await r.json();
          const list = d.snippets || [];
          snipList.innerHTML = list.length
            ? list.map((s, i) => `<div class="ide-snip" data-idx="${i}"><span><strong>${s.title}</strong></span><small style="opacity:.6">${s.language}</small></div>`).join("")
            : `<div style="font-size:12px;opacity:.6;">No saved snippets yet.</div>`;
          snipList.querySelectorAll(".ide-snip").forEach((el) => {
            el.onclick = () => {
              const s = list[Number(el.dataset.idx)];
              try {
                const parsed = JSON.parse(s.code);
                if (parsed.html !== undefined) {
                  files.html = parsed.html || "";
                  files.css = parsed.css || "";
                  files.js = parsed.js || "";
                  ta.value = files[activeFile];
                  updateLines();
                  runPreview();
                }
              } catch (_) {}
              modal.classList.remove("open");
            };
          });
        } catch (_) {
          snipList.innerHTML = `<div style="font-size:12px;color:#ff453a;">Could not load snippets.</div>`;
        }
      };
      body.querySelector('[data-act="closem"]').onclick = () => modal.classList.remove("open");
    },
  });
})();
