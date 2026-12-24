/* JARVIS NovaCorp CTF — Part 5/5: Missions, Flag Submission & Progress Tracker */
(function () {
  const container = document.getElementById("view-missions");
  if (!container) return;

  if (!document.getElementById("ctf-missions-style")) {
    const st = document.createElement("style");
    st.id = "ctf-missions-style";
    st.textContent = `
      .ms-wrap{max-width:980px;margin:0 auto;display:flex;flex-direction:column;gap:14px;padding-bottom:24px}
      .ms-dash{background:#0f172a;border:1px solid rgba(255,255,255,.11);border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:10px;box-shadow:0 16px 34px rgba(0,0,0,.35)}
      .ms-dash-top{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
      .ms-dash h2{font-size:1.15rem;color:#eaf0f8}
      .ms-meta{display:flex;gap:12px;align-items:center;font-size:12.5px;color:#94a3b8;flex-wrap:wrap}
      .ms-meta strong{color:#eaf0f8}
      .ms-bar-bg{height:10px;border-radius:999px;background:rgba(255,255,255,.08);overflow:hidden}
      .ms-bar-fill{height:100%;width:0%;border-radius:999px;background:linear-gradient(90deg,#0a84ff,#30d158);transition:width .35s ease}
      .ms-filters{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
      .ms-chip{border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.05);color:#94a3b8;border-radius:999px;padding:5px 11px;font-size:11.5px;font-weight:700;cursor:pointer}
      .ms-chip.active{background:#0a84ff;border-color:#0a84ff;color:#fff}
      .ms-list{display:flex;flex-direction:column;gap:10px}
      .ms-card{background:#0a0f18;border:1px solid rgba(255,255,255,.11);border-radius:13px;padding:14px;display:flex;flex-direction:column;gap:9px;transition:border-color .18s}
      .ms-card.solved{border-color:rgba(48,209,88,.45);background:linear-gradient(180deg,rgba(48,209,88,.07),#0a0f18)}
      .ms-head{display:flex;justify-content:space-between;align-items:flex-start;gap:8px;flex-wrap:wrap}
      .ms-title{font-size:.98rem;font-weight:800;color:#eaf0f8;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
      .ms-cat{font-size:10px;font-weight:800;padding:2px 8px;border-radius:999px;background:rgba(10,132,255,.18);color:#60a5fa;text-transform:uppercase;letter-spacing:.04em}
      .ms-xp{font-size:12px;font-weight:800;color:#ffd60a;white-space:nowrap}
      .ms-solved-tag{font-size:10.5px;font-weight:800;padding:2px 8px;border-radius:999px;background:rgba(48,209,88,.2);color:#30d158}
      .ms-prompt{font-size:.84rem;color:#94a3b8;line-height:1.5}
      .ms-form{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
      .ms-input{flex:1;min-width:190px;background:#060a10;border:1px solid rgba(255,255,255,.16);border-radius:9px;padding:8px 11px;color:#fff;font-family:ui-monospace,Menlo,monospace;font-size:12.5px;outline:none}
      .ms-input:focus{border-color:#0a84ff}
      .ms-btn{border:none;border-radius:9px;padding:8px 13px;background:#30d158;color:#052e16;font-size:12px;font-weight:800;cursor:pointer;white-space:nowrap}
      .ms-btn:hover{filter:brightness(1.08)}
      .ms-btn.sec{background:rgba(255,255,255,.08);color:#eaf0f8;border:1px solid rgba(255,255,255,.12)}
      .ms-btn.danger{background:rgba(255,69,58,.15);color:#ff453a;border:1px solid rgba(255,69,58,.35)}
      .ms-hint{background:rgba(255,214,10,.08);border:1px solid rgba(255,214,10,.3);color:#fde68a;border-radius:9px;padding:9px 11px;font-size:12px;line-height:1.45}
      .ms-msg{font-size:12px;font-weight:700}
      .ms-msg.ok{color:#30d158}
      .ms-msg.err{color:#ff453a}
      .ms-banner{background:rgba(48,209,88,.14);border:1px solid rgba(48,209,88,.45);border-radius:12px;padding:12px 14px;color:#d1fae5;font-size:.9rem;font-weight:700;text-align:center}
    `;
    document.head.appendChild(st);
  }

  let missions = [];
  let activeCat = "All";
  let lastRank = "Script Rookie";
  let lastXp = 0;

  const CATEGORIES = ["All", "Recon", "Crypto", "Web Logic", "Forensics", "Logic", "Boss"];

  const esc = (s) =>
    String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");

  container.innerHTML = `
    <div class="ms-wrap">
      <div class="ms-dash">
        <div class="ms-dash-top">
          <div>
            <h2>NovaCorp CTF Mission Board</h2>
            <div class="ms-meta">
              <span>Rank: <strong id="ms-rank">Script Rookie</strong></span>
              <span>XP: <strong id="ms-xp">0</strong></span>
              <span>Solved: <strong id="ms-count">0/10</strong></span>
            </div>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button class="ms-btn sec" id="ms-refresh">↻ Refresh</button>
            <button class="ms-btn danger" id="ms-reset">Reset Lab</button>
          </div>
        </div>
        <div class="ms-bar-bg"><div class="ms-bar-fill" id="ms-bar"></div></div>
        <div class="ms-filters" id="ms-filters"></div>
      </div>
      <div id="ms-complete"></div>
      <div class="ms-list" id="ms-list">
        <div style="color:#94a3b8;font-size:13px;padding:12px;">Loading missions...</div>
      </div>
    </div>
  `;

  const filtersEl = container.querySelector("#ms-filters");
  const listEl = container.querySelector("#ms-list");
  const completeEl = container.querySelector("#ms-complete");

  function renderFilters() {
    filtersEl.innerHTML = CATEGORIES.map(
      (c) => `<button class="ms-chip ${c === activeCat ? "active" : ""}" data-cat="${esc(c)}">${esc(c)}</button>`
    ).join("");
    filtersEl.querySelectorAll(".ms-chip").forEach((btn) => {
      btn.onclick = () => {
        activeCat = btn.dataset.cat;
        renderFilters();
        renderList();
      };
    });
  }

  function renderDashboard(solvedCount, total) {
    container.querySelector("#ms-rank").textContent = lastRank;
    container.querySelector("#ms-xp").textContent = lastXp;
    container.querySelector("#ms-count").textContent = `${solvedCount}/${total}`;
    const pct = total > 0 ? Math.round((solvedCount / total) * 100) : 0;
    container.querySelector("#ms-bar").style.width = pct + "%";

    completeEl.innerHTML =
      total > 0 && solvedCount === total
        ? `<div class="ms-banner">🏆 All ${total} NovaCorp flags captured! You completed the simulation as <strong>${esc(lastRank)}</strong> (${lastXp} XP).</div>`
        : "";
  }

  function renderList() {
    const filtered = activeCat === "All" ? missions : missions.filter((m) => m.category === activeCat);
    if (!filtered.length) {
      listEl.innerHTML = `<div style="color:#94a3b8;font-size:13px;padding:12px;">No missions in this category.</div>`;
      return;
    }

    listEl.innerHTML = filtered
      .map((m) => {
        const hintHtml = m.hint_unlocked && m.hint
          ? `<div class="ms-hint">💡 <strong>Hint:</strong> ${esc(m.hint)}</div>`
          : "";
        return `
          <div class="ms-card ${m.solved ? "solved" : ""}" data-id="${esc(m.id)}">
            <div class="ms-head">
              <div class="ms-title">
                <span>${esc(m.title)}</span>
                <span class="ms-cat">${esc(m.category)}</span>
                ${m.solved ? `<span class="ms-solved-tag">✓ SOLVED</span>` : ""}
              </div>
              <div class="ms-xp">+${m.xp} XP</div>
            </div>
            <div class="ms-prompt">${esc(m.prompt)}</div>
            ${hintHtml}
            ${
              m.solved
                ? ""
                : `<form class="ms-form" data-submit="${esc(m.id)}">
                     <input class="ms-input" placeholder="FLAG{...}" autocomplete="off" spellcheck="false" />
                     <button class="ms-btn" type="submit">Submit Flag</button>
                     ${
                       m.hint_unlocked
                         ? ""
                         : `<button class="ms-btn sec" type="button" data-hint="${esc(m.id)}">Hint (-25 XP)</button>`
                     }
                   </form>`
            }
            <div class="ms-msg" id="msg-${esc(m.id)}"></div>
          </div>`;
      })
      .join("");

    // Flag submit handlers
    listEl.querySelectorAll("[data-submit]").forEach((form) => {
      form.onsubmit = async (e) => {
        e.preventDefault();
        const id = form.dataset.submit;
        const input = form.querySelector("input");
        const msgEl = container.querySelector("#msg-" + id);
        const flag = (input.value || "").trim();
        if (!flag) return;
        try {
          const r = await fetch("/api/ctf/submit", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ mission_id: id, flag }),
          });
          const d = await r.json();
          if (d.correct) {
            msgEl.className = "ms-msg ok";
            msgEl.textContent = d.message || "Flag captured!";
            await loadMissions();
            if (window.CTFApp && window.CTFApp.refreshStatus) window.CTFApp.refreshStatus();
          } else {
            msgEl.className = "ms-msg err";
            msgEl.textContent = d.message || "Incorrect flag.";
          }
        } catch (_) {
          msgEl.className = "ms-msg err";
          msgEl.textContent = "Network error submitting flag.";
        }
      };
    });

    // Hint button handlers
    listEl.querySelectorAll("[data-hint]").forEach((btn) => {
      btn.onclick = async () => {
        const id = btn.dataset.hint;
        try {
          const r = await fetch("/api/ctf/hint", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ mission_id: id }),
          });
          const d = await r.json();
          if (d.ok) await loadMissions();
        } catch (_) {}
      };
    });
  }

  async function loadMissions() {
    try {
      const r = await fetch("/api/ctf/missions");
      const d = await r.json();
      missions = Array.isArray(d.missions) ? d.missions : [];
      lastXp = Number(d.xp || 0);
      lastRank = d.rank || "Script Rookie";
      renderDashboard(Number(d.solved_count || 0), Number(d.total_missions || missions.length));
      renderList();
    } catch (_) {
      listEl.innerHTML = `<div style="color:#ff453a;font-size:13px;padding:12px;">Could not load missions from /api/ctf/missions.</div>`;
    }
  }

  container.querySelector("#ms-refresh").onclick = async () => {
    await loadMissions();
    if (window.CTFApp && window.CTFApp.refreshStatus) window.CTFApp.refreshStatus();
  };

  container.querySelector("#ms-reset").onclick = async () => {
    if (!confirm("Reset all solved flags, hints, and XP for NovaCorp CTF?")) return;
    try {
      await fetch("/api/ctf/reset", { method: "POST" });
      await loadMissions();
      if (window.CTFApp && window.CTFApp.refreshStatus) window.CTFApp.refreshStatus();
    } catch (_) {}
  };

  renderFilters();
  loadMissions();
})();
