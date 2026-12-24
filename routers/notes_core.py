from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

router = APIRouter()

SAVE_DIR = Path("data")
SAVE_FILE = SAVE_DIR / "notes_vault.json"


class VaultPayload(BaseModel):
    notes: list[dict[str, Any]]


@router.get("/api/notes/vault")
async def get_notes_vault():
    if not SAVE_FILE.exists():
        return {"ok": True, "notes": []}
    try:
        data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
        return {"ok": True, "notes": data.get("notes", [])}
    except Exception:
        return {"ok": False, "notes": []}


@router.post("/api/notes/vault")
async def save_notes_vault(payload: VaultPayload):
    try:
        SAVE_DIR.mkdir(parents=True, exist_ok=True)
        SAVE_FILE.write_text(
            json.dumps({"notes": payload.notes}, indent=2),
            encoding="utf-8",
        )
        return {"ok": True, "count": len(payload.notes)}
    except Exception:
        return {"ok": False, "error": "Disk save unavailable; kept in browser storage."}


NOTES_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Markdown Vault // JARVIS Notes</title>
<style>
  :root {
    --bg: #0b1120;
    --sidebar: #0f172a;
    --surface: #111827;
    --border: rgba(148, 163, 184, 0.2);
    --text: #e2e8f0;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --green: #34d399;
    --red: #f87171;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0; width: 100%; height: 100%;
    overflow: hidden; background: var(--bg); color: var(--text);
    font-family: Inter, system-ui, -apple-system, Segoe UI, sans-serif;
  }
  .app { display: flex; width: 100%; height: 100%; }

  /* Sidebar */
  .sidebar {
    width: 270px; min-width: 220px; background: var(--sidebar);
    border-right: 1px solid var(--border); display: flex; flex-direction: column;
  }
  .sb-head {
    padding: 12px; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
  }
  .sb-head a {
    color: var(--muted); text-decoration: none; font-size: 12px;
    border: 1px solid var(--border); border-radius: 7px; padding: 3px 7px;
  }
  .sb-head a:hover { color: #fff; border-color: var(--accent); }
  .sb-title { font-weight: 800; font-size: 14px; }
  .sb-actions { padding: 10px 12px 6px; display: flex; gap: 6px; }
  .sb-search { padding: 0 12px 10px; }
  .sb-search input {
    width: 100%; background: rgba(255,255,255,0.05); color: var(--text);
    border: 1px solid var(--border); border-radius: 8px; padding: 7px 10px; font-size: 12px;
    outline: none;
  }
  .sb-search input:focus { border-color: var(--accent); }

  .note-list { flex: 1; overflow-y: auto; padding: 4px 8px 16px; }
  .folder-hdr {
    font-size: 10px; text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--muted); padding: 10px 8px 4px; font-weight: 700;
  }
  .note-item {
    padding: 8px 10px; border-radius: 9px; cursor: pointer; margin-bottom: 2px;
    display: flex; align-items: center; justify-content: space-between; gap: 6px;
    font-size: 13px; border: 1px solid transparent;
  }
  .note-item:hover { background: rgba(255,255,255,0.05); }
  .note-item.active { background: rgba(56,189,248,0.16); border-color: rgba(56,189,248,0.4); color: #fff; }
  .note-item .nm { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; flex: 1; }

  /* Main */
  .main { flex: 1; display: flex; flex-direction: column; min-width: 0; }
  .toolbar {
    padding: 10px 14px; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    background: rgba(15, 23, 42, 0.7); flex-wrap: wrap;
  }
  .title-wrap { display: flex; align-items: center; gap: 8px; flex: 1; min-width: 180px; }
  .title-input {
    background: transparent; border: 1px solid transparent; color: #fff;
    font-size: 16px; font-weight: 700; padding: 4px 8px; border-radius: 7px;
    width: 100%; max-width: 340px; outline: none;
  }
  .title-input:focus { border-color: var(--border); background: rgba(255,255,255,0.04); }
  .folder-tag {
    background: rgba(255,255,255,0.06); color: var(--muted); border: 1px solid var(--border);
    border-radius: 7px; padding: 4px 7px; font-size: 11px; max-width: 110px; outline: none;
  }
  .btn {
    background: rgba(255,255,255,0.06); color: var(--text);
    border: 1px solid var(--border); border-radius: 8px;
    padding: 5px 10px; font-size: 12px; font-weight: 600; cursor: pointer;
  }
  .btn:hover { border-color: var(--accent); background: rgba(56,189,248,0.14); }
  .btn.active { background: var(--accent); color: #0b1120; border-color: var(--accent); }
  .btn.danger:hover { border-color: var(--red); color: var(--red); background: rgba(248,113,113,0.12); }

  .workspace { flex: 1; display: flex; min-height: 0; }
  .pane { flex: 1; min-width: 0; overflow-y: auto; display: flex; flex-direction: column; }
  .pane.editor { border-right: 1px solid var(--border); }
  textarea#editor {
    flex: 1; width: 100%; height: 100%; resize: none; border: none; outline: none;
    background: var(--bg); color: #f1f5f9; padding: 20px 24px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 14px; line-height: 1.65; tab-size: 2;
  }
  .preview {
    padding: 20px 28px; line-height: 1.65; font-size: 15px; color: #e2e8f0;
    background: var(--surface);
  }
  .preview h1, .preview h2, .preview h3 { color: #f8fafc; margin: 1.1em 0 0.45em; }
  .preview h1 { font-size: 1.7em; border-bottom: 1px solid var(--border); padding-bottom: 0.25em; }
  .preview h2 { font-size: 1.35em; }
  .preview code {
    background: rgba(56,189,248,0.12); color: #7dd3fc;
    padding: 2px 5px; border-radius: 5px; font-family: ui-monospace, monospace; font-size: 0.9em;
  }
  .preview pre {
    background: #020617; border: 1px solid var(--border); border-radius: 10px;
    padding: 12px 14px; overflow-x: auto;
  }
  .preview pre code { background: none; padding: 0; color: #cbd5e1; }
  .preview blockquote {
    border-left: 3px solid var(--accent); margin: 0.8em 0; padding: 4px 14px;
    color: var(--muted); background: rgba(56,189,248,0.06); border-radius: 0 8px 8px 0;
  }
  .preview a.wikilink {
    color: var(--green); text-decoration: none; font-weight: 600;
    background: rgba(52,211,153,0.12); padding: 1px 6px; border-radius: 6px; cursor: pointer;
  }
  .preview a.wikilink:hover { background: rgba(52,211,153,0.25); }
  .preview table { border-collapse: collapse; width: 100%; margin: 0.8em 0; }
  .preview th, .preview td { border: 1px solid var(--border); padding: 6px 10px; text-align: left; }
  .preview th { background: rgba(255,255,255,0.06); }
  .preview .todo { list-style: none; margin-left: -18px; }

  .footer {
    border-top: 1px solid var(--border); padding: 6px 14px;
    background: var(--sidebar); display: flex; align-items: center; justify-content: space-between;
    font-size: 11px; color: var(--muted); gap: 10px; flex-wrap: wrap;
  }
  .backlinks { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
  .bl-chip {
    background: rgba(52,211,153,0.12); color: var(--green); border: 1px solid rgba(52,211,153,0.3);
    border-radius: 999px; padding: 2px 8px; cursor: pointer; font-size: 11px;
  }
  .bl-chip:hover { background: rgba(52,211,153,0.25); }

  .hidden { display: none !important; }
  @media (max-width: 760px) {
    .sidebar { width: 190px; min-width: 150px; }
  }
</style>
</head>
<body>
<div class="app">
  <aside class="sidebar">
    <div class="sb-head">
      <a href="/launcher">← Apps</a>
      <span class="sb-title">📓 Vault</span>
    </div>
    <div class="sb-actions">
      <button class="btn active" style="flex:1" onclick="newNote()">+ Note</button>
      <button class="btn" onclick="exportCurrent()">Export .md</button>
    </div>
    <div class="sb-search">
      <input id="search" type="text" placeholder="Search notes & content..." oninput="renderList()" />
    </div>
    <div class="note-list" id="note-list"></div>
  </aside>

  <section class="main">
    <div class="toolbar">
      <div class="title-wrap">
        <input class="title-input" id="note-title" placeholder="Untitled note" oninput="updateMeta()" />
        <input class="folder-tag" id="note-folder" placeholder="Folder" title="Folder name" oninput="updateMeta()" />
      </div>
      <div style="display:flex;gap:6px;align-items:center;">
        <button class="btn" id="mode-edit" onclick="setMode('edit')">Edit</button>
        <button class="btn active" id="mode-split" onclick="setMode('split')">Split</button>
        <button class="btn" id="mode-preview" onclick="setMode('preview')">Preview</button>
        <button class="btn danger" onclick="deleteCurrent()">Delete</button>
      </div>
    </div>

    <div class="workspace">
      <div class="pane editor" id="pane-editor">
        <textarea id="editor" placeholder="Start writing in Markdown... Use [[Note Title]] to link notes." oninput="onEdit()"></textarea>
      </div>
      <div class="pane preview" id="pane-preview"></div>
    </div>

    <div class="footer">
      <div class="backlinks" id="backlinks"></div>
      <div id="stats">0 words • Saved</div>
    </div>
  </section>
</div>

<script>
(() => {
  const LS_KEY = "jarvis_markdown_vault_v1";
  let notes = [];
  let activeId = null;
  let mode = "split";
  let saveTimer = null;

  const SEED_NOTES = [
    {
      id: "welcome",
      title: "Welcome",
      folder: "General",
      updated: Date.now(),
      body: `# Welcome to Markdown Vault\n\nThis is your local-first knowledge base inside **JARVIS OS**.\n\n## Quick Features\n- Type \`[[Project Ideas]]\` to create clickable **wikilinks** between notes\n- Check the **Backlinks** bar at the bottom to see what links here\n- Auto-saves locally and to \`data/notes_vault.json\`\n\n> Tip: Use **Split** mode while writing, or switch to **Preview** for clean reading.\n\n## Today's Checklist\n- [x] Build Mini-City and Flight Deck\n- [ ] Add notes for [[Project Ideas]]\n- [ ] Review [[Python Snippets]]`
    },
    {
      id: "ideas",
      title: "Project Ideas",
      folder: "Projects",
      updated: Date.now() - 1000,
      body: `# Project Ideas\n\nLinked from [[Welcome]].\n\n- **Focus HQ** — Kanban + Pomodoro timer\n- **Regex & Data Lab** — quick JSON/CSV/JWT inspector\n- **Snippet Library** — searchable code vault`
    },
    {
      id: "py",
      title: "Python Snippets",
      folder: "Code",
      updated: Date.now() - 2000,
      body: `# Python Snippets\n\nQuick reference for FastAPI routers:\n\n\`\`\`python\nfrom fastapi import APIRouter\nrouter = APIRouter()\n\n@router.get("/ping")\nasync def ping():\n    return {"ok": True}\n\`\`\`\n\nBack to [[Welcome]].`
    }
  ];

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function renderMarkdown(md) {
    const codeBlocks = [];
    let out = String(md || "").replace(/```([\s\S]*?)```/g, (_, code) => {
      const i = codeBlocks.push(`<pre><code>${esc(code.replace(/^\w*\n/, ""))}</code></pre>`) - 1;
      return `\u0000CODE${i}\u0000`;
    });

    out = esc(out);

    // Tables (simple pipe tables)
    out = out.replace(/((?:^\|.*\|\n?)+)/gm, (tbl) => {
      const rows = tbl.trim().split("\n").filter(r => r.trim());
      if (rows.length < 2) return tbl;
      const parseRow = r => r.replace(/^\||\|$/g, "").split("|").map(c => c.trim());
      const head = parseRow(rows[0]).map(c => `<th>${c}</th>`).join("");
      const start = rows[1].includes("---") ? 2 : 1;
      const body = rows.slice(start).map(r => `<tr>${parseRow(r).map(c => `<td>${c}</td>`).join("")}</tr>`).join("");
      return `<table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table>`;
    });

    out = out
      .replace(/^### (.*)$/gm, "<h3>$1</h3>")
      .replace(/^## (.*)$/gm, "<h2>$1</h2>")
      .replace(/^# (.*)$/gm, "<h1>$1</h1>")
      .replace(/^&gt; (.*)$/gm, "<blockquote>$1</blockquote>")
      .replace(/^- \[x\] (.*)$/gim, '<li class="todo">✅ $1</li>')
      .replace(/^- \[ \] (.*)$/gm, '<li class="todo">⬜ $1</li>')
      .replace(/^- (.*)$/gm, "<li>$1</li>")
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\*(.+?)\*/g, "<em>$1</em>")
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\[\[([^\]]+)\]\]/g, (_, t) => `<a class="wikilink" data-title="${esc(t.trim())}">[[${esc(t.trim())}]]</a>`);

    out = out.replace(/(<li[\s\S]*?<\/li>\n?)+/g, m => `<ul>${m}</ul>`);
    out = out.replace(/\n{2,}/g, "<br><br>").replace(/\n/g, "<br>");
    out = out.replace(/\u0000CODE(\d+)\u0000/g, (_, i) => codeBlocks[Number(i)]);
    return out;
  }

  function currentNote() {
    return notes.find(n => n.id === activeId) || null;
  }

  function persist(statusEl) {
    localStorage.setItem(LS_KEY, JSON.stringify(notes));
    if (statusEl) statusEl.dataset.state = "Saving...";
    clearTimeout(saveTimer);
    saveTimer = setTimeout(async () => {
      try {
        await fetch("/api/notes/vault", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ notes })
        });
      } catch (e) {}
      updateStats("Saved");
    }, 350);
  }

  function updateStats(stateText = "Saved") {
    const n = currentNote();
    const txt = n ? n.body.trim() : "";
    const words = txt ? txt.split(/\s+/).length : 0;
    document.getElementById("stats").textContent = `${words} words • ${txt.length} chars • ${stateText}`;
  }

  function renderBacklinks() {
    const el = document.getElementById("backlinks");
    const cur = currentNote();
    if (!cur) { el.innerHTML = ""; return; }
    const needle = `[[${cur.title.toLowerCase()}]]`;
    const refs = notes.filter(n => n.id !== cur.id && (n.body || "").toLowerCase().includes(needle));
    if (!refs.length) {
      el.innerHTML = `<span>Backlinks: none</span>`;
      return;
    }
    el.innerHTML = `<span>Backlinks:</span>` + refs.map(r => `<span class="bl-chip" onclick="selectNote('${r.id}')">${esc(r.title)}</span>`).join("");
  }

  function renderList() {
    const q = document.getElementById("search").value.trim().toLowerCase();
    const filtered = notes.filter(n =>
      !q || (n.title || "").toLowerCase().includes(q) || (n.body || "").toLowerCase().includes(q) || (n.folder || "").toLowerCase().includes(q)
    );
    const groups = {};
    filtered.forEach(n => {
      const f = n.folder || "General";
      (groups[f] ||= []).push(n);
    });
    const list = document.getElementById("note-list");
    list.innerHTML = Object.keys(groups).sort().map(f => {
      const items = groups[f]
        .sort((a, b) => (b.updated || 0) - (a.updated || 0))
        .map(n => `<div class="note-item ${n.id === activeId ? "active" : ""}" onclick="selectNote('${n.id}')"><span class="nm">${esc(n.title || "Untitled")}</span></div>`)
        .join("");
      return `<div class="folder-hdr">${esc(f)}</div>${items}`;
    }).join("") || `<div style="padding:12px;color:var(--muted);font-size:12px;">No matching notes.</div>`;
  }

  function renderPreview() {
    const cur = currentNote();
    const prev = document.getElementById("pane-preview");
    prev.innerHTML = cur ? renderMarkdown(cur.body) : "";
    prev.querySelectorAll("a.wikilink").forEach(a => {
      a.onclick = () => openOrCreateByTitle(a.dataset.title);
    });
  }

  function selectNote(id) {
    activeId = id;
    const n = currentNote();
    document.getElementById("note-title").value = n ? n.title : "";
    document.getElementById("note-folder").value = n ? (n.folder || "General") : "";
    document.getElementById("editor").value = n ? n.body : "";
    renderList();
    renderPreview();
    renderBacklinks();
    updateStats("Saved");
  }
  window.selectNote = selectNote;

  function openOrCreateByTitle(title) {
    const hit = notes.find(n => (n.title || "").toLowerCase() === title.toLowerCase());
    if (hit) { selectNote(hit.id); return; }
    const id = "n_" + Date.now();
    notes.unshift({ id, title, folder: "General", updated: Date.now(), body: `# ${title}\n\n` });
    persist();
    selectNote(id);
  }

  window.newNote = () => {
    const id = "n_" + Date.now();
    const folder = currentNote()?.folder || "General";
    notes.unshift({ id, title: "New Note", folder, updated: Date.now(), body: "# New Note\n\n" });
    persist();
    selectNote(id);
    const t = document.getElementById("note-title");
    t.focus(); t.select();
  };

  window.updateMeta = () => {
    const n = currentNote();
    if (!n) return;
    n.title = document.getElementById("note-title").value || "Untitled";
    n.folder = document.getElementById("note-folder").value || "General";
    n.updated = Date.now();
    renderList();
    renderBacklinks();
    updateStats("Saving...");
    persist();
  };

  window.onEdit = () => {
    const n = currentNote();
    if (!n) return;
    n.body = document.getElementById("editor").value;
    n.updated = Date.now();
    renderPreview();
    renderBacklinks();
    updateStats("Saving...");
    persist();
  };

  window.deleteCurrent = () => {
    const n = currentNote();
    if (!n) return;
    if (!confirm(`Delete "${n.title}"?`)) return;
    notes = notes.filter(x => x.id !== n.id);
    if (!notes.length) notes = [...SEED_NOTES];
    persist();
    selectNote(notes[0].id);
  };

  window.exportCurrent = () => {
    const n = currentNote();
    if (!n) return;
    const blob = new Blob([n.body], { type: "text/markdown;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = (n.title.replace(/[^\w\-]+/g, "_") || "note") + ".md";
    a.click();
    URL.revokeObjectURL(a.href);
  };

  window.setMode = (m) => {
    mode = m;
    ["edit", "split", "preview"].forEach(k => document.getElementById("mode-" + k).classList.toggle("active", k === m));
    document.getElementById("pane-editor").classList.toggle("hidden", m === "preview");
    document.getElementById("pane-preview").classList.toggle("hidden", m === "edit");
  };

  async function init() {
    try {
      const r = await fetch("/api/notes/vault");
      if (r.ok) {
        const d = await r.json();
        if (d.ok && Array.isArray(d.notes) && d.notes.length) notes = d.notes;
      }
    } catch (e) {}
    if (!notes.length) {
      const raw = localStorage.getItem(LS_KEY);
      if (raw) { try { notes = JSON.parse(raw); } catch (e) {} }
    }
    if (!notes.length) notes = [...SEED_NOTES];
    selectNote(notes[0].id);
  }
  init();
})();
</script>
</body>
</html>
"""


@router.get("/notes", response_class=HTMLResponse)
async def notes_home():
    return HTMLResponse(NOTES_HTML)
