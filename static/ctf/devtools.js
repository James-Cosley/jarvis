/* JARVIS NovaCorp CTF — Part 3/5: DevTools & Simulated Terminal */
(function () {
  const container = document.getElementById("view-devtools");
  if (!container) return;

  if (!document.getElementById("ctf-devtools-style")) {
    const st = document.createElement("style");
    st.id = "ctf-devtools-style";
    st.textContent = `
      .dt-wrap{max-width:980px;margin:0 auto;display:flex;flex-direction:column;gap:12px;height:100%}
      .dt-shell{display:flex;flex-direction:column;background:#0a0f18;border:1px solid rgba(255,255,255,.12);border-radius:14px;overflow:hidden;min-height:460px;box-shadow:0 18px 40px rgba(0,0,0,.45)}
      .dt-tabs{display:flex;align-items:center;gap:6px;padding:8px 12px;background:#131c2e;border-bottom:1px solid rgba(255,255,255,.08);flex-wrap:wrap}
      .dt-tab{border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.05);color:#94a3b8;padding:5px 11px;border-radius:8px;font-size:12px;font-weight:700;cursor:pointer}
      .dt-tab.active{background:#0a84ff;border-color:#0a84ff;color:#fff}
      .dt-pane{display:none;flex:1;padding:14px;overflow:auto;min-height:380px}
      .dt-pane.active{display:flex;flex-direction:column;gap:10px}
      .dt-code{background:#060a10;border:1px solid rgba(255,255,255,.08);border-radius:10px;padding:12px;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;line-height:1.6;color:#cbd5e1;white-space:pre-wrap;word-break:break-word;overflow-x:auto}
      .dt-cmt{color:#30d158;font-weight:700}
      .dt-net-row{display:grid;grid-template-columns:68px 1fr 70px;gap:10px;align-items:center;padding:9px 12px;border-radius:9px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);cursor:pointer;font-family:ui-monospace,Menlo,monospace;font-size:12px}
      .dt-net-row:hover,.dt-net-row.sel{background:rgba(10,132,255,.14);border-color:rgba(10,132,255,.45)}
      .dt-status-ok{color:#30d158;font-weight:700}
      .dt-status-warn{color:#ffd60a;font-weight:700}
      .dt-term{flex:1;background:#05080d;border:1px solid rgba(255,255,255,.09);border-radius:10px;padding:12px;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;line-height:1.55;color:#d1fae5;overflow-y:auto;min-height:310px;max-height:420px;white-space:pre-wrap;word-break:break-word}
      .dt-prompt-row{display:flex;align-items:center;gap:8px;background:#090f18;border:1px solid rgba(255,255,255,.14);border-radius:10px;padding:7px 12px}
      .dt-ps{color:#30d158;font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:700;white-space:nowrap}
      .dt-in{flex:1;background:transparent;border:none;color:#fff;font-family:ui-monospace,Menlo,monospace;font-size:12.5px;outline:none}
      .dt-chip-row{display:flex;gap:6px;flex-wrap:wrap}
      .dt-chip{border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.05);color:#cbd5e1;border-radius:999px;padding:3px 10px;font-size:11px;font-family:ui-monospace,Menlo,monospace;cursor:pointer}
      .dt-chip:hover{background:rgba(255,255,255,.14)}
    `;
    document.head.appendChild(st);
  }

  // Fictional offline filesystem for the Terminal
  const FS = {
    "robots.txt": {
      hidden: false,
      content: `User-agent: *\nDisallow: /archive\nDisallow: /staging-secret/\n# Note: staging flag -> FLAG{robots_tell_secrets}\n`,
    },
    "readme.txt": {
      hidden: false,
      content: `NovaCorp Ops Shell (Simulated)\nRun 'ls -a' to see hidden files, 'cat <file>' to read, or 'grep FLAG access.log' to search logs.\n`,
    },
    "access.log": {
      hidden: false,
      content: [
        `10.0.4.12 - - [23/Dec/2026:23:54:01 +0000] "GET / HTTP/1.1" 200 4120 "Mozilla/5.0"`,
        `10.0.4.19 - - [23/Dec/2026:23:55:14 +0000] "GET /blog HTTP/1.1" 200 2890 "NovaBrowser/2.1"`,
        `10.0.4.27 - - [23/Dec/2026:23:58:42 +0000] "GET /archive HTTP/1.1" 403 312 "curl/8.4.0"`,
        `10.0.4.99 - - [24/Dec/2026:00:01:09 +0000] "GET /health HTTP/1.1" 200 128 "AuditBot/1.0 (FLAG{logs_never_lie})"`,
        `10.0.4.12 - - [24/Dec/2026:00:02:15 +0000] "GET /team HTTP/1.1" 200 3510 "Mozilla/5.0"`,
      ].join("\n"),
    },
    ".config.bak": {
      hidden: true,
      content: `# Old staging config backup (TODO: delete this!)\nAPP_ENV=staging\nDEBUG=true\nLEGACY_KEY=FLAG{clean_up_old_backups}\n`,
    },
  };

  // Simulated Network Inspector entries
  const NET_LOG = [
    {
      method: "GET",
      url: "https://novacorp.local/",
      status: 200,
      headers: "Content-Type: text/html; charset=utf-8\nServer: NovaCloud/2.4",
      body: "<!-- HTML document loaded. Check the Source Inspector tab for full DOM. -->",
    },
    {
      method: "GET",
      url: "https://novacorp.local/api/v1/telemetry",
      status: 200,
      headers: "Content-Type: application/json\nX-Nova-Trace: hex-encoded",
      body: JSON.stringify(
        {
          ok: true,
          uptime: "99.94%",
          hex_payload: "464c41477b6865785f737065616b735f61736369697d",
          note: "Decode hex_payload in Cipher & Logic Lab -> Hex to Text.",
        },
        null,
        2
      ),
    },
    {
      method: "GET",
      url: "https://novacorp.local/archive",
      status: 403,
      headers: "Content-Type: application/json\nX-Auth-Required: PIN-4",
      body: JSON.stringify(
        { ok: false, error: "Forbidden", hint: "Visit Target Site -> Team to find the CEO's favorite year." },
        null,
        2
      ),
    },
  ];

  const esc = (s) =>
    String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");

  container.innerHTML = `
    <div class="dt-wrap">
      <div class="dt-shell">
        <div class="dt-tabs">
          <button class="dt-tab active" data-pane="source">Source Inspector</button>
          <button class="dt-tab" data-pane="network">Network Inspector</button>
          <button class="dt-tab" data-pane="terminal">Terminal</button>
        </div>

        <div class="dt-pane active" id="dt-pane-source">
          <div style="font-size:12px;color:#94a3b8;">Inspecting simulated HTML source for <code>https://novacorp.local/</code></div>
          <pre class="dt-code" id="dt-source-code"></pre>
        </div>

        <div class="dt-pane" id="dt-pane-network">
          <div style="font-size:12px;color:#94a3b8;">Click any simulated request to view response headers and JSON body.</div>
          <div id="dt-net-list" style="display:flex;flex-direction:column;gap:6px;"></div>
          <pre class="dt-code" id="dt-net-detail" style="margin-top:4px;"></pre>
        </div>

        <div class="dt-pane" id="dt-pane-terminal">
          <div class="dt-chip-row">
            <button class="dt-chip" data-cmd="help">help</button>
            <button class="dt-chip" data-cmd="ls -a">ls -a</button>
            <button class="dt-chip" data-cmd="cat robots.txt">cat robots.txt</button>
            <button class="dt-chip" data-cmd="grep FLAG access.log">grep FLAG access.log</button>
            <button class="dt-chip" data-cmd="cat .config.bak">cat .config.bak</button>
          </div>
          <div class="dt-term" id="dt-term-out">NovaCorp Simulated Terminal v1.0\nType 'help' to see available commands.\n</div>
          <div class="dt-prompt-row">
            <span class="dt-ps">analyst@novacorp:~$</span>
            <input class="dt-in" id="dt-term-in" placeholder="Enter command..." autocomplete="off" spellcheck="false">
          </div>
        </div>
      </div>
    </div>
  `;

  // Populate Source Inspector with highlighted comments
  const rawSrc =
    window.NovaCorpSource ||
    "<!-- No target source found. Reload /ctf to load target_site.js -->";
  const formattedSrc = esc(rawSrc).replace(
    /(&lt;!--[\s\S]*?--&gt;)/g,
    `<span class="dt-cmt">$1</span>`
  );
  container.querySelector("#dt-source-code").innerHTML = formattedSrc;

  // Populate Network Inspector
  const netList = container.querySelector("#dt-net-list");
  const netDetail = container.querySelector("#dt-net-detail");
  function selectNet(idx) {
    const item = NET_LOG[idx];
    if (!item) return;
    netList.querySelectorAll(".dt-net-row").forEach((el, i) => {
      el.classList.toggle("sel", i === idx);
    });
    netDetail.textContent =
      `// ${item.method} ${item.url}  [${item.status}]\n\n` +
      `--- Headers ---\n${item.headers}\n\n` +
      `--- Body ---\n${item.body}`;
  }
  netList.innerHTML = NET_LOG.map(
    (r, i) => `
      <div class="dt-net-row" data-idx="${i}">
        <span style="color:#60a5fa;font-weight:700;">${r.method}</span>
        <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${esc(r.url)}</span>
        <span class="${r.status < 400 ? "dt-status-ok" : "dt-status-warn"}" style="text-align:right;">${r.status}</span>
      </div>`
  ).join("");
  netList.querySelectorAll(".dt-net-row").forEach((el) => {
    el.onclick = () => selectNet(Number(el.dataset.idx));
  });
  selectNet(1);

  // Tab Switching
  container.querySelectorAll(".dt-tab").forEach((btn) => {
    btn.onclick = () => {
      const target = btn.dataset.pane;
      container.querySelectorAll(".dt-tab").forEach((b) => b.classList.toggle("active", b === btn));
      container.querySelectorAll(".dt-pane").forEach((p) => p.classList.toggle("active", p.id === "dt-pane-" + target));
    };
  });

  // Simulated Terminal Engine
  const termOut = container.querySelector("#dt-term-out");
  const termIn = container.querySelector("#dt-term-in");
  const cmdHist = [];
  let hIdx = 0;

  function println(text) {
    termOut.textContent += text + "\n";
    termOut.scrollTop = termOut.scrollHeight;
  }

  function runCmd(raw) {
    const line = (raw || "").trim();
    if (!line) return;
    cmdHist.push(line);
    hIdx = cmdHist.length;
    println(`analyst@novacorp:~$ ${line}`);

    const parts = line.split(/\s+/);
    const cmd = parts[0].toLowerCase();
    const args = parts.slice(1);

    if (cmd === "help") {
      println(
        [
          "Available commands:",
          "  ls [-a]             List files (-a includes hidden files)",
          "  cat <file>          Print a file's contents",
          "  grep <term> <file>  Search lines matching <term> inside <file>",
          "  pwd                 Print working directory",
          "  whoami              Show current simulated user",
          "  clear               Clear terminal output",
        ].join("\n")
      );
    } else if (cmd === "clear") {
      termOut.textContent = "";
    } else if (cmd === "pwd") {
      println("/var/www/novacorp");
    } else if (cmd === "whoami") {
      println("analyst");
    } else if (cmd === "ls") {
      const showAll = args.includes("-a") || args.includes("-la") || args.includes("-al");
      const names = Object.keys(FS).filter((n) => showAll || !FS[n].hidden);
      println(names.join("  "));
    } else if (cmd === "cat") {
      const fname = args[0];
      if (!fname) {
        println("Usage: cat <file>");
      } else if (!FS[fname]) {
        println(`cat: ${fname}: No such file`);
      } else {
        println(FS[fname].content.trimEnd());
      }
    } else if (cmd === "grep") {
      const term = args[0];
      const fname = args[1];
      if (!term || !fname) {
        println("Usage: grep <term> <file>");
      } else if (!FS[fname]) {
        println(`grep: ${fname}: No such file`);
      } else {
        const hits = FS[fname].content
          .split("\n")
          .filter((l) => l.toLowerCase().includes(term.toLowerCase()));
        println(hits.length ? hits.join("\n") : `(no matches for "${term}")`);
      }
    } else {
      println(`bash: ${cmd}: command not found (try 'help')`);
    }
  }

  termIn.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      runCmd(termIn.value);
      termIn.value = "";
    } else if (e.key === "ArrowUp") {
      if (hIdx > 0) {
        hIdx--;
        termIn.value = cmdHist[hIdx] || "";
      }
      e.preventDefault();
    } else if (e.key === "ArrowDown") {
      if (hIdx < cmdHist.length - 1) {
        hIdx++;
        termIn.value = cmdHist[hIdx] || "";
      } else {
        hIdx = cmdHist.length;
        termIn.value = "";
      }
    }
  });

  container.querySelectorAll(".dt-chip").forEach((chip) => {
    chip.onclick = () => runCmd(chip.dataset.cmd);
  });
})();
