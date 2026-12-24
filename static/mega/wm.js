/* JARVIS Mega OS — Part 2/5: Window Manager Engine */
(function () {
  if (window.MegaWM) return;

  const desktop = document.getElementById("mega-desktop");
  const topbar = document.getElementById("mega-topbar");
  const boot = document.getElementById("mega-boot");
  if (!desktop) return;

  const state = {
    windows: new Map(),
    registry: new Map(),
    zTop: 100,
    activeId: null,
    currentSpace: 1,
    spaces: [1, 2, 3],
    cascade: 0,
  };

  // --- Snap Preview Element ---
  const snapPreview = document.createElement("div");
  snapPreview.id = "wm-snap-preview";
  document.body.appendChild(snapPreview);

  // --- Mission Control Overlay ---
  const mission = document.createElement("div");
  mission.id = "wm-mission";
  mission.innerHTML = `
    <div class="wm-mc-head">
      <div>
        <h2 style="font-size:1.25rem;font-weight:800;">Mission Control</h2>
        <div style="font-size:12px;opacity:.65;">Click any window to focus • Esc to close</div>
      </div>
      <button class="wm-btn ghost" id="wm-mc-close">Done</button>
    </div>
    <div class="wm-mc-grid" id="wm-mc-grid"></div>
  `;
  document.body.appendChild(mission);
  mission.querySelector("#wm-mc-close").onclick = () => toggleMission(false);

  // --- Inject Space Switcher & Mission Control button into Topbar ---
  if (topbar) {
    const left = topbar.firstElementChild;
    if (left) {
      const wrap = document.createElement("span");
      wrap.style.display = "inline-flex";
      wrap.style.alignItems = "center";
      wrap.innerHTML =
        `<span id="wm-spaces">${state.spaces
          .map((s) => `<button class="wm-space-btn ${s === 1 ? "active" : ""}" data-space="${s}">${s}</button>`)
          .join("")}</span>` +
        `<button class="wm-top-btn" id="wm-mc-btn" title="Mission Control (Alt+M)">Overview</button>`;
      left.after(wrap);
      wrap.querySelectorAll(".wm-space-btn").forEach((btn) => {
        btn.onclick = () => switchSpace(Number(btn.dataset.space));
      });
      wrap.querySelector("#wm-mc-btn").onclick = () => toggleMission();
    }
  }

  function updateBootVisibility() {
    if (!boot) return;
    const anyVisible = Array.from(state.windows.values()).some(
      (w) => w.space === state.currentSpace && !w.minimized
    );
    boot.style.display = anyVisible ? "none" : "block";
  }

  function updateDockDots() {
    const openApps = new Set(Array.from(state.windows.values()).map((w) => w.appId));
    document.querySelectorAll("#mega-dock .dock-item").forEach((btn) => {
      const oc = btn.getAttribute("onclick") || "";
      const m = oc.match(/open\(['"]([^'"]+)['"]\)/);
      if (m) btn.classList.toggle("running", openApps.has(m[1]));
    });
  }

  function focus(id) {
    const win = state.windows.get(id);
    if (!win) return;
    if (win.space !== state.currentSpace) switchSpace(win.space);
    win.minimized = false;
    win.el.classList.remove("minimized");
    state.windows.forEach((w) => w.el.classList.remove("focused"));
    win.el.style.zIndex = ++state.zTop;
    win.el.classList.add("focused");
    state.activeId = id;
    updateBootVisibility();
  }

  function minimize(id) {
    const win = state.windows.get(id);
    if (!win) return;
    win.minimized = true;
    win.el.classList.add("minimized");
    win.el.classList.remove("focused");
    updateBootVisibility();
  }

  function toggleMaximize(id) {
    const win = state.windows.get(id);
    if (!win) return;
    win.maximized = !win.maximized;
    win.el.classList.toggle("maximized", win.maximized);
    focus(id);
  }

  function close(id) {
    const win = state.windows.get(id);
    if (!win) return;
    win.el.remove();
    state.windows.delete(id);
    if (state.activeId === id) state.activeId = null;
    updateDockDots();
    updateBootVisibility();
  }

  function switchSpace(num) {
    if (!state.spaces.includes(num)) return;
    state.currentSpace = num;
    document.querySelectorAll(".wm-space-btn").forEach((b) => {
      b.classList.toggle("active", Number(b.dataset.space) === num);
    });
    state.windows.forEach((w) => {
      w.el.classList.toggle("hidden-space", w.space !== num);
    });
    updateBootVisibility();
  }

  function toggleMission(force) {
    const open = typeof force === "boolean" ? force : !mission.classList.contains("open");
    mission.classList.toggle("open", open);
    if (!open) return;
    const grid = mission.querySelector("#wm-mc-grid");
    const list = Array.from(state.windows.values());
    if (!list.length) {
      grid.innerHTML = `<div style="opacity:.6;font-size:.9rem;">No open windows yet. Launch an app from the Dock below.</div>`;
      return;
    }
    grid.innerHTML = list
      .map(
        (w) => `
        <div class="wm-mc-card" data-wid="${w.id}">
          <div class="wm-mc-tag">Desktop ${w.space}${w.minimized ? " • Minimized" : ""}</div>
          <div style="font-size:1rem;font-weight:800;">${w.icon} ${w.title}</div>
          <div style="font-size:11px;opacity:.6;">App ID: ${w.appId}</div>
        </div>`
      )
      .join("");
    grid.querySelectorAll(".wm-mc-card").forEach((card) => {
      card.onclick = () => {
        toggleMission(false);
        focus(card.dataset.wid);
      };
    });
  }

  function getSnapZone(clientX, clientY) {
    const w = window.innerWidth;
    if (clientY <= 34) return "top";
    if (clientX <= 16) return "left";
    if (clientX >= w - 16) return "right";
    return null;
  }

  function showSnapPreview(zone) {
    if (!zone) {
      snapPreview.style.display = "none";
      return;
    }
    snapPreview.style.display = "block";
    snapPreview.style.top = "30px";
    snapPreview.style.height = "calc(100vh - 30px)";
    if (zone === "left") {
      snapPreview.style.left = "0";
      snapPreview.style.width = "50vw";
    } else if (zone === "right") {
      snapPreview.style.left = "50vw";
      snapPreview.style.width = "50vw";
    } else if (zone === "top") {
      snapPreview.style.left = "0";
      snapPreview.style.width = "100vw";
    }
  }

  function applySnap(win, zone) {
    if (!zone) return;
    if (zone === "top") {
      win.maximized = true;
      win.el.classList.add("maximized");
      return;
    }
    win.maximized = false;
    win.el.classList.remove("maximized");
    win.el.style.top = "30px";
    win.el.style.height = "calc(100vh - 30px)";
    win.el.style.width = "50vw";
    win.el.style.left = zone === "left" ? "0px" : "50vw";
  }

  function attachDragAndResize(win) {
    const bar = win.el.querySelector(".wm-titlebar");
    const grip = win.el.querySelector(".wm-resize");

    bar.addEventListener("pointerdown", (e) => {
      if (e.target.closest(".wm-light")) return;
      focus(win.id);
      if (win.maximized) return;
      const startX = e.clientX;
      const startY = e.clientY;
      const rect = win.el.getBoundingClientRect();
      let activeZone = null;

      bar.setPointerCapture(e.pointerId);
      const onMove = (ev) => {
        const nx = Math.max(0, rect.left + (ev.clientX - startX));
        const ny = Math.max(30, rect.top + (ev.clientY - startY));
        win.el.style.left = nx + "px";
        win.el.style.top = ny + "px";
        activeZone = getSnapZone(ev.clientX, ev.clientY);
        showSnapPreview(activeZone);
      };
      const onUp = () => {
        bar.removeEventListener("pointermove", onMove);
        bar.removeEventListener("pointerup", onUp);
        showSnapPreview(null);
        if (activeZone) applySnap(win, activeZone);
      };
      bar.addEventListener("pointermove", onMove);
      bar.addEventListener("pointerup", onUp);
    });

    bar.addEventListener("dblclick", (e) => {
      if (!e.target.closest(".wm-light")) toggleMaximize(win.id);
    });

    grip.addEventListener("pointerdown", (e) => {
      e.stopPropagation();
      focus(win.id);
      if (win.maximized) return;
      const startX = e.clientX;
      const startY = e.clientY;
      const rect = win.el.getBoundingClientRect();
      grip.setPointerCapture(e.pointerId);
      const onMove = (ev) => {
        const nw = Math.max(280, rect.width + (ev.clientX - startX));
        const nh = Math.max(200, rect.height + (ev.clientY - startY));
        win.el.style.width = nw + "px";
        win.el.style.height = nh + "px";
      };
      const onUp = () => {
        grip.removeEventListener("pointermove", onMove);
        grip.removeEventListener("pointerup", onUp);
      };
      grip.addEventListener("pointermove", onMove);
      grip.addEventListener("pointerup", onUp);
    });
  }

  function register(appId, config) {
    state.registry.set(appId, config);
  }

  function open(appId, opts = {}) {
    // Reuse existing window for same app unless multi is requested
    const existing = Array.from(state.windows.values()).find(
      (w) => w.appId === appId && !opts.multi
    );
    if (existing) {
      focus(existing.id);
      return existing;
    }

    const def = state.registry.get(appId) || {
      title: opts.title || appId.toUpperCase(),
      icon: opts.icon || "◻",
      width: opts.width || 760,
      height: opts.height || 480,
      render: (body) => {
        body.innerHTML = `<div style="padding:28px;opacity:.8;font-size:14px;">
          <h3 style="margin-bottom:6px;">${appId.toUpperCase()} Module Not Loaded Yet</h3>
          <p style="opacity:.75;">Add the corresponding script in <code>static/mega/${appId}.js</code> (Parts 3–5).</p>
        </div>`;
      },
    };

    const id = `win-${appId}-${Date.now()}`;
    const offset = (state.cascade++ % 6) * 26;
    const width = Math.min(window.innerWidth - 28, opts.width || def.width || 760);
    const height = Math.min(window.innerHeight - 100, opts.height || def.height || 480);
    const left = Math.max(12, Math.round((window.innerWidth - width) / 2) + offset - 40);
    const top = Math.max(40, 56 + offset);

    const el = document.createElement("div");
    el.className = "wm-win";
    el.style.width = width + "px";
    el.style.height = height + "px";
    el.style.left = left + "px";
    el.style.top = top + "px";
    el.innerHTML = `
      <div class="wm-titlebar">
        <div class="wm-lights">
          <button class="wm-light close" title="Close"></button>
          <button class="wm-light min" title="Minimize"></button>
          <button class="wm-light max" title="Maximize"></button>
        </div>
        <div class="wm-title">${def.icon || ""} ${opts.title || def.title}</div>
        <div style="width:48px;"></div>
      </div>
      <div class="wm-body"></div>
      <div class="wm-resize"></div>
    `;

    el.addEventListener("pointerdown", () => focus(id));
    el.querySelector(".wm-light.close").onclick = (e) => { e.stopPropagation(); close(id); };
    el.querySelector(".wm-light.min").onclick = (e) => { e.stopPropagation(); minimize(id); };
    el.querySelector(".wm-light.max").onclick = (e) => { e.stopPropagation(); toggleMaximize(id); };

    desktop.appendChild(el);
    const win = {
      id,
      appId,
      title: opts.title || def.title,
      icon: def.icon || "",
      el,
      body: el.querySelector(".wm-body"),
      space: state.currentSpace,
      minimized: false,
      maximized: false,
    };

    state.windows.set(id, win);
    attachDragAndResize(win);
    if (typeof def.render === "function") def.render(win.body, win, opts);
    focus(id);
    updateDockDots();
    return win;
  }

  // --- Built-in Notes App (synced to Part 1 /api/mega/notes) ---
  register("notes", {
    title: "Notes",
    icon: "📝",
    width: 720,
    height: 460,
    render(body) {
      let notes = [];
      let activeId = null;

      body.innerHTML = `
        <div class="wm-notes">
          <div class="wm-notes-side">
            <button class="wm-btn" id="wn-new">+ New Note</button>
            <div id="wn-list" style="display:flex;flex-direction:column;gap:6px;margin-top:4px;"></div>
          </div>
          <div class="wm-notes-edit">
            <input id="wn-title" placeholder="Note title...">
            <textarea id="wn-body" placeholder="Write your note..."></textarea>
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <span id="wn-status" style="font-size:11px;opacity:.6;">Ready</span>
              <div style="display:flex;gap:8px;">
                <button class="wm-btn ghost" id="wn-del">Delete</button>
                <button class="wm-btn" id="wn-save">Save</button>
              </div>
            </div>
          </div>
        </div>
      `;

      const listEl = body.querySelector("#wn-list");
      const titleEl = body.querySelector("#wn-title");
      const bodyEl = body.querySelector("#wn-body");
      const statusEl = body.querySelector("#wn-status");

      const draw = () => {
        listEl.innerHTML = notes
          .map(
            (n) =>
              `<div class="wm-note-item ${n.id === activeId ? "active" : ""}" data-id="${n.id}">${n.title || "Untitled"}</div>`
          )
          .join("");
        listEl.querySelectorAll(".wm-note-item").forEach((item) => {
          item.onclick = () => {
            const n = notes.find((x) => x.id === item.dataset.id);
            if (!n) return;
            activeId = n.id;
            titleEl.value = n.title || "";
            bodyEl.value = n.body || "";
            draw();
          };
        });
      };

      const load = async () => {
        try {
          const r = await fetch("/api/mega/notes");
          const d = await r.json();
          notes = d.notes || [];
          if (notes.length && !activeId) {
            activeId = notes[0].id;
            titleEl.value = notes[0].title || "";
            bodyEl.value = notes[0].body || "";
          }
          draw();
        } catch (_) {
          statusEl.textContent = "Offline (API unavailable)";
        }
      };

      body.querySelector("#wn-new").onclick = () => {
        activeId = null;
        titleEl.value = "";
        bodyEl.value = "";
        titleEl.focus();
        draw();
      };

      body.querySelector("#wn-save").onclick = async () => {
        const payload = {
          id: activeId,
          title: (titleEl.value || "").trim() || "Untitled Note",
          body: bodyEl.value || "",
          tags: [],
        };
        statusEl.textContent = "Saving...";
        try {
          const r = await fetch("/api/mega/notes", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload),
          });
          const d = await r.json();
          if (d.ok && d.note) {
            activeId = d.note.id;
            statusEl.textContent = "Saved!";
            await load();
          }
        } catch (_) {
          statusEl.textContent = "Save failed";
        }
      };

      body.querySelector("#wn-del").onclick = async () => {
        if (!activeId) return;
        await fetch(`/api/mega/notes/${encodeURIComponent(activeId)}`, { method: "DELETE" });
        activeId = null;
        titleEl.value = "";
        bodyEl.value = "";
        await load();
      };

      load();
    },
  });

  // --- Global Keyboard Shortcuts ---
  window.addEventListener("keydown", (e) => {
    if (e.altKey && e.key.toLowerCase() === "m") {
      e.preventDefault();
      toggleMission();
    } else if (e.altKey && ["1", "2", "3"].includes(e.key)) {
      e.preventDefault();
      switchSpace(Number(e.key));
    } else if (e.key === "Escape" && mission.classList.contains("open")) {
      toggleMission(false);
    }
  });

  window.MegaWM = {
    register,
    open,
    close,
    focus,
    minimize,
    toggleMaximize,
    switchSpace,
    toggleMission,
    list: () => Array.from(state.windows.values()),
  };
})();
