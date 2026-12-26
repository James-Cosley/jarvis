from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from pathlib import Path
import json
import os

router = APIRouter()

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = REPO_ROOT / "data" / "code_studio.json"
IGNORE_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", "backups", ".pytest_cache"}
MAX_FILE_BYTES = 2 * 1024 * 1024  # 2 MB safety cap


def _safe_path(rel_path: str) -> Path:
    """Resolve rel_path strictly inside REPO_ROOT to prevent path traversal."""
    cleaned = rel_path.lstrip("/\\").replace("\\", "/")
    target = (REPO_ROOT / cleaned).resolve()
    if target != REPO_ROOT and REPO_ROOT not in target.parents:
        raise HTTPException(status_code=403, detail="Access outside workspace root is blocked.")
    return target


def _build_tree(root: Path, rel_base: Path, max_depth: int = 4, depth: int = 0):
    items = []
    if depth >= max_depth or not root.exists():
        return items
    try:
        entries = sorted(root.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
    except PermissionError:
        return items
    for entry in entries:
        if entry.name in IGNORE_DIRS or entry.name.startswith(".env"):
            continue
        rel = str(entry.relative_to(rel_base)).replace("\\", "/")
        if entry.is_dir():
            items.append({
                "name": entry.name,
                "path": rel,
                "type": "dir",
                "children": _build_tree(entry, rel_base, max_depth, depth + 1),
            })
        else:
            items.append({
                "name": entry.name,
                "path": rel,
                "type": "file",
                "size": entry.stat().st_size,
            })
    return items


class WriteFilePayload(BaseModel):
    path: str
    content: str


class StudioStatePayload(BaseModel):
    files: dict


# --- Server-Side Workspace API ---
@router.get("/api/code/fs/tree")
async def fs_tree():
    return {"ok": True, "root": REPO_ROOT.name, "tree": _build_tree(REPO_ROOT, REPO_ROOT)}


@router.get("/api/code/fs/read")
async def fs_read(path: str = Query(..., min_length=1)):
    target = _safe_path(path)
    if not target.exists() or not target.is_file():
        raise HTTPException(status_code=404, detail="File not found.")
    if target.stat().st_size > MAX_FILE_BYTES:
        raise HTTPException(status_code=413, detail="File exceeds 2 MB limit.")
    try:
        content = target.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=415, detail="Binary files cannot be opened in text editor.")
    return {"ok": True, "path": path, "content": content}


@router.post("/api/code/fs/write")
async def fs_write(payload: WriteFilePayload):
    target = _safe_path(payload.path)
    if any(part in IGNORE_DIRS for part in target.parts):
        raise HTTPException(status_code=403, detail="Cannot write into ignored system directory.")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload.content, encoding="utf-8")
    return {"ok": True, "path": payload.path, "bytes": len(payload.content.encode("utf-8"))}


# --- Saved Scratchpad State (data/code_studio.json) ---
@router.get("/api/code/state")
async def get_studio_state():
    if DATA_FILE.exists():
        try:
            return {"ok": True, "files": json.loads(DATA_FILE.read_text(encoding="utf-8"))}
        except Exception:
            pass
    return {"ok": True, "files": {}}


@router.post("/api/code/state")
async def save_studio_state(payload: StudioStatePayload):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(json.dumps(payload.files, indent=2), encoding="utf-8")
    return {"ok": True}


# --- Code Studio UI ---
HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>JARVIS Code Studio</title>
<style>
  :root {
    --bg: #1e1e1e; --side: #252526; --bar: #333333; --border: #3c3c3c;
    --text: #d4d4d4; --muted: #9da5b4; --accent: #007acc; --hover: #2a2d2e;
    --active: #37373d; --green: #22c55e; --warn: #f59e0b;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; height: 100vh; display: flex; flex-direction: column;
    background: var(--bg); color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    overflow: hidden;
  }
  header {
    height: 44px; background: var(--bar); border-bottom: 1px solid var(--border);
    display: flex; align-items: center; gap: 8px; padding: 0 12px; flex-wrap: nowrap; overflow-x: auto;
  }
  header .brand { font-weight: 700; color: #fff; margin-right: 8px; white-space: nowrap; }
  button, select, input {
    background: #3c3c3c; color: #fff; border: 1px solid #555; border-radius: 4px;
    padding: 4px 10px; font-size: 12px; cursor: pointer; white-space: nowrap;
  }
  input[type="text"], input[type="password"] { cursor: text; background: #1e1e1e; }
  button:hover { background: #4a4a4a; }
  button.primary { background: var(--accent); border-color: var(--accent); }
  button.primary:hover { background: #1f8ad2; }
  button.save { background: #15803d; border-color: #16a34a; }
  .spacer { flex: 1; }
  main { flex: 1; display: flex; min-height: 0; }
  aside {
    width: 260px; min-width: 180px; background: var(--side); border-right: 1px solid var(--border);
    display: flex; flex-direction: column; overflow: hidden;
  }
  .mode-tabs { display: flex; border-bottom: 1px solid var(--border); }
  .mode-tabs button {
    flex: 1; border: none; border-radius: 0; background: transparent; padding: 8px 4px;
    color: var(--muted); border-bottom: 2px solid transparent;
  }
  .mode-tabs button.active { color: #fff; border-bottom-color: var(--accent); background: #2d2d2d; }
  #tree { flex: 1; overflow-y: auto; padding: 6px 0; font-size: 13px; }
  .tree-item {
    padding: 4px 10px; cursor: pointer; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    user-select: none;
  }
  .tree-item:hover { background: var(--hover); }
  .tree-item.active { background: var(--active); color: #fff; }
  .gh-box { padding: 8px; border-bottom: 1px solid var(--border); display: none; flex-direction: column; gap: 6px; }
  .gh-box.show { display: flex; }
  .editor-wrap { flex: 1; display: flex; flex-direction: column; min-width: 0; }
  .tab-bar {
    height: 32px; background: #2d2d2d; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; padding: 0 10px; font-size: 12px; gap: 10px;
  }
  .tab-bar .path { color: #fff; font-weight: 500; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .tab-bar .badge { font-size: 10px; padding: 2px 6px; border-radius: 10px; background: #3c3c3c; color: #9cdcfe; }
  .panes { flex: 1; display: flex; min-height: 0; }
  textarea#editor {
    flex: 1; background: var(--bg); color: var(--text); border: none; outline: none;
    padding: 12px; font-family: "Cascadia Code", "Fira Code", Consolas, monospace;
    font-size: 13px; line-height: 1.5; resize: none; tab-size: 4;
  }
  iframe#preview {
    width: 42%; border: none; border-left: 1px solid var(--border); background: #fff; display: none;
  }
  iframe#preview.show { display: block; }
  footer {
    height: 24px; background: var(--accent); color: #fff; font-size: 11px;
    display: flex; align-items: center; padding: 0 10px; gap: 16px;
  }
</style>
</head>
<body>
<header>
  <span class="brand">JARVIS Code Studio</span>
  <button onclick="location.href='/launcher'">← Launcher</button>
  <button class="primary" onclick="openLocalFolder()">Open Local Folder</button>
  <button onclick="loadServerWorkspace()">Repo Files</button>
  <button onclick="toggleGitHubPanel()">GitHub</button>
  <span class="spacer"></span>
  <button class="save" onclick="saveActiveFile()">Save (Ctrl+S)</button>
  <button onclick="togglePreview()">Preview HTML</button>
  <button onclick="newFile()">+ New</button>
</header>

<main>
  <aside>
    <div class="mode-tabs">
      <button id="tab-workspace" class="active" onclick="switchMode('workspace')">Workspace</button>
      <button id="tab-github" onclick="switchMode('github')">GitHub</button>
      <button id="tab-scratch" onclick="switchMode('scratch')">Scratch</button>
    </div>
    <div id="gh-box" class="gh-box">
      <input id="gh-repo" type="text" placeholder="owner/repo" value="James-Cosley/jarvis" />
      <input id="gh-branch" type="text" placeholder="branch" value="main" />
      <input id="gh-token" type="password" placeholder="GitHub Token (for commit/push)" />
      <button class="primary" onclick="loadGitHubTree()">Load Repo</button>
    </div>
    <div id="tree"></div>
  </aside>

  <section class="editor-wrap">
    <div class="tab-bar">
      <span id="active-path" class="path">No file open</span>
      <span id="active-source" class="badge">idle</span>
      <span class="spacer"></span>
      <input id="commit-msg" type="text" placeholder="Commit message (GitHub)" style="width:200px;display:none;" />
    </div>
    <div class="panes">
      <textarea id="editor" spellcheck="false" placeholder="Open a local folder, browse Repo Files, or load GitHub to start editing..."></textarea>
      <iframe id="preview" sandbox="allow-scripts allow-forms allow-modals"></iframe>
    </div>
  </section>
</main>

<footer>
  <span id="status">Ready</span>
  <span class="spacer"></span>
  <span id="cursor-info">Ln 1, Col 1</span>
</footer>

<script>
let mode = "workspace";
let activeFile = null; // { path, source: 'local'|'server'|'github'|'scratch', handle?, sha? }
let localDirHandle = null;
let scratchFiles = {};

const treeEl = document.getElementById("tree");
const editorEl = document.getElementById("editor");
const statusEl = document.getElementById("status");
const activePathEl = document.getElementById("active-path");
const activeSourceEl = document.getElementById("active-source");
const commitMsgEl = document.getElementById("commit-msg");
const previewEl = document.getElementById("preview");

// Restore GitHub token from browser localStorage
const savedToken = localStorage.getItem("jarvis_code_gh_token") || "";
document.getElementById("gh-token").value = savedToken;
document.getElementById("gh-token").addEventListener("input", e => {
  localStorage.setItem("jarvis_code_gh_token", e.target.value.trim());
});

function setStatus(msg) { statusEl.textContent = msg; }

function switchMode(next) {
  mode = next;
  document.querySelectorAll(".mode-tabs button").forEach(b => b.classList.remove("active"));
  document.getElementById("tab-" + next).classList.add("active");
  document.getElementById("gh-box").classList.toggle("show", next === "github");
  commitMsgEl.style.display = next === "github" ? "inline-block" : "none";
  if (next === "workspace") loadServerWorkspace();
  if (next === "scratch") loadScratch();
}

function toggleGitHubPanel() { switchMode("github"); }

function setActive(path, source, content, extra = {}) {
  activeFile = { path, source, ...extra };
  activePathEl.textContent = path;
  activeSourceEl.textContent = source;
  editorEl.value = content;
  commitMsgEl.style.display = source === "github" ? "inline-block" : "none";
  if (previewEl.classList.contains("show")) updatePreview();
  setStatus(`Opened ${path} (${source})`);
}

// 1. Local Folder Picker (File System Access API)
async function openLocalFolder() {
  if (!window.showDirectoryPicker) {
    alert("Local Folder Picker requires Chrome, Edge, or Brave.");
    return;
  }
  try {
    localDirHandle = await window.showDirectoryPicker({ mode: "readwrite" });
    switchMode("workspace");
    treeEl.innerHTML = "";
    await renderLocalDir(localDirHandle, "", 0);
    setStatus(`Connected to local folder: ${localDirHandle.name}`);
  } catch (e) {
    if (e.name !== "AbortError") setStatus("Folder open canceled: " + e.message);
  }
}

async function renderLocalDir(dirHandle, prefix, depth) {
  const skip = new Set([".git", ".venv", "venv", "__pycache__", "node_modules"]);
  for await (const [name, handle] of dirHandle.entries()) {
    if (skip.has(name)) continue;
    const rel = prefix ? `${prefix}/${name}` : name;
    const div = document.createElement("div");
    div.className = "tree-item";
    div.style.paddingLeft = (10 + depth * 14) + "px";
    div.textContent = (handle.kind === "directory" ? "📁 " : "📄 ") + name;
    treeEl.appendChild(div);
    if (handle.kind === "directory") {
      div.onclick = () => {
        const next = div.nextElementSibling;
        if (!div.dataset.loaded) {
          div.dataset.loaded = "1";
          renderLocalDir(handle, rel, depth + 1);
        }
      };
    } else {
      div.onclick = async () => {
        const file = await handle.getFile();
        const text = await file.text();
        setActive(rel, "local", text, { handle });
      };
    }
  }
}

// 2. Server-Side Workspace API
async function loadServerWorkspace() {
  try {
    setStatus("Loading workspace files...");
    const res = await fetch("/api/code/fs/tree");
    const data = await res.json();
    if (!data.ok) throw new Error(data.detail || "Failed");
    treeEl.innerHTML = "";
    renderServerNodes(data.tree, 0);
    setStatus(`Loaded repo workspace: ${data.root}`);
  } catch (e) {
    setStatus("Workspace load error: " + e.message);
  }
}

function renderServerNodes(nodes, depth) {
  nodes.forEach(node => {
    const div = document.createElement("div");
    div.className = "tree-item";
    div.style.paddingLeft = (10 + depth * 14) + "px";
    div.textContent = (node.type === "dir" ? "📁 " : "📄 ") + node.name;
    treeEl.appendChild(div);
    if (node.type === "file") {
      div.onclick = async () => {
        const res = await fetch("/api/code/fs/read?path=" + encodeURIComponent(node.path));
        const data = await res.json();
        if (!data.ok) { setStatus(data.detail || "Read error"); return; }
        setActive(node.path, "server", data.content);
      };
    } else if (node.children && node.children.length) {
      const box = document.createElement("div");
      box.style.display = depth < 1 ? "block" : "none";
      treeEl.appendChild(box);
      const prevParent = treeEl;
      div.onclick = () => { box.style.display = box.style.display === "none" ? "block" : "none"; };
      const frag = document.createDocumentFragment();
      function appendInto(list, d, target) {
        list.forEach(c => {
          const item = document.createElement("div");
          item.className = "tree-item";
          item.style.paddingLeft = (10 + d * 14) + "px";
          item.textContent = (c.type === "dir" ? "📁 " : "📄 ") + c.name;
          target.appendChild(item);
          if (c.type === "file") {
            item.onclick = async () => {
              const r = await fetch("/api/code/fs/read?path=" + encodeURIComponent(c.path));
              const dt = await r.json();
              if (dt.ok) setActive(c.path, "server", dt.content);
            };
          } else if (c.children) {
            const sub = document.createElement("div");
            sub.style.display = "none";
            target.appendChild(sub);
            item.onclick = () => { sub.style.display = sub.style.display === "none" ? "block" : "none"; };
            appendInto(c.children, d + 1, sub);
          }
        });
      }
      appendInto(node.children, depth + 1, box);
    }
  });
}

// 3. Direct GitHub Browse & Commit/Push
async function loadGitHubTree() {
  const repo = document.getElementById("gh-repo").value.trim();
  const branch = document.getElementById("gh-branch").value.trim() || "main";
  const token = document.getElementById("gh-token").value.trim();
  const headers = token ? { Authorization: `token ${token}` } : {};
  setStatus(`Fetching ${repo}@${branch}...`);
  try {
    const res = await fetch(`https://api.github.com/repos/${repo}/git/trees/${branch}?recursive=1`, { headers });
    const data = await res.json();
    if (!res.ok) throw new Error(data.message || "GitHub API error");
    treeEl.innerHTML = "";
    (data.tree || []).filter(i => i.type === "blob").slice(0, 300).forEach(item => {
      const div = document.createElement("div");
      div.className = "tree-item";
      div.textContent = "📄 " + item.path;
      div.onclick = async () => {
        const fr = await fetch(`https://api.github.com/repos/${repo}/contents/${item.path}?ref=${branch}`, { headers });
        const fd = await fr.json();
        if (!fr.ok) { setStatus(fd.message || "Read failed"); return; }
        const content = decodeURIComponent(escape(atob((fd.content || "").replace(/\n/g, ""))));
        setActive(item.path, "github", content, { sha: fd.sha, repo, branch });
      };
      treeEl.appendChild(div);
    });
    setStatus(`Loaded GitHub repo ${repo}`);
  } catch (e) {
    setStatus("GitHub error: " + e.message);
  }
}

// 4. Scratchpad (localStorage + data/code_studio.json)
async function loadScratch() {
  try {
    const res = await fetch("/api/code/state");
    const data = await res.json();
    scratchFiles = data.files || {};
  } catch (e) {
    scratchFiles = JSON.parse(localStorage.getItem("jarvis_code_scratch") || "{}");
  }
  treeEl.innerHTML = "";
  Object.keys(scratchFiles).forEach(name => {
    const div = document.createElement("div");
    div.className = "tree-item";
    div.textContent = "📝 " + name;
    div.onclick = () => setActive(name, "scratch", scratchFiles[name]);
    treeEl.appendChild(div);
  });
}

function newFile() {
  const name = prompt("New scratch file name (e.g. demo.html):", "demo.html");
  if (!name) return;
  scratchFiles[name] = "";
  switchMode("scratch");
  setActive(name, "scratch", "");
}

// Unified Save (Local / Server / GitHub / Scratch)
async function saveActiveFile() {
  if (!activeFile) { setStatus("No file open to save."); return; }
  const content = editorEl.value;

  if (activeFile.source === "local" && activeFile.handle) {
    const writable = await activeFile.handle.createWritable();
    await writable.write(content);
    await writable.close();
    setStatus(`Saved to local disk: ${activeFile.path}`);
    return;
  }

  if (activeFile.source === "server") {
    const res = await fetch("/api/code/fs/write", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: activeFile.path, content })
    });
    const data = await res.json();
    setStatus(data.ok ? `Saved to server workspace: ${activeFile.path}` : (data.detail || "Save failed"));
    return;
  }

  if (activeFile.source === "github") {
    const token = document.getElementById("gh-token").value.trim();
    if (!token) { alert("Enter your GitHub Personal Access Token in the GitHub panel to commit & push."); return; }
    const msg = commitMsgEl.value.trim() || `Update ${activeFile.path} via JARVIS Code Studio`;
    const b64 = btoa(unescape(encodeURIComponent(content)));
    const res = await fetch(`https://api.github.com/repos/${activeFile.repo}/contents/${activeFile.path}`, {
      method: "PUT",
      headers: {
        Authorization: `token ${token}`,
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message: msg, content: b64, sha: activeFile.sha, branch: activeFile.branch })
    });
    const data = await res.json();
    if (res.ok && data.content) {
      activeFile.sha = data.content.sha;
      setStatus(`Committed & pushed ${activeFile.path} to ${activeFile.branch}`);
    } else {
      setStatus("GitHub push error: " + (data.message || "Failed"));
    }
    return;
  }

  // Scratch fallback
  scratchFiles[activeFile.path] = content;
  localStorage.setItem("jarvis_code_scratch", JSON.stringify(scratchFiles));
  await fetch("/api/code/state", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ files: scratchFiles })
  });
  setStatus(`Saved scratch file: ${activeFile.path}`);
}

function togglePreview() {
  previewEl.classList.toggle("show");
  if (previewEl.classList.contains("show")) updatePreview();
}

function updatePreview() {
  previewEl.srcdoc = editorEl.value;
}

editorEl.addEventListener("input", () => {
  if (previewEl.classList.contains("show")) updatePreview();
});

document.addEventListener("keydown", e => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
    e.preventDefault();
    saveActiveFile();
  }
});

// Boot directly into the server workspace tree
loadServerWorkspace();
</script>
</body>
</html>
"""


@router.get("/code", response_class=HTMLResponse)
async def code_studio_page():
    return HTML_PAGE
