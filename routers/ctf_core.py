from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, Field

router = APIRouter(tags=["JARVIS CTF Sim"])

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
STORE_FILE = DATA_DIR / "ctf_progress.json"

# Completely fictional, offline educational CTF missions (NovaCorp)
MISSIONS: List[Dict[str, Any]] = [
    {
        "id": "m1-comments",
        "title": "Left Behind in HTML",
        "category": "Recon",
        "xp": 100,
        "flag": "FLAG{view_source_always}",
        "prompt": "Inspect the NovaCorp homepage source code inside the built-in DevTools to spot a forgotten developer comment.",
        "hint": "Developers sometimes leave notes in HTML comments like <!-- ... -->. Open the DevTools tab and inspect the homepage DOM.",
    },
    {
        "id": "m2-robots",
        "title": "The Forbidden Path",
        "category": "Recon",
        "xp": 120,
        "flag": "FLAG{robots_tell_secrets}",
        "prompt": "Check NovaCorp's simulated robots.txt file using the built-in Terminal to find a disallowed internal route.",
        "hint": "Try running 'cat robots.txt' in the DevTools Terminal.",
    },
    {
        "id": "m3-base64",
        "title": "Encoded Memo",
        "category": "Crypto",
        "xp": 140,
        "flag": "FLAG{base64_is_not_encryption}",
        "prompt": "An internal memo on the NovaCorp blog contains a suspicious Base64 string. Decode it in the Cipher Workbench.",
        "hint": "Base64 strings often end in '=' or '=='. Paste the memo string into the Puzzles → Base64 decoder.",
    },
    {
        "id": "m4-caesar",
        "title": "Shift of the Emperor",
        "category": "Crypto",
        "xp": 150,
        "flag": "FLAG{caesar_shift_thirteen}",
        "prompt": "A sticky note in the employee directory is scrambled with a classic letter-shift cipher (ROT13).",
        "hint": "Use the Caesar Cipher tool in Puzzles and test shift 13.",
    },
    {
        "id": "m5-hex",
        "title": "Hex Dump Clue",
        "category": "Crypto",
        "xp": 160,
        "flag": "FLAG{hex_speaks_ascii}",
        "prompt": "Decode the hexadecimal string logged in the simulated Network Inspector.",
        "hint": "Look for a response header or JSON payload containing pairs of 0-9 / A-F characters and run it through Hex → Text.",
    },
    {
        "id": "m6-cookie",
        "title": "Role Escalation",
        "category": "Web Logic",
        "xp": 180,
        "flag": "FLAG{never_trust_client_cookies}",
        "prompt": "NovaCorp's simulated session stores your role in a client-side badge. Switch your simulated role from 'guest' to 'admin' in the Cookie/Token lab.",
        "hint": "Open Puzzles → Token Lab and inspect the JSON payload inside the simulated cookie.",
    },
    {
        "id": "m7-directory",
        "title": "Backup File Hunt",
        "category": "Forensics",
        "xp": 200,
        "flag": "FLAG{clean_up_old_backups}",
        "prompt": "Explore the simulated server filesystem in the Terminal to locate an old configuration backup.",
        "hint": "Use 'ls', 'ls -a', and 'cat' on hidden or .bak files in the terminal.",
    },
    {
        "id": "m8-keypad",
        "title": "Logic Gate Vault",
        "category": "Logic",
        "xp": 220,
        "flag": "FLAG{boolean_gates_unlocked}",
        "prompt": "Toggle the right combination of switches on the NovaCorp Vault Keypad so the AND/OR/XOR circuit outputs TRUE.",
        "hint": "Work backward from the final AND gate in Puzzles → Logic Vault.",
    },
    {
        "id": "m9-logs",
        "title": "Midnight Anomaly",
        "category": "Forensics",
        "xp": 240,
        "flag": "FLAG{logs_never_lie}",
        "prompt": "Read through the simulated access.log file in the Terminal to find the user agent string carrying a hidden flag.",
        "hint": "Try 'grep FLAG access.log' or 'cat access.log' inside the Terminal.",
    },
    {
        "id": "m10-master",
        "title": "The CEO Archive",
        "category": "Boss",
        "xp": 350,
        "flag": "FLAG{novacorp_pwned_safely}",
        "prompt": "Combine the PIN clue from the employee profile with the hidden route found earlier to unlock the final simulated archive.",
        "hint": "Check the CEO's bio for their favorite year, then enter it in the NovaCorp Archive portal.",
    },
]

MISSION_BY_ID = {m["id"]: m for m in MISSIONS}


def _rank_for_xp(xp: int) -> str:
    if xp >= 1500:
        return "Zero-Day Legend"
    if xp >= 900:
        return "Red Team Lead"
    if xp >= 400:
        return "Cyber Analyst"
    if xp >= 100:
        return "Packet Scout"
    return "Script Rookie"


def _load_progress() -> Dict[str, Any]:
    default = {
        "solved": [],
        "hints_used": [],
        "xp": 0,
        "started_at": int(time.time()),
        "updated_at": int(time.time()),
    }
    if not STORE_FILE.exists():
        _save_progress(default)
        return default
    try:
        raw = json.loads(STORE_FILE.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("Invalid progress root")
        for k, v in default.items():
            raw.setdefault(k, v)
        return raw
    except Exception:
        return default


def _save_progress(data: Dict[str, Any]) -> None:
    data["updated_at"] = int(time.time())
    tmp = STORE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    tmp.replace(STORE_FILE)


class FlagSubmit(BaseModel):
    mission_id: str = Field(..., min_length=1, max_length=64)
    flag: str = Field(..., min_length=1, max_length=200)


class HintRequest(BaseModel):
    mission_id: str = Field(..., min_length=1, max_length=64)


@router.get("/api/ctf/status")
async def ctf_status() -> JSONResponse:
    prog = _load_progress()
    xp = int(prog.get("xp", 0))
    total_xp = sum(m["xp"] for m in MISSIONS)
    return JSONResponse(
        {
            "ok": True,
            "target": "NovaCorp",
            "solved_count": len(prog.get("solved", [])),
            "total_missions": len(MISSIONS),
            "xp": xp,
            "total_xp": total_xp,
            "rank": _rank_for_xp(xp),
            "started_at": prog.get("started_at"),
            "updated_at": prog.get("updated_at"),
        }
    )


@router.get("/api/ctf/missions")
async def ctf_list_missions() -> JSONResponse:
    prog = _load_progress()
    solved_set = set(prog.get("solved", []))
    hints_set = set(prog.get("hints_used", []))
    public_missions = []
    for m in MISSIONS:
        public_missions.append(
            {
                "id": m["id"],
                "title": m["title"],
                "category": m["category"],
                "xp": m["xp"],
                "prompt": m["prompt"],
                "solved": m["id"] in solved_set,
                "hint_unlocked": m["id"] in hints_set,
                "hint": m["hint"] if m["id"] in hints_set else None,
            }
        )
    xp = int(prog.get("xp", 0))
    return JSONResponse(
        {
            "missions": public_missions,
            "xp": xp,
            "rank": _rank_for_xp(xp),
            "solved_count": len(solved_set),
            "total_missions": len(MISSIONS),
        }
    )


@router.post("/api/ctf/submit")
async def ctf_submit_flag(payload: FlagSubmit) -> JSONResponse:
    mission = MISSION_BY_ID.get(payload.mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")

    submitted = payload.flag.strip()
    if submitted != mission["flag"]:
        return JSONResponse(
            {"ok": False, "correct": False, "message": "Incorrect flag. Keep digging!"}
        )

    prog = _load_progress()
    already = mission["id"] in prog["solved"]
    gained = 0
    if not already:
        prog["solved"].append(mission["id"])
        penalty = 25 if mission["id"] in prog["hints_used"] else 0
        gained = max(50, mission["xp"] - penalty)
        prog["xp"] = int(prog.get("xp", 0)) + gained
        _save_progress(prog)

    return JSONResponse(
        {
            "ok": True,
            "correct": True,
            "already_solved": already,
            "gained_xp": gained,
            "xp": prog["xp"],
            "rank": _rank_for_xp(prog["xp"]),
            "message": f"Flag captured! +{gained} XP" if not already else "Already solved!",
        }
    )


@router.post("/api/ctf/hint")
async def ctf_unlock_hint(payload: HintRequest) -> JSONResponse:
    mission = MISSION_BY_ID.get(payload.mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")

    prog = _load_progress()
    if mission["id"] not in prog["hints_used"]:
        prog["hints_used"].append(mission["id"])
        _save_progress(prog)

    return JSONResponse(
        {
            "ok": True,
            "mission_id": mission["id"],
            "hint": mission["hint"],
            "note": "Using a hint reduces that mission's reward by 25 XP.",
        }
    )


@router.post("/api/ctf/reset")
async def ctf_reset_progress() -> JSONResponse:
    fresh = {
        "solved": [],
        "hints_used": [],
        "xp": 0,
        "started_at": int(time.time()),
        "updated_at": int(time.time()),
    }
    _save_progress(fresh)
    return JSONResponse({"ok": True, "message": "Progress reset."})


@router.get("/ctf")
async def ctf_shell() -> HTMLResponse:
    return HTMLResponse(
        r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
  <title>NovaCorp CTF Lab — JARVIS OS</title>
  <style>
    *{box-sizing:border-box;margin:0;padding:0}
    :root{
      --bg:#070b12;--panel:#0e1522;--card:#131c2e;--border:rgba(255,255,255,.1);
      --accent:#30d158;--blue:#0a84ff;--amber:#ffd60a;--red:#ff453a;--text:#eaf0f8;--muted:#8fa0b8;
    }
    html,body{height:100%;background:radial-gradient(circle at 15% 10%,#10253a 0%,var(--bg) 60%);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display",sans-serif;overflow:hidden}
    #ctf-app{display:flex;flex-direction:column;height:100%}
    #ctf-top{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 14px;background:rgba(10,15,24,.88);border-bottom:1px solid var(--border);backdrop-filter:blur(14px);flex-wrap:wrap}
    .ctf-brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:.95rem}
    .ctf-badge{padding:3px 9px;border-radius:999px;background:rgba(48,209,88,.16);color:var(--accent);font-size:11px;font-weight:800;border:1px solid rgba(48,209,88,.35)}
    .ctf-stats{display:flex;align-items:center;gap:10px;font-size:12px;color:var(--muted)}
    .ctf-stats strong{color:var(--text)}
    #ctf-nav{display:flex;gap:6px;padding:8px 14px;background:rgba(14,21,34,.92);border-bottom:1px solid var(--border);overflow-x:auto}
    .ctf-tab{border:1px solid var(--border);background:rgba(255,255,255,.04);color:var(--muted);padding:6px 12px;border-radius:10px;font-size:12px;font-weight:700;cursor:pointer;white-space:nowrap}
    .ctf-tab.active{background:var(--blue);border-color:var(--blue);color:#fff}
    #ctf-stage{flex:1;overflow:auto;padding:14px;position:relative}
    .ctf-view{display:none;height:100%}
    .ctf-view.active{display:block}
    .ctf-placeholder{max-width:560px;margin:48px auto;padding:22px;border-radius:16px;background:var(--panel);border:1px solid var(--border);text-align:center}
    .ctf-placeholder h2{margin-bottom:8px;font-size:1.15rem}
    .ctf-placeholder p{color:var(--muted);font-size:.88rem;line-height:1.5}
    .home-link{color:#fff;text-decoration:none;font-size:11.5px;font-weight:700;padding:4px 10px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid var(--border)}
  </style>
</head>
<body>
  <div id="ctf-app">
    <header id="ctf-top">
      <div class="ctf-brand">
        <a class="home-link" href="/">← OS</a>
        <span>🛡️ NovaCorp CTF</span>
        <span class="ctf-badge">OFFLINE SIM</span>
      </div>
      <div class="ctf-stats">
        <span>Rank: <strong id="ctf-rank">Script Rookie</strong></span>
        <span>XP: <strong id="ctf-xp">0</strong></span>
        <span>Flags: <strong id="ctf-flags">0/10</strong></span>
      </div>
    </header>
    <nav id="ctf-nav">
      <button class="ctf-tab active" data-view="target">Target Site</button>
      <button class="ctf-tab" data-view="devtools">DevTools &amp; Terminal</button>
      <button class="ctf-tab" data-view="puzzles">Cipher &amp; Logic Lab</button>
      <button class="ctf-tab" data-view="missions">Missions &amp; Flags</button>
    </nav>
    <main id="ctf-stage">
      <section class="ctf-view active" id="view-target">
        <div class="ctf-placeholder">
          <h2>NovaCorp Target Site</h2>
          <p>Part 1 Core is online. Load <code>static/ctf/target_site.js</code> (Part 2) to explore NovaCorp.</p>
        </div>
      </section>
      <section class="ctf-view" id="view-devtools">
        <div class="ctf-placeholder">
          <h2>DevTools &amp; Terminal</h2>
          <p>Load <code>static/ctf/devtools.js</code> (Part 3) to inspect DOM, logs, and simulated files.</p>
        </div>
      </section>
      <section class="ctf-view" id="view-puzzles">
        <div class="ctf-placeholder">
          <h2>Cipher &amp; Logic Lab</h2>
          <p>Load <code>static/ctf/puzzles.js</code> (Part 4) for decoders, Token Lab, and the Logic Vault.</p>
        </div>
      </section>
      <section class="ctf-view" id="view-missions">
        <div class="ctf-placeholder">
          <h2>Missions &amp; Flags</h2>
          <p>Load <code>static/ctf/missions.js</code> (Part 5) to submit flags and unlock hints.</p>
        </div>
      </section>
    </main>
  </div>
  <script>
    window.CTFApp = {
      switchView(name){
        document.querySelectorAll(".ctf-tab").forEach(b=>b.classList.toggle("active", b.dataset.view===name));
        document.querySelectorAll(".ctf-view").forEach(v=>v.classList.toggle("active", v.id==="view-"+name));
      },
      async refreshStatus(){
        try{
          const r = await fetch("/api/ctf/status");
          const d = await r.json();
          if(!d.ok) return;
          document.getElementById("ctf-rank").textContent = d.rank;
          document.getElementById("ctf-xp").textContent = d.xp;
          document.getElementById("ctf-flags").textContent = d.solved_count + "/" + d.total_missions;
        }catch(_){}
      }
    };
    document.querySelectorAll(".ctf-tab").forEach(btn=>{
      btn.onclick = () => window.CTFApp.switchView(btn.dataset.view);
    });
    window.CTFApp.refreshStatus();
  </script>
  <script src="/static/ctf/target_site.js" defer></script>
  <script src="/static/ctf/devtools.js" defer></script>
  <script src="/static/ctf/puzzles.js" defer></script>
  <script src="/static/ctf/missions.js" defer></script>
</body>
</html>"""
    )
