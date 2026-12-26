from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

router = APIRouter()

SAVE_DIR = Path("data")
SAVE_FILE = SAVE_DIR / "code_studio.json"


class CodeWorkspacePayload(BaseModel):
    files: list[dict[str, Any]]


@router.get("/api/code/workspace")
async def get_code_workspace():
    if not SAVE_FILE.exists():
        return {"ok": True, "files": []}
    try:
        data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
        return {"ok": True, "files": data.get("files", [])}
    except Exception:
        return {"ok": False, "files": []}


@router.post("/api/code/workspace")
async def save_code_workspace(payload: CodeWorkspacePayload):
    try:
        SAVE_DIR.mkdir(parents=True, exist_ok=True)
        SAVE_FILE.write_text(
            json.dumps({"files": payload.files}, indent=2),
            encoding="utf-8",
        )
        return {"ok": True, "count": len(payload.files)}
    except Exception:
        return {"ok": False, "error": "Disk save unavailable; kept in browser storage."}


CODE_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Code Studio // JARVIS</title>
<style>
  :root {
    --bg: #1e1e1e;
    --sidebar: #252526;
    --activity: #333333;
    --tabbar: #2d2d2d;
    --border: #3c3c3c;
    --accent: #007acc;
    --text: #d4d4d4;
    --muted: #858585;
    --green: #4ec9b0;
    --amber: #dcdcaa;
    --red: #f48771;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0; width: 100%; height: 100%;
    overflow: hidden; background: var(--bg); color: var(--text);
    font-family: Inter, system-ui, -apple-system, Segoe UI, sans-serif;
  }
  .workbench { display: flex; width: 100%; height: calc(100% - 24px); }

  /* Activity bar */
  .activity {
    width: 46px; background: var(--activity); border-right: 1px solid #181818;
    display: flex; flex-direction: column; align-items: center; padding: 8px 0; gap: 10px;
  }
  .act-btn {
    width: 34px; height: 34px; border-radius: 6px; border: none;
    background: transparent; color: #bbb; font-size: 16px; cursor: pointer;
    display: flex; align-items: center; justify-content: center; text-decoration: none;
  }
  .act-btn:hover, .act-btn.active { color: #fff; background: rgba(255,255,255,0.1); }

  /* Explorer sidebar */
  .sidebar {
    width: 230px; min-width: 170px; background: var(--sidebar);
    border-right: 1px solid var(--border); display: flex; flex-direction: column;
  }
  .sb-hdr {
    padding: 8px 12px; font-size: 11px; font-weight: 700; letter-spacing: 0.08em;
    text-transform: uppercase; color: #bbb; display: flex; justify-content: space-between; align-items: center;
    border-bottom: 1px solid var(--border);
  }
  .sb-hdr button {
    background: none; border: none; color: #ccc; cursor: pointer; font-size: 14px; padding: 2px 5px;
    border-radius: 4px;
  }
  .sb-hdr button:hover { background: rgba(255,255,255,0.12); color: #fff; }
  .file-list { flex: 1; overflow-y: auto; padding: 6px 0; }
  .file-item {
    display: flex; align-items: center; justify-content: space-between;
    padding: 5px 12px; font-size: 13px; cursor: pointer; color: #ccc; gap: 6px;
  }
  .file-item:hover { background: #2a2d2e; }
  .file-item.active { background: #094771; color: #fff; }
  .file-item .nm { flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .file-item .del { opacity: 0; background: none; border: none; color: #bbb; cursor: pointer; font-size: 13px; }
  .file-item:hover .del { opacity: 1; }
  .file-item .del:hover { color: var(--red); }

  /* Editor area */
  .main { flex: 1; display: flex; flex-direction: column; min-width: 0; }
  .tabs {
    height: 36px; background: var(--tabbar); border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between; padding-right: 10px;
  }
  .tab-scroll { display: flex; overflow-x: auto; height: 100%; }
  .tab {
    display: flex; align-items: center; gap: 8px; padding: 0 12px; height: 100%;
    font-size: 12px; color: #969696; background: #2d2d2d; border-right: 1px solid #252526;
    cursor: pointer; white-space: nowrap;
  }
  .tab.active { background: var(--bg); color: #fff; border-top: 2px solid var(--accent); }
  .tab-actions { display: flex; gap: 6px; align-items: center; }
  .btn {
    background: #3a3d41; color: #eee; border: 1px solid #4c4f53; border-radius: 5px;
    padding: 4px 9px; font-size: 11px; font-weight: 600; cursor: pointer;
  }
  .btn:hover { background: #4a4e53; }
  .btn.primary { background: var(--accent); border-color: var(--accent); color: #fff; }

  .split { flex: 1; display: flex; min-height: 0; }
  .editor-wrap {
    flex: 1; display: flex; min-width: 0; position: relative; background: var(--bg);
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 14px; line-height: 1.55;
  }
  .gutter {
    width: 48px; padding: 12px 8px 12px 0; text-align: right; color: #6e7681;
    background: var(--bg); border-right: 1px solid #2b2b2b; overflow: hidden; user-select: none;
    white-space: pre;
  }
  textarea#editor {
    flex: 1; border: none; outline: none; resize: none; background: var(--bg); color: #d4d4d4;
    padding: 12px 16px; font-family: inherit; font-size: inherit; line-height: inherit;
    tab-size: 2; white-space: pre; overflow: auto;
  }

  .preview-pane {
    width: 42%; min-width: 220px; border-left: 1px solid var(--border);
    display: flex; flex-direction: column; background: #141414;
  }
  .preview-pane.hidden { display: none; }
  .pv-hdr {
    padding: 6px 10px; font-size: 11px; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.06em; color: #bbb; background: var(--sidebar);
    border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center;
  }
  iframe#preview { flex: 1; border: none; background: #fff; width: 100%; }
  .console-out {
    flex: 1; padding: 10px; font-family: ui-monospace, Menlo, Consolas, monospace;
    font-size: 12px; color: #d4d4d4; overflow-y: auto; white-space: pre-wrap;
  }
  .console-out .err { color: var(--red); }

  /* Status bar */
  .statusbar {
    height: 24px; background: var(--accent); color: #fff; font-size: 11px;
    display: flex; align-items: center; justify-content: space-between; padding: 0 12px;
  }
</style>
</head>
<body>
<div class="workbench">
  <div class="activity">
    <a class="act-btn" href="/launcher" title="Back to Apps">←</a>
    <button class="act-btn active" onclick="toggleSidebar()" title="Explorer">📁</button>
    <button class="act-btn" onclick="runPreview()" title="Run / Preview">▶</button>
    <button class="act-btn" onclick="downloadCurrent()" title="Download File">⬇</button>
  </div>

  <aside class="sidebar" id="sidebar">
    <div class="sb-hdr">
      <span>Explorer</span>
      <div>
        <button onclick="newFile()" title="New File">+</button>
        <button onclick="renameCurrent()" title="Rename File">✎</button>
      </div>
    </div>
    <div class="file-list" id="file-list"></div>
  </aside>

  <section class="main">
    <div class="tabs">
      <div class="tab-scroll" id="tab-bar"></div>
      <div class="tab-actions">
        <button class="btn primary" onclick="runPreview()">▶ Run</button>
        <button class="btn" id="btn-pv" onclick="togglePreview()">Hide Preview</button>
      </div>
    </div>

    <div class="split">
      <div class="editor-wrap">
        <div class="gutter" id="gutter">1</div>
        <textarea id="editor" spellcheck="false" oninput="onInput()" onscroll="syncScroll()" onclick="updateCursor()" onkeyup="updateCursor()"></textarea>
      </div>

      <div class="preview-pane" id="preview-pane">
        <div class="pv-hdr">
          <span id="pv-title">Live Preview</span>
          <button class="btn" style="padding:2px 7px;font-size:10px;" onclick="switchRightMode()">Switch Mode</button>
        </div>
        <iframe id="preview" sandbox="allow-scripts"></iframe>
        <div class="console-out" id="console-out" style="display:none;"></div>
      </div>
    </div>
  </section>
</div>

<div class="statusbar">
  <span id="sb-left">Code Studio • Ready</span>
  <span id="sb-right">Ln 1, Col 1 • UTF-8 • Saved</span>
</div>

<script>
(() => {
  const LS_KEY = "jarvis_code_studio_v1";
  const DEFAULT_FILES = [
    {
      id: "f1",
      name: "index.html",
      content: `<!DOCTYPE html>\n<html>\n<head>\n  <style>\n    body {\n      margin: 0; height: 100vh;\n      display: grid; place-items: center;\n      background: #0f172a; color: #e2e8f0;\n      font-family: system-ui, sans-serif;\n    }\n    button {\n      padding: 10px 18px; border: none; border-radius: 8px;\n      background: #38bdf8; color: #0f172a; font-weight: 700; cursor: pointer;\n    }\n  </style>\n</head>\n<body>\n  <div style="text-align:center">\n    <h1>Hello from Code Studio</h1>\n    <button onclick="this.textContent='Clicked! 🚀'">Click me</button>\n  </div>\n</body>\n</html>`
    },
    {
      id: "f2",
      name: "script.js",
      content: `// Hit Run (in Console mode) to execute\nconst items = ["Mini-City", "Flight Deck", "Code Studio"];\nitems.forEach((name, i) => console.log(\`\${i + 1}. \${name}\`));\n`
    },
    {
      id: "f3",
      name: "notes.md",
      content: `# Scratchpad\n\n- Edit index.html and press Run for live preview\n- Switch Preview mode for JS console output\n- Auto-saves locally and to data/code_studio.json\n`
    }
  ];

  let files = [];
  let activeId = null;
  let rightMode = "preview"; // preview | console
  let saveTimer = null;

  const editor = document.getElementById("editor");
  const gutter = document.getElementById("gutter");

  function cur() { return files.find(f => f.id === activeId) || null; }

  function updateGutter() {
    const lines = editor.value.split("\n").length;
    let out = "";
    for (let i = 1; i <= lines; i++) out += i + "\n";
    gutter.textContent = out;
  }
  window.syncScroll = () => { gutter.scrollTop = editor.scrollTop; };

  function updateCursor() {
    const pos = editor.selectionStart || 0;
    const before = editor.value.slice(0, pos).split("\n");
    const ln = before.length;
    const col = before[before.length - 1].length + 1;
    const f = cur();
    const ext = f ? (f.name.split(".").pop() || "txt").toUpperCase() : "TXT";
    document.getElementById("sb-right").textContent = `Ln ${ln}, Col ${col} • ${ext} • UTF-8`;
  }
  window.updateCursor = updateCursor;

  function persist() {
    localStorage.setItem(LS_KEY, JSON.stringify(files));
    document.getElementById("sb-left").textContent = "Code Studio • Saving...";
    clearTimeout(saveTimer);
    saveTimer = setTimeout(async () => {
      try {
        await fetch("/api/code/workspace", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ files })
        });
      } catch (e) {}
      document.getElementById("sb-left").textContent = "Code Studio • Saved";
    }, 350);
  }

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function renderNav() {
    document.getElementById("file-list").innerHTML = files.map(f => `
      <div class="file-item ${f.id === activeId ? "active" : ""}" onclick="selectFile('${f.id}')">
        <span class="nm">${esc(f.name)}</span>
        <button class="del" onclick="event.stopPropagation();deleteFile('${f.id}')" title="Delete">×</button>
      </div>
    `).join("");

    document.getElementById("tab-bar").innerHTML = files.map(f => `
      <div class="tab ${f.id === activeId ? "active" : ""}" onclick="selectFile('${f.id}')">
        <span>${esc(f.name)}</span>
      </div>
    `).join("");
  }

  window.selectFile = (id) => {
    activeId = id;
    const f = cur();
    editor.value = f ? f.content : "";
    updateGutter();
    updateCursor();
    renderNav();
  };

  window.onInput = () => {
    const f = cur();
    if (!f) return;
    f.content = editor.value;
    updateGutter();
    updateCursor();
    persist();
  };

  editor.addEventListener("keydown", (e) => {
    if (e.key === "Tab") {
      e.preventDefault();
      const s = editor.selectionStart, end = editor.selectionEnd;
      editor.value = editor.value.slice(0, s) + "  " + editor.value.slice(end);
      editor.selectionStart = editor.selectionEnd = s + 2;
      onInput();
    } else if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
      e.preventDefault();
      persist();
    } else if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      runPreview();
    }
  });

  window.newFile = () => {
    const name = prompt("New file name:", "untitled.js");
    if (!name || !name.trim()) return;
    const id = "f_" + Date.now();
    files.push({ id, name: name.trim(), content: "" });
    persist();
    selectFile(id);
    editor.focus();
  };

  window.renameCurrent = () => {
    const f = cur();
    if (!f) return;
    const name = prompt("Rename file:", f.name);
    if (!name || !name.trim()) return;
    f.name = name.trim();
    persist();
    renderNav();
    updateCursor();
  };

  window.deleteFile = (id) => {
    const f = files.find(x => x.id === id);
    if (!f) return;
    if (!confirm(`Delete "${f.name}"?`)) return;
    files = files.filter(x => x.id !== id);
    if (!files.length) files = [...DEFAULT_FILES];
    persist();
    selectFile(files[0].id);
  };

  window.downloadCurrent = () => {
    const f = cur();
    if (!f) return;
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([f.content], { type: "text/plain;charset=utf-8" }));
    a.download = f.name;
    a.click();
    URL.revokeObjectURL(a.href);
  };

  window.toggleSidebar = () => {
    const sb = document.getElementById("sidebar");
    sb.style.display = sb.style.display === "none" ? "flex" : "none";
  };

  window.togglePreview = () => {
    const pane = document.getElementById("preview-pane");
    const hidden = pane.classList.toggle("hidden");
    document.getElementById("btn-pv").textContent = hidden ? "Show Preview" : "Hide Preview";
  };

  window.switchRightMode = () => {
    rightMode = rightMode === "preview" ? "console" : "preview";
    document.getElementById("pv-title").textContent = rightMode === "preview" ? "Live Preview" : "JS Console";
    document.getElementById("preview").style.display = rightMode === "preview" ? "block" : "none";
    document.getElementById("console-out").style.display = rightMode === "console" ? "block" : "none";
  };

  window.runPreview = () => {
    const f = cur();
    if (!f) return;
    if (f.name.endsWith(".js")) {
      if (rightMode !== "console") switchRightMode();
      const out = document.getElementById("console-out");
      out.innerHTML = "";
      const logs = [];
      const fakeConsole = {
        log: (...args) => logs.push(args.map(a => typeof a === "object" ? JSON.stringify(a, null, 2) : String(a)).join(" ")),
        error: (...args) => logs.push("[ERR] " + args.join(" ")),
      };
      try {
        new Function("console", f.content)(fakeConsole);
        out.textContent = logs.join("\n") || "(no output)";
      } catch (err) {
        out.innerHTML = `<span class="err">${esc(String(err))}</span>`;
      }
      return;
    }
    if (rightMode !== "preview") switchRightMode();
    const htmlFile = f.name.endsWith(".html") ? f : (files.find(x => x.name.endsWith(".html")) || f);
    document.getElementById("preview").srcdoc = htmlFile.content;
  };

  async function init() {
    try {
      const r = await fetch("/api/code/workspace");
      if (r.ok) {
        const d = await r.json();
        if (d.ok && Array.isArray(d.files) && d.files.length) files = d.files;
      }
    } catch (e) {}
    if (!files.length) {
      const raw = localStorage.getItem(LS_KEY);
      if (raw) { try { files = JSON.parse(raw); } catch (e) {} }
    }
    if (!files.length) files = [...DEFAULT_FILES];
    selectFile(files[0].id);
    runPreview();
  }
  init();
})();
</script>
</body>
</html>
"""


@router.get("/code", response_class=HTMLResponse)
async def code_home():
    return HTMLResponse(CODE_HTML)
