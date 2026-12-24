/* JARVIS Mega OS — Part 3/5: Mega Browser Engine */
(function () {
  if (!window.MegaWM) return;

  // Inject scoped styles once
  if (!document.getElementById("mega-browser-style")) {
    const st = document.createElement("style");
    st.id = "mega-browser-style";
    st.textContent = `
      .mb-root{display:flex;flex-direction:column;height:100%;background:#181a20;color:#e8eaed;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display",sans-serif;overflow:hidden}
      .mb-tabs{display:flex;align-items:flex-end;gap:4px;padding:6px 8px 0;background:#111318;overflow-x:auto;min-height:36px;flex-shrink:0}
      .mb-tab{display:flex;align-items:center;gap:6px;min-width:104px;max-width:190px;padding:6px 10px;border-radius:10px 10px 0 0;background:#1f222a;color:#9aa0a6;font-size:12px;font-weight:600;cursor:pointer;white-space:nowrap;user-select:none}
      .mb-tab.act{background:#282c36;color:#fff}
      .mb-tab.pin{min-width:40px;max-width:50px;justify-content:center}
      .mb-tab.pin .mb-tab-x{display:none}
      .mb-tab-dot{width:7px;height:7px;border-radius:50%;flex-shrink:0}
      .mb-tab-t{flex:1;overflow:hidden;text-overflow:ellipsis}
      .mb-tab-x{border:none;background:none;color:inherit;cursor:pointer;font-size:11px;opacity:.65;padding:0 2px}
      .mb-tab-x:hover{opacity:1}
      .mb-add{border:none;background:transparent;color:#e8eaed;font-size:17px;padding:2px 9px;border-radius:50%;cursor:pointer;margin-bottom:3px}
      .mb-add:hover{background:rgba(255,255,255,.12)}
      .mb-bar{display:flex;align-items:center;gap:5px;padding:6px 8px;background:#282c36;border-bottom:1px solid rgba(255,255,255,.08);flex-shrink:0;overflow-x:auto}
      .mb-ib{border:none;background:transparent;color:#e8eaed;width:28px;height:28px;border-radius:8px;cursor:pointer;display:grid;place-items:center;font-size:13px;flex-shrink:0}
      .mb-ib:hover{background:rgba(255,255,255,.12)}
      .mb-chip{border:none;background:rgba(255,255,255,.08);color:#e8eaed;border-radius:999px;padding:4px 9px;font-size:11px;font-weight:700;cursor:pointer;white-space:nowrap;flex-shrink:0}
      .mb-chip:hover{background:rgba(255,255,255,.16)}
      .mb-chip.on{background:#0a84ff;color:#fff}
      .mb-omni{flex:1;min-width:140px;display:flex;align-items:center;background:#181a20;border:1px solid rgba(255,255,255,.1);border-radius:999px;padding:0 10px;height:30px}
      .mb-omni input{flex:1;background:transparent;border:none;color:#fff;font-size:12.5px;outline:none;min-width:60px}
      .mb-bms{display:flex;align-items:center;gap:6px;padding:4px 8px;background:#1f222a;border-bottom:1px solid rgba(255,255,255,.06);overflow-x:auto;flex-shrink:0}
      .mb-view{flex:1;position:relative;display:flex;background:#fff;min-height:0}
      .mb-view iframe{flex:1;width:100%;height:100%;border:none;background:#fff}
      .mb-split-frame{display:none;border-left:2px solid #0a84ff!important}
      .mb-root.split .mb-split-frame{display:block}
      .mb-ntp{position:absolute;inset:0;background:radial-gradient(circle at 50% 20%,#242b3d 0%,#12141a 72%);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:20px;overflow-y:auto;z-index:2}
      .mb-ntp-in{width:min(90%,420px);padding:11px 16px;border-radius:999px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.09);color:#fff;font-size:13px;outline:none}
      .mb-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(92px,1fr));gap:10px;width:min(90%,440px)}
      .mb-sc{border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.06);color:#fff;border-radius:14px;padding:12px 6px;display:flex;flex-direction:column;align-items:center;gap:6px;cursor:pointer;font-size:11.5px;font-weight:600}
      .mb-sc:hover{background:rgba(255,255,255,.14)}
      .mb-dot{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:14px;background:#0a84ff}
      .mb-drawer{position:absolute;top:0;right:0;bottom:0;width:min(88%,290px);background:#1b1e26;border-left:1px solid rgba(255,255,255,.14);padding:12px;display:none;flex-direction:column;gap:8px;overflow-y:auto;z-index:6}
      .mb-drawer.open{display:flex}
      .mb-ditem{display:flex;justify-content:space-between;align-items:center;gap:6px;padding:7px 9px;border-radius:9px;background:rgba(255,255,255,.06);font-size:11.5px;cursor:pointer}
      .mb-ditem:hover{background:rgba(255,255,255,.12)}
      .mb-toast{position:absolute;bottom:12px;left:50%;transform:translateX(-50%);background:rgba(20,24,34,.94);border:1px solid rgba(255,255,255,.18);color:#fff;padding:6px 14px;border-radius:999px;font-size:12px;font-weight:700;display:none;z-index:8}
    `;
    document.head.appendChild(st);
  }

  const GROUPS = [
    { id: "", col: "transparent" },
    { id: "News", col: "#ea4335" },
    { id: "School", col: "#34a853" },
    { id: "Dev", col: "#0a84ff" },
    { id: "Fun", col: "#fbbc05" },
  ];

  const BANGS = {
    "!wiki": (q) => "https://en.wikipedia.org/wiki/Special:Search?search=" + encodeURIComponent(q),
    "!mdn": (q) => "https://developer.mozilla.org/en-US/search?q=" + encodeURIComponent(q),
    "!gh": (q) => "https://github.com/search?q=" + encodeURIComponent(q),
    "!maps": (q) => "https://www.openstreetmap.org/search?query=" + encodeURIComponent(q),
  };

  window.MegaWM.register("browser", {
    title: "Mega Browser",
    icon: "🌐",
    width: 940,
    height: 580,
    render(body, win, opts = {}) {
      const HIST_KEY = "mega_browser_hist_v1";
      let useProxy = true;
      let splitOn = false;
      let bookmarks = [
        { id: "bm-1", title: "CAHS News", url: "https://cahsnews.com", folder: "News" },
        { id: "bm-2", title: "Wikipedia", url: "https://en.wikipedia.org", folder: "Reference" },
        { id: "bm-3", title: "MDN Docs", url: "https://developer.mozilla.org", folder: "Dev" },
      ];
      let sessions = {};
      let tabs = [
        {
          id: Date.now(),
          title: opts.url ? hostTitle(opts.url) : "New Tab",
          url: opts.url || "",
          hist: [opts.url || ""],
          hidx: 0,
          pin: false,
          reader: false,
          grp: "",
        },
      ];
      let act = tabs[0].id;

      body.style.padding = "0";
      body.innerHTML = `
        <div class="mb-root">
          <div class="mb-tabs"></div>
          <div class="mb-bar">
            <button class="mb-ib" data-act="back" title="Back">←</button>
            <button class="mb-ib" data-act="fwd" title="Forward">→</button>
            <button class="mb-ib" data-act="reload" title="Reload">↻</button>
            <button class="mb-ib" data-act="home" title="New Tab">⌂</button>
            <div class="mb-omni">
              <input class="mb-in" placeholder="URL, search, =math, !wiki, or >ide / >notes">
              <button class="mb-ib" data-act="star" title="Bookmark" style="width:22px;height:22px">☆</button>
            </div>
            <button class="mb-chip on" data-act="proxy" title="Toggle SSRF-safe Proxy">Proxy</button>
            <button class="mb-chip" data-act="reader" title="Reader Mode">Reader</button>
            <button class="mb-chip" data-act="grp" title="Cycle Tab Group">Grp</button>
            <button class="mb-chip" data-act="split" title="Split View">Split</button>
            <button class="mb-chip" data-act="drawer" title="History & Sessions">☰</button>
            <button class="mb-ib" data-act="ext" title="Open Externally">↗</button>
          </div>
          <div class="mb-bms"></div>
          <div class="mb-view">
            <iframe class="mb-frm" sandbox="allow-scripts allow-same-origin allow-forms allow-popups"></iframe>
            <iframe class="mb-split-frame" sandbox="allow-scripts allow-same-origin allow-forms allow-popups"></iframe>
            <div class="mb-ntp">
              <h2 style="font-size:1.7rem;font-weight:800;letter-spacing:-.02em;">Mega Browser</h2>
              <input class="mb-ntp-in" placeholder="Search, type URL, =2+2, or >ide">
              <div class="mb-grid"></div>
              <div style="font-size:11px;opacity:.6;text-align:center;max-width:420px;">
                Tip: Try <code>=42*3</code>, <code>!wiki space</code>, or <code>&gt;notes</code>. Double-click a tab to pin it.
              </div>
            </div>
            <div class="mb-drawer">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <strong>Sessions &amp; History</strong>
                <button class="mb-ib" data-act="drawer">✕</button>
              </div>
              <div style="display:flex;gap:5px;">
                <input class="mb-sess-in" placeholder="Save session name..." style="flex:1;background:#111318;border:1px solid rgba(255,255,255,.14);border-radius:8px;color:#fff;padding:5px 8px;font-size:11.5px;outline:none">
                <button class="mb-chip on" data-act="savesess">Save</button>
              </div>
              <div style="font-size:10px;text-transform:uppercase;opacity:.55;margin-top:4px;">Saved Sessions</div>
              <div class="mb-sess-list" style="display:flex;flex-direction:column;gap:4px;"></div>
              <div style="display:flex;justify-content:space-between;align-items:center;margin-top:6px;">
                <span style="font-size:10px;text-transform:uppercase;opacity:.55;">History</span>
                <button class="mb-chip" data-act="clrhist" style="font-size:10px;padding:2px 7px;">Clear</button>
              </div>
              <div class="mb-hist-list" style="display:flex;flex-direction:column;gap:4px;"></div>
            </div>
            <div class="mb-toast"></div>
          </div>
        </div>
      `;

      const root = body.querySelector(".mb-root");
      const tabsEl = body.querySelector(".mb-tabs");
      const bmsEl = body.querySelector(".mb-bms");
      const omni = body.querySelector(".mb-in");
      const frm = body.querySelector(".mb-frm");
      const splitFrm = body.querySelector(".mb-split-frame");
      const ntp = body.querySelector(".mb-ntp");
      const ntpIn = body.querySelector(".mb-ntp-in");
      const grid = body.querySelector(".mb-grid");
      const drawer = body.querySelector(".mb-drawer");
      const toastEl = body.querySelector(".mb-toast");
      const proxyBtn = body.querySelector('[data-act="proxy"]');
      const readerBtn = body.querySelector('[data-act="reader"]');
      const starBtn = body.querySelector('[data-act="star"]');

      function hostTitle(u) {
        if (!u) return "New Tab";
        if (u.startsWith("/")) return u;
        return u.replace(/^https?:\/\//i, "").split("/")[0] || u;
      }

      function toast(msg) {
        toastEl.textContent = msg;
        toastEl.style.display = "block";
        clearTimeout(toastEl._t);
        toastEl._t = setTimeout(() => (toastEl.style.display = "none"), 2000);
      }

      function cur() {
        return tabs.find((t) => t.id === act) || tabs[0];
      }

      function getHist() {
        try { return JSON.parse(localStorage.getItem(HIST_KEY) || "[]"); } catch (_) { return []; }
      }

      function pushHist(url) {
        if (!url) return;
        const h = getHist();
        h.unshift({ url, time: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) });
        localStorage.setItem(HIST_KEY, JSON.stringify(h.slice(0, 40)));
      }

      function resolveInput(raw) {
        const v = (raw || "").trim();
        if (!v) return "";
        if (v.startsWith("=") && /^[=0-9+\-*/().\s%^]+$/.test(v)) {
          try {
            const expr = v.slice(1).replace(/\^/g, "**");
            const ans = Function(`"use strict";return (${expr})`)();
            toast(`${expr} = ${ans}`);
            omni.value = String(ans);
            return null;
          } catch (_) {
            toast("Invalid math expression");
            return null;
          }
        }
        if (v.startsWith(">")) {
          const cmd = v.slice(1).trim().toLowerCase();
          if (["notes", "ide", "studio", "browser"].includes(cmd)) {
            window.MegaWM.open(cmd);
            toast("Launched " + cmd);
          } else {
            toast("Unknown command: " + cmd);
          }
          return null;
        }
        const parts = v.split(/\s+/);
        const bang = parts[0].toLowerCase();
        if (BANGS[bang] && parts.length > 1) return BANGS[bang](parts.slice(1).join(" "));
        if (v.startsWith("/")) return v;
        if (/^https?:\/\//i.test(v)) return v;
        if (v.includes(".") && !v.includes(" ")) return "https://" + v;
        return "https://en.wikipedia.org/wiki/Special:Search?search=" + encodeURIComponent(v);
      }

      function renderTabs() {
        tabsEl.innerHTML =
          tabs
            .map((t) => {
              const gc = (GROUPS.find((g) => g.id === t.grp) || {}).col || "transparent";
              return `<div class="mb-tab ${t.id === act ? "act" : ""} ${t.pin ? "pin" : ""}" data-id="${t.id}" title="${t.title} (double-click to pin)">
                ${t.grp ? `<span class="mb-tab-dot" style="background:${gc}"></span>` : ""}
                <span class="mb-tab-t">${t.pin ? (t.title[0] || "•") : t.title}</span>
                <button class="mb-tab-x" data-close="${t.id}">✕</button>
              </div>`;
            })
            .join("") + `<button class="mb-add" title="New Tab">+</button>`;

        tabsEl.querySelectorAll(".mb-tab").forEach((el) => {
          const id = Number(el.dataset.id);
          el.onclick = (e) => {
            if (e.target.dataset.close) return;
            act = id;
            renderView();
          };
          el.ondblclick = () => {
            const t = tabs.find((x) => x.id === id);
            if (!t) return;
            t.pin = !t.pin;
            tabs.sort((a, b) => (b.pin ? 1 : 0) - (a.pin ? 1 : 0));
            renderTabs();
          };
        });
        tabsEl.querySelectorAll(".mb-tab-x").forEach((btn) => {
          btn.onclick = (e) => {
            e.stopPropagation();
            const id = Number(btn.dataset.close);
            if (tabs.length === 1) {
              tabs[0] = { id: Date.now(), title: "New Tab", url: "", hist: [""], hidx: 0, pin: false, reader: false, grp: "" };
              act = tabs[0].id;
            } else {
              tabs = tabs.filter((x) => x.id !== id);
              if (act === id) act = tabs[0].id;
            }
            renderView();
          };
        });
        tabsEl.querySelector(".mb-add").onclick = () => {
          const nt = { id: Date.now(), title: "New Tab", url: "", hist: [""], hidx: 0, pin: false, reader: false, grp: "" };
          tabs.push(nt);
          act = nt.id;
          renderView();
        };
      }

      function renderBms() {
        bmsEl.innerHTML = bookmarks
          .map((b) => `<button class="mb-chip" data-url="${b.url}">${b.title}</button>`)
          .join("");
        bmsEl.querySelectorAll("[data-url]").forEach((btn) => {
          btn.onclick = () => nav(btn.dataset.url);
        });
        grid.innerHTML = bookmarks
          .slice(0, 8)
          .map((b) => `<button class="mb-sc" data-url="${b.url}"><span class="mb-dot">${(b.title[0] || "W").toUpperCase()}</span><span>${b.title}</span></button>`)
          .join("");
        grid.querySelectorAll("[data-url]").forEach((btn) => {
          btn.onclick = () => nav(btn.dataset.url);
        });
        const u = cur().url;
        starBtn.textContent = u && bookmarks.some((b) => b.url === u) ? "★" : "☆";
      }

      function renderDrawer() {
        const sList = body.querySelector(".mb-sess-list");
        const sKeys = Object.keys(sessions);
        sList.innerHTML =
          sKeys
            .map(
              (k) => `<div class="mb-ditem" data-sess="${k}"><span><strong>${k}</strong> <small style="opacity:.6">(${(sessions[k].tabs || []).length})</small></span><span>Load</span></div>`
            )
            .join("") || `<div style="font-size:11px;opacity:.55;">No saved sessions yet.</div>`;
        sList.querySelectorAll("[data-sess]").forEach((el) => {
          el.onclick = () => {
            const arr = sessions[el.dataset.sess]?.tabs || [];
            if (arr.length) {
              tabs = arr.map((t, i) => ({ ...t, id: Date.now() + i, hist: [t.url || ""], hidx: 0 }));
              act = tabs[0].id;
              drawer.classList.remove("open");
              renderView();
              toast("Restored: " + el.dataset.sess);
            }
          };
        });

        const hList = body.querySelector(".mb-hist-list");
        const h = getHist();
        hList.innerHTML =
          h
            .map((x) => `<div class="mb-ditem" data-hurl="${x.url}"><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${x.time} • ${x.url}</span></div>`)
            .join("") || `<div style="font-size:11px;opacity:.55;">No history yet.</div>`;
        hList.querySelectorAll("[data-hurl]").forEach((el) => {
          el.onclick = () => {
            drawer.classList.remove("open");
            nav(el.dataset.hurl);
          };
        });
      }

      function renderView() {
        const t = cur();
        omni.value = t.url || "";
        proxyBtn.classList.toggle("on", useProxy);
        readerBtn.classList.toggle("on", !!t.reader);
        if (!t.url) {
          ntp.style.display = "flex";
          frm.src = "about:blank";
        } else {
          ntp.style.display = "none";
          const isExt = /^https?:\/\//i.test(t.url);
          if (t.reader && isExt) frm.src = "/api/mega/reader?url=" + encodeURIComponent(t.url);
          else if (useProxy && isExt) frm.src = "/api/mega/proxy?url=" + encodeURIComponent(t.url);
          else frm.src = t.url;
        }
        renderTabs();
        renderBms();
      }

      function nav(raw) {
        const u = resolveInput(raw);
        if (u === null) return;
        const t = cur();
        t.url = u;
        t.title = hostTitle(u);
        t.reader = false;
        if (t.hist[t.hidx] !== u) {
          t.hist = t.hist.slice(0, t.hidx + 1);
          t.hist.push(u);
          t.hidx = t.hist.length - 1;
        }
        if (u) pushHist(u);
        renderView();
      }

      async function syncFromApi() {
        try {
          const [bmR, sR] = await Promise.all([fetch("/api/mega/bookmarks"), fetch("/api/mega/sessions")]);
          const bmD = await bmR.json();
          const sD = await sR.json();
          if (Array.isArray(bmD.bookmarks)) bookmarks = bmD.bookmarks;
          if (sD.sessions && typeof sD.sessions === "object") sessions = sD.sessions;
          renderBms();
        } catch (_) {}
      }

      // Wire controls
      omni.addEventListener("keydown", (e) => { if (e.key === "Enter") nav(omni.value); });
      ntpIn.addEventListener("keydown", (e) => { if (e.key === "Enter") nav(ntpIn.value); });
      body.querySelector('[data-act="home"]').onclick = () => nav("");
      body.querySelector('[data-act="reload"]').onclick = () => renderView();
      body.querySelector('[data-act="back"]').onclick = () => {
        const t = cur();
        if (t.hidx > 0) { t.hidx--; t.url = t.hist[t.hidx]; t.title = hostTitle(t.url); renderView(); }
      };
      body.querySelector('[data-act="fwd"]').onclick = () => {
        const t = cur();
        if (t.hidx < t.hist.length - 1) { t.hidx++; t.url = t.hist[t.hidx]; t.title = hostTitle(t.url); renderView(); }
      };
      body.querySelector('[data-act="proxy"]').onclick = () => {
        useProxy = !useProxy;
        toast("Proxy: " + (useProxy ? "ON" : "OFF"));
        renderView();
      };
      body.querySelector('[data-act="reader"]').onclick = () => {
        const t = cur();
        t.reader = !t.reader;
        renderView();
      };
      body.querySelector('[data-act="grp"]').onclick = () => {
        const t = cur();
        const i = GROUPS.findIndex((g) => g.id === t.grp);
        t.grp = GROUPS[(i + 1) % GROUPS.length].id;
        toast(t.grp ? "Group: " + t.grp : "Group cleared");
        renderTabs();
      };
      body.querySelector('[data-act="split"]').onclick = () => {
        splitOn = !splitOn;
        root.classList.toggle("split", splitOn);
        if (splitOn && splitFrm.src === "about:blank") {
          splitFrm.src = "/api/mega/proxy?url=" + encodeURIComponent("https://en.wikipedia.org");
        }
      };
      body.querySelector('[data-act="drawer"]').onclick = () => {
        drawer.classList.toggle("open");
        if (drawer.classList.contains("open")) renderDrawer();
      };
      body.querySelectorAll('[data-act="drawer"]')[1].onclick = () => drawer.classList.remove("open");
      body.querySelector('[data-act="ext"]').onclick = () => {
        const u = cur().url;
        if (u) window.open(u, "_blank", "noopener");
      };
      body.querySelector('[data-act="star"]').onclick = async () => {
        const t = cur();
        if (!t.url) return;
        const existing = bookmarks.find((b) => b.url === t.url);
        if (existing) {
          bookmarks = bookmarks.filter((b) => b.url !== t.url);
          if (existing.id) fetch(`/api/mega/bookmarks/${encodeURIComponent(existing.id)}`, { method: "DELETE" }).catch(() => {});
          toast("Removed bookmark");
        } else {
          const item = { id: "bm-" + Date.now(), title: t.title || hostTitle(t.url), url: t.url, folder: t.grp || "General" };
          bookmarks.unshift(item);
          fetch("/api/mega/bookmarks", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ title: item.title, url: item.url, folder: item.folder }),
          }).catch(() => {});
          toast("Saved bookmark");
        }
        renderBms();
      };
      body.querySelector('[data-act="savesess"]').onclick = async () => {
        const inp = body.querySelector(".mb-sess-in");
        const name = (inp.value || "").trim();
        if (!name) return;
        const clean = tabs.map((t) => ({ title: t.title, url: t.url, pin: !!t.pin, grp: t.grp || "" }));
        sessions[name] = { tabs: clean };
        inp.value = "";
        fetch("/api/mega/sessions", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ name, tabs: clean }),
        }).catch(() => {});
        renderDrawer();
        toast("Saved session: " + name);
      };
      body.querySelector('[data-act="clrhist"]').onclick = () => {
        localStorage.removeItem(HIST_KEY);
        renderDrawer();
        toast("History cleared");
      };

      renderView();
      syncFromApi();
    },
  });
})();
