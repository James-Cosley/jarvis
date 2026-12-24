from __future__ import annotations

import html
import ipaddress
import json
import re
import socket
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse, JSONResponse, Response
from pydantic import BaseModel, Field

router = APIRouter(tags=["JARVIS Mega OS"])

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
STORE_FILE = DATA_DIR / "mega_workspace.json"

DEFAULT_STORE: Dict[str, Any] = {
    "meta": {"version": "1.0.0", "updated_at": 0},
    "settings": {
        "theme": "obsidian",
        "accent": "#0a84ff",
        "wallpaper": "aurora",
        "dock_size": 52,
        "blur": 22,
        "compact": False,
        "proxy_default": True,
    },
    "bookmarks": [
        {"id": "bm-cahs", "title": "CAHS News", "url": "https://cahsnews.com", "folder": "News"},
        {"id": "bm-wiki", "title": "Wikipedia", "url": "https://en.wikipedia.org", "folder": "Reference"},
        {"id": "bm-mdn", "title": "MDN Web Docs", "url": "https://developer.mozilla.org", "folder": "Dev"},
        {"id": "bm-arch", "title": "Internet Archive", "url": "https://archive.org", "folder": "Reference"},
    ],
    "notes": [
        {
            "id": "note-welcome",
            "title": "Welcome to JARVIS Mega OS",
            "body": "Use the Dock below or press Alt+M for Overview to launch Browser, IDE, Studio, and Notes.",
            "tags": ["welcome", "os"],
            "updated_at": 0,
        }
    ],
    "sessions": {},
    "history": [],
    "snippets": [],
    "plugins": [
        {"id": "wm", "name": "Window Manager", "enabled": True, "script": "/static/mega/wm.js"},
        {"id": "browser", "name": "Mega Browser", "enabled": True, "script": "/static/mega/browser.js"},
        {"id": "ide", "name": "Mini IDE", "enabled": True, "script": "/static/mega/ide.js"},
        {"id": "studio", "name": "DAW & Pixel Studio", "enabled": True, "script": "/static/mega/studio.js"},
    ],
}


def _load_store() -> Dict[str, Any]:
    if not STORE_FILE.exists():
        data = json.loads(json.dumps(DEFAULT_STORE))
        data["meta"]["updated_at"] = int(time.time())
        _save_store(data)
        return data
    try:
        raw = json.loads(STORE_FILE.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("Corrupt store root")
        for k, v in DEFAULT_STORE.items():
            raw.setdefault(k, json.loads(json.dumps(v)))
        return raw
    except Exception:
        return json.loads(json.dumps(DEFAULT_STORE))


def _save_store(data: Dict[str, Any]) -> None:
    data.setdefault("meta", {})["updated_at"] = int(time.time())
    tmp = STORE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    tmp.replace(STORE_FILE)


def _validate_public_url(raw_url: str) -> urllib.parse.ParseResult:
    url = (raw_url or "").strip()
    if not url.startswith(("http://", "https://")):
        raise HTTPException(status_code=400, detail="URL must start with http:// or https://")
    parsed = urllib.parse.urlparse(url)
    host = (parsed.hostname or "").strip().lower()
    if not host or host in ("localhost", "127.0.0.1", "0.0.0.0", "::1"):
        raise HTTPException(status_code=403, detail="Blocked local hostname")
    try:
        infos = socket.getaddrinfo(host, None)
        for info in infos:
            ip = ipaddress.ip_address(info[4][0])
            if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
                raise HTTPException(status_code=403, detail="Blocked non-public IP address")
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=400, detail="Could not resolve hostname")
    return parsed


def _fetch_url(raw_url: str, timeout: int = 10, max_bytes: int = 2_500_000) -> tuple[bytes, str]:
    import shutil, subprocess
    from urllib.parse import urlparse

    parsed = urlparse(raw_url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"Unsupported URL scheme: {parsed.scheme}")

    ua = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
    headers = {
        "User-Agent": ua,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }
    req = urllib.request.Request(raw_url, headers=headers)

    # 1. Standard verified SSL context
    last_exc = None
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ctype = resp.headers.get("Content-Type", "text/html; charset=utf-8")
            return resp.read(max_bytes), ctype
    except urllib.error.URLError as exc:
        last_exc = exc
        if "SSLV3_ALERT_HANDSHAKE_FAILURE" not in str(exc) and "SSL" not in str(exc):
            raise

    # 2. Broader TLS cipher compatibility (with certifi CA bundle if installed)
    ctx_kwargs = {}
    try:
        import certifi
        ctx_kwargs["cafile"] = certifi.where()
    except ImportError:
        pass

    for ciphers in ("DEFAULT@SECLEVEL=1", "ALL:@SECLEVEL=1"):
        try:
            ctx = ssl.create_default_context(**ctx_kwargs)
            try:
                ctx.set_ciphers(ciphers)
            except ssl.SSLError:
                pass
            ctx.minimum_version = ssl.TLSVersion.TLSv1_2
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                ctype = resp.headers.get("Content-Type", "text/html; charset=utf-8")
                return resp.read(max_bytes), ctype
        except urllib.error.URLError as exc:
            last_exc = exc

    # 3. Fallback to system curl (different TLS stack than Python urllib)
    curl_bin = shutil.which("curl")
    if curl_bin:
        try:
            proc = subprocess.run(
                [
                    curl_bin, "-sSL", "--max-time", str(timeout),
                    "--max-filesize", str(max_bytes),
                    "-A", ua,
                    "-H", f"Accept: {headers['Accept']}",
                    "-H", f"Accept-Language: {headers['Accept-Language']}",
                    "-w", "\n__CTYPE__:%{content_type}",
                    "--", raw_url,
                ],
                capture_output=True,
                timeout=timeout + 3,
                check=False,
            )
            if proc.returncode == 0 and proc.stdout:
                data = proc.stdout
                marker = b"\n__CTYPE__:"
                ctype = "text/html; charset=utf-8"
                if marker in data:
                    body, ct_bytes = data.rsplit(marker, 1)
                    ctype = ct_bytes.decode("utf-8", errors="ignore").strip() or ctype
                else:
                    body = data
                return body[:max_bytes], ctype
        except Exception as exc:
            last_exc = exc

    raise last_exc



class BookmarkIn(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    url: str = Field(..., min_length=1, max_length=2000)
    folder: str = Field(default="General", max_length=40)


class NoteIn(BaseModel):
    id: Optional[str] = None
    title: str = Field(..., min_length=1, max_length=140)
    body: str = Field(default="", max_length=100_000)
    tags: List[str] = Field(default_factory=list)


class SessionIn(BaseModel):
    name: str = Field(..., min_length=1, max_length=60)
    tabs: List[Dict[str, Any]] = Field(default_factory=list)


class SettingsPatch(BaseModel):
    theme: Optional[str] = None
    accent: Optional[str] = None
    wallpaper: Optional[str] = None
    dock_size: Optional[int] = None
    blur: Optional[int] = None
    compact: Optional[bool] = None
    proxy_default: Optional[bool] = None


class SnippetIn(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    language: str = Field(default="html", max_length=24)
    code: str = Field(default="", max_length=200_000)


@router.get("/api/mega/health")
async def mega_health() -> JSONResponse:
    store = _load_store()
    return JSONResponse({
        "ok": True,
        "version": store["meta"]["version"],
        "updated_at": store["meta"]["updated_at"],
        "counts": {
            "bookmarks": len(store["bookmarks"]),
            "notes": len(store["notes"]),
            "sessions": len(store["sessions"]),
            "history": len(store["history"]),
            "snippets": len(store["snippets"]),
            "plugins": len(store["plugins"]),
        },
    })


@router.get("/api/mega/bootstrap")
async def mega_bootstrap() -> JSONResponse:
    return JSONResponse(_load_store())


@router.patch("/api/mega/settings")
async def mega_update_settings(patch: SettingsPatch) -> JSONResponse:
    store = _load_store()
    store["settings"].update({k: v for k, v in patch.model_dump().items() if v is not None})
    _save_store(store)
    return JSONResponse({"ok": True, "settings": store["settings"]})


@router.get("/api/mega/plugins")
async def mega_list_plugins() -> JSONResponse:
    return JSONResponse({"plugins": _load_store()["plugins"]})


@router.post("/api/mega/plugins/{plugin_id}/toggle")
async def mega_toggle_plugin(plugin_id: str) -> JSONResponse:
    store = _load_store()
    for pl in store["plugins"]:
        if pl["id"] == plugin_id:
            pl["enabled"] = not pl.get("enabled", True)
            _save_store(store)
            return JSONResponse({"ok": True, "plugin": pl})
    raise HTTPException(status_code=404, detail="Plugin not found")


@router.get("/api/mega/bookmarks")
async def mega_get_bookmarks(folder: str = "") -> JSONResponse:
    items = _load_store()["bookmarks"]
    if folder:
        items = [b for b in items if b.get("folder", "").lower() == folder.lower()]
    return JSONResponse({"bookmarks": items})


@router.post("/api/mega/bookmarks")
async def mega_add_bookmark(bm: BookmarkIn) -> JSONResponse:
    store = _load_store()
    new_item = {
        "id": f"bm-{int(time.time() * 1000)}",
        "title": bm.title.strip(),
        "url": bm.url.strip(),
        "folder": bm.folder.strip() or "General",
    }
    store["bookmarks"].insert(0, new_item)
    _save_store(store)
    return JSONResponse({"ok": True, "bookmark": new_item})


@router.delete("/api/mega/bookmarks/{bm_id}")
async def mega_delete_bookmark(bm_id: str) -> JSONResponse:
    store = _load_store()
    before = len(store["bookmarks"])
    store["bookmarks"] = [b for b in store["bookmarks"] if b.get("id") != bm_id]
    if len(store["bookmarks"]) == before:
        raise HTTPException(status_code=404, detail="Bookmark not found")
    _save_store(store)
    return JSONResponse({"ok": True})


@router.get("/api/mega/notes")
async def mega_get_notes(q: str = "") -> JSONResponse:
    notes = _load_store()["notes"]
    if q.strip():
        ql = q.strip().lower()
        notes = [
            n for n in notes
            if ql in n.get("title", "").lower()
            or ql in n.get("body", "").lower()
            or any(ql in t.lower() for t in n.get("tags", []))
        ]
    return JSONResponse({"notes": notes})


@router.post("/api/mega/notes")
async def mega_upsert_note(note: NoteIn) -> JSONResponse:
    store = _load_store()
    now = int(time.time())
    if note.id:
        for n in store["notes"]:
            if n["id"] == note.id:
                n["title"] = note.title.strip()
                n["body"] = note.body
                n["tags"] = note.tags
                n["updated_at"] = now
                _save_store(store)
                return JSONResponse({"ok": True, "note": n})
    new_note = {
        "id": note.id or f"note-{int(time.time() * 1000)}",
        "title": note.title.strip(),
        "body": note.body,
        "tags": note.tags,
        "updated_at": now,
    }
    store["notes"].insert(0, new_note)
    _save_store(store)
    return JSONResponse({"ok": True, "note": new_note})


@router.delete("/api/mega/notes/{note_id}")
async def mega_delete_note(note_id: str) -> JSONResponse:
    store = _load_store()
    store["notes"] = [n for n in store["notes"] if n.get("id") != note_id]
    _save_store(store)
    return JSONResponse({"ok": True})


@router.get("/api/mega/sessions")
async def mega_get_sessions() -> JSONResponse:
    return JSONResponse({"sessions": _load_store()["sessions"]})


@router.post("/api/mega/sessions")
async def mega_save_session(sess: SessionIn) -> JSONResponse:
    store = _load_store()
    store["sessions"][sess.name.strip()] = {"tabs": sess.tabs, "saved_at": int(time.time())}
    _save_store(store)
    return JSONResponse({"ok": True, "name": sess.name.strip()})


@router.delete("/api/mega/sessions/{name}")
async def mega_delete_session(name: str) -> JSONResponse:
    store = _load_store()
    store["sessions"].pop(name, None)
    _save_store(store)
    return JSONResponse({"ok": True})


@router.get("/api/mega/snippets")
async def mega_get_snippets() -> JSONResponse:
    return JSONResponse({"snippets": _load_store()["snippets"]})


@router.post("/api/mega/snippets")
async def mega_add_snippet(snip: SnippetIn) -> JSONResponse:
    store = _load_store()
    item = {
        "id": f"sn-{int(time.time() * 1000)}",
        "title": snip.title.strip(),
        "language": snip.language.strip().lower(),
        "code": snip.code,
        "created_at": int(time.time()),
    }
    store["snippets"].insert(0, item)
    _save_store(store)
    return JSONResponse({"ok": True, "snippet": item})


@router.get("/api/mega/proxy")
async def mega_proxy(url: str = Query("")):
    parsed = _validate_public_url(url)
    try:
        body, ctype = _fetch_url(url)
    except Exception as exc:
        return HTMLResponse(
            f"<div style='font-family:sans-serif;padding:24px;background:#14151a;color:#fff;'>"
            f"<h3>Could not fetch page</h3><p>{html.escape(str(exc))}</p>"
            f"<p><a style='color:#8ab4f8' href='{html.escape(url)}' target='_blank' rel='noopener'>Open directly</a></p></div>",
            status_code=502,
        )
    if "text/html" in ctype.lower():
        doc = body.decode("utf-8", errors="replace")
        base = f"{parsed.scheme}://{parsed.netloc}/"
        inject = f'<base href="{base}">'
        if re.search(r"<head[^>]*>", doc, re.I):
            doc = re.sub(r"(<head[^>]*>)", r"\1" + inject, doc, count=1, flags=re.I)
        else:
            doc = inject + doc
        doc = re.sub(
            r'<meta[^>]+http-equiv=["\']?(?:Content-Security-Policy|X-Frame-Options)["\']?[^>]*>',
            "",
            doc,
            flags=re.I,
        )
        return HTMLResponse(content=doc, headers={"X-Frame-Options": "SAMEORIGIN"})
    return Response(content=body, media_type=ctype.split(";")[0])


@router.get("/api/mega/reader")
async def mega_reader(url: str = Query("")):
    parsed = _validate_public_url(url)
    try:
        body, _ = _fetch_url(url)
    except Exception as exc:
        return HTMLResponse(f"<h3>Reader failed</h3><p>{html.escape(str(exc))}</p>", status_code=502)
    doc = body.decode("utf-8", errors="replace")
    tm = re.search(r"<title[^>]*>(.*?)</title>", doc, re.S | re.I)
    title = html.unescape(re.sub(r"<[^>]+>", "", tm.group(1))).strip() if tm else (parsed.hostname or url)
    clean = re.sub(
        r"<(script|style|noscript|svg|nav|footer|aside|form|iframe)[^>]*>.*?</\1>",
        " ",
        doc,
        flags=re.S | re.I,
    )
    am = re.search(r"<(article|main)[^>]*>(.*?)</\1>", clean, re.S | re.I)
    chunk = am.group(2) if am else clean
    blocks = re.findall(r"<(h1|h2|h3|p|li|blockquote)[^>]*>(.*?)</\1>", chunk, re.S | re.I)
    rendered = []
    for tag, inner in blocks:
        txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", inner))).strip()
        if tag.lower() == "p" and len(txt) < 25:
            continue
        if txt:
            rendered.append(f"<{tag.lower()}>{html.escape(txt)}</{tag.lower()}>")
    content = "\n".join(rendered[:140]) or "<p>No readable article text detected.</p>"
    page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
  body{{margin:0;padding:28px 18px 90px;background:#14151a;color:#e8eaed;font-family:Georgia,serif;line-height:1.72;font-size:18px}}
  .wrap{{max-width:680px;margin:0 auto}}
  h1,h2,h3{{font-family:-apple-system,sans-serif;line-height:1.25}}
  blockquote{{border-left:3px solid #0a84ff;padding-left:14px;opacity:.85}}
  a{{color:#8ab4f8}}
</style></head><body><div class="wrap">
  <div style="font-family:-apple-system,sans-serif;font-size:12px;opacity:.6;margin-bottom:10px;">
    <a href="/api/mega/proxy?url={urllib.parse.quote(url, safe='')}">Normal View</a> • {html.escape(url)}
  </div>
  <h1>{html.escape(title)}</h1>
  {content}
</div></body></html>"""
    return HTMLResponse(page)


@router.get("/mega")
async def mega_os_shell() -> HTMLResponse:
    return HTMLResponse(
        r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
  <title>JARVIS Mega OS</title>
  <link rel="stylesheet" href="/static/mega/wm.css">
  <style>
    *{box-sizing:border-box;margin:0;padding:0}
    html,body{height:100%;overflow:hidden;background:radial-gradient(circle at 18% 12%,#162a4a 0%,#080b12 58%,#000 100%);color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display",sans-serif}
    #mega-desktop{position:fixed;inset:0;overflow:hidden}
    #mega-topbar{position:fixed;top:0;left:0;right:0;height:30px;padding:0 14px;display:flex;align-items:center;justify-content:space-between;background:rgba(14,17,24,.65);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border-bottom:1px solid rgba(255,255,255,.1);font-size:12px;font-weight:600;z-index:2000}
    #mega-dock{position:fixed;bottom:14px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:10px;padding:8px 14px;border-radius:22px;background:rgba(20,24,34,.72);backdrop-filter:blur(22px);-webkit-backdrop-filter:blur(22px);border:1px solid rgba(255,255,255,.16);box-shadow:0 18px 40px rgba(0,0,0,.5);z-index:2001}
    .dock-item{width:46px;height:46px;border-radius:14px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.08);color:#fff;font-size:20px;display:grid;place-items:center;cursor:pointer;transition:transform .14s ease,background .14s ease}
    .dock-item:hover{transform:translateY(-6px) scale(1.08);background:rgba(255,255,255,.16)}
    .boot-note{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);text-align:center;opacity:.65;pointer-events:none}
  </style>
</head>
<body>
  <div id="mega-topbar">
    <span>JARVIS Mega OS</span>
    <span id="mega-status">Part 1 Core Ready</span>
    <span id="mega-clock"></span>
  </div>
  <div id="mega-desktop">
    <div class="boot-note" id="mega-boot">
      <h1 style="font-size:1.6rem;font-weight:800;margin-bottom:6px;">JARVIS Mega OS Shell</h1>
      <p style="font-size:.86rem;">Core API online • Ready for Parts 2–5 modules</p>
    </div>
  </div>
  <div id="mega-dock">
    <button class="dock-item" title="Browser (Part 3)" onclick="window.MegaWM?.open('browser')">🌐</button>
    <button class="dock-item" title="Mini IDE (Part 4)" onclick="window.MegaWM?.open('ide')">💻</button>
    <button class="dock-item" title="DAW & Pixel Studio (Part 5)" onclick="window.MegaWM?.open('studio')">🎹</button>
    <button class="dock-item" title="Notes" onclick="window.MegaWM?.open('notes')">📝</button>
    <button class="dock-item" title="Home" onclick="location.href='/'">⌂</button>
  </div>
  <script>
    (function(){
      const clk=document.getElementById("mega-clock");
      const tick=()=>{if(clk)clk.textContent=new Date().toLocaleTimeString([],{hour:"2-digit",minute:"2-digit"});};
      tick(); setInterval(tick,15000);
      fetch("/api/mega/health").then(r=>r.json()).then(d=>{
        const st=document.getElementById("mega-status");
        if(st&&d.ok)st.textContent=`Core v${d.version} • ${d.counts.bookmarks} BMs • ${d.counts.notes} Notes`;
      }).catch(()=>{});
    })();
  </script>
  <script src="/static/mega/wm.js" defer></script>
  <script src="/static/mega/browser.js" defer></script>
  <script src="/static/mega/ide.js" defer></script>
  <script src="/static/mega/studio.js" defer></script>
</body>
</html>"""
    )
