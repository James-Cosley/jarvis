/* JARVIS NovaCorp CTF — Part 2/5: Fictional Target Website */
(function () {
  const container = document.getElementById("view-target");
  if (!container) return;

  if (!document.getElementById("ctf-target-style")) {
    const st = document.createElement("style");
    st.id = "ctf-target-style";
    st.textContent = `
      .nc-wrap{max-width:980px;margin:0 auto;display:flex;flex-direction:column;gap:14px}
      .nc-browser{background:#0b111c;border:1px solid rgba(255,255,255,.12);border-radius:14px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.45)}
      .nc-bar{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#131c2e;border-bottom:1px solid rgba(255,255,255,.08);flex-wrap:wrap}
      .nc-url{flex:1;min-width:160px;background:#090f18;border:1px solid rgba(255,255,255,.12);border-radius:999px;padding:5px 12px;color:#8fa0b8;font-family:ui-monospace,Menlo,monospace;font-size:12px}
      .nc-nav-btn{border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.06);color:#eaf0f8;border-radius:8px;padding:5px 10px;font-size:11.5px;font-weight:700;cursor:pointer}
      .nc-nav-btn:hover{background:rgba(255,255,255,.14)}
      .nc-nav-btn.active{background:#0a84ff;border-color:#0a84ff;color:#fff}
      .nc-site{padding:24px;min-height:420px;background:linear-gradient(180deg,#0f172a 0%,#0b1220 100%);color:#e2e8f0}
      .nc-hero{padding:28px;border-radius:14px;background:radial-gradient(circle at 80% 20%,rgba(10,132,255,.28),rgba(15,23,42,.92));border:1px solid rgba(255,255,255,.1);margin-bottom:18px}
      .nc-hero h1{font-size:1.75rem;font-weight:800;margin-bottom:6px;letter-spacing:-.02em}
      .nc-hero p{color:#94a3b8;font-size:.92rem;max-width:600px;line-height:1.55}
      .nc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
      .nc-card{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:12px;padding:15px}
      .nc-card h3{font-size:.98rem;margin-bottom:5px}
      .nc-card p{font-size:.82rem;color:#94a3b8;line-height:1.5}
      .nc-tag{display:inline-block;padding:2px 7px;border-radius:999px;font-size:10px;font-weight:800;background:rgba(10,132,255,.2);color:#60a5fa;margin-bottom:7px}
      .nc-note{background:#2d2608;border:1px solid rgba(255,214,10,.35);color:#fde68a;border-radius:10px;padding:10px 12px;font-family:ui-monospace,Menlo,monospace;font-size:12px;margin-top:8px;word-break:break-all}
      .nc-code{background:#070b12;border:1px solid rgba(255,255,255,.1);color:#30d158;border-radius:10px;padding:10px 12px;font-family:ui-monospace,Menlo,monospace;font-size:12px;margin-top:8px;word-break:break-all;user-select:all}
      .nc-form{display:flex;gap:8px;margin-top:12px;max-width:340px}
      .nc-input{flex:1;background:#070b12;border:1px solid rgba(255,255,255,.18);border-radius:9px;padding:8px 12px;color:#fff;font-family:ui-monospace,Menlo,monospace;font-size:13px;outline:none}
      .nc-btn{border:none;border-radius:9px;padding:8px 14px;background:#30d158;color:#052e16;font-weight:800;font-size:12.5px;cursor:pointer}
      .nc-btn:hover{filter:brightness(1.08)}
      .nc-foot{margin-top:24px;padding-top:12px;border-top:1px solid rgba(255,255,255,.08);font-size:11px;color:#64748b;display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px}
    `;
    document.head.appendChild(st);
  }

  // Simulated HTML source exposed to DevTools (Part 3)
  window.NovaCorpSource = `<!DOCTYPE html>
<html>
<head><title>NovaCorp Cloud Systems</title></head>
<body>
  <header><h1>NovaCorp</h1></header>
  <main>
    <section class="hero">Enterprise Cloud Solutions</section>
    <!-- DEV NOTE (remove before launch!):
         Staging health check key: FLAG{view_source_always}
         Also remind IT to update robots.txt before Friday. -->
    <div id="app">Loaded v2.4.1</div>
  </main>
</body>
</html>`;

  const PAGES = {
    home: {
      url: "https://novacorp.local/",
      html: () => `
        <div class="nc-hero">
          <span class="nc-tag">ENTERPRISE CLOUD</span>
          <h1>NovaCorp Cloud Systems</h1>
          <p>Powering fictional next-generation infrastructure, quantum spreadsheets, and overly confident IT interns since 1997.</p>
          <!-- DEV NOTE: FLAG{view_source_always} -->
        </div>
        <div class="nc-grid">
          <div class="nc-card">
            <h3>99.94% Uptime</h3>
            <p>Our backup server only restarts when someone microwaves lunch in the server room.</p>
          </div>
          <div class="nc-card">
            <h3>Zero-Trust* Security</h3>
            <p>*Except for client-side cookies, sticky notes, and comments we forgot to delete.</p>
          </div>
          <div class="nc-card">
            <h3>Developer Portal</h3>
            <p>Tip: Open <strong>DevTools &amp; Terminal</strong> above to inspect the homepage source code and server files.</p>
          </div>
        </div>
      `,
    },
    team: {
      url: "https://novacorp.local/team",
      html: () => `
        <h2 style="font-size:1.3rem;margin-bottom:12px;">Employee Directory</h2>
        <div class="nc-grid">
          <div class="nc-card">
            <span class="nc-tag">CEO</span>
            <h3>Elena Vance</h3>
            <p>Founded NovaCorp after winning a 1997 robotics competition. "1997 is still my favorite year—it's basically the lucky number for everything I build."</p>
          </div>
          <div class="nc-card">
            <span class="nc-tag">IT ADMIN</span>
            <h3>Marcus Chen</h3>
            <p>Left a quick reminder on his digital sticky note (ROT13 scrambled so nobody casually reads it):</p>
            <div class="nc-note">SYNT{pnrfne_fuvsg_guvegrra}</div>
          </div>
          <div class="nc-card">
            <span class="nc-tag">SECURITY</span>
            <h3>Devon Patel</h3>
            <p>Currently investigating why someone keeps dumping old <code>.bak</code> files into the root folder. Check the Terminal with <code>ls -a</code>.</p>
          </div>
        </div>
      `,
    },
    blog: {
      url: "https://novacorp.local/blog",
      html: () => `
        <h2 style="font-size:1.3rem;margin-bottom:12px;">Internal Engineering Blog</h2>
        <div class="nc-card" style="margin-bottom:12px;">
          <span class="nc-tag">POST #104 • IT MEMO</span>
          <h3>Migrating Away from Base64 Passwords</h3>
          <p>Team, reminder that Base64 is encoding, NOT encryption. Someone accidentally pasted this test flag into the staging wiki:</p>
          <div class="nc-code">RkxBR3tiYXNlNjRfaXNfbm90X2VuY3J5cHRpb259</div>
          <p style="margin-top:8px;">Paste that string into <strong>Cipher &amp; Logic Lab → Base64 Decoder</strong> to read it.</p>
        </div>
        <div class="nc-card">
          <span class="nc-tag">POST #102 • OPS</span>
          <h3>Audit Reminder</h3>
          <p>Please review <code>access.log</code> for unusual User-Agent strings and make sure our Network Inspector headers are clean.</p>
        </div>
      `,
    },
    archive: {
      url: "https://novacorp.local/archive",
      html: () => `
        <div class="nc-card" style="max-width:520px;margin:18px auto;">
          <span class="nc-tag">RESTRICTED PORTAL</span>
          <h3>CEO Archive Vault</h3>
          <p>Enter the 4-digit PIN to unlock Elena Vance's archived launch document. (Hint: check her bio on the <strong>Team</strong> page.)</p>
          <form class="nc-form" id="nc-pin-form">
            <input class="nc-input" id="nc-pin-in" maxlength="4" placeholder="4-digit PIN" autocomplete="off">
            <button class="nc-btn" type="submit">Unlock</button>
          </form>
          <div id="nc-pin-out" style="margin-top:12px;font-size:12.5px;"></div>
        </div>
      `,
    },
  };

  let currentPage = "home";

  container.innerHTML = `
    <div class="nc-wrap">
      <div class="nc-browser">
        <div class="nc-bar">
          <div class="nc-url" id="nc-url">https://novacorp.local/</div>
          <button class="nc-nav-btn active" data-page="home">Home</button>
          <button class="nc-nav-btn" data-page="team">Team</button>
          <button class="nc-nav-btn" data-page="blog">Blog</button>
          <button class="nc-nav-btn" data-page="archive">Archive</button>
        </div>
        <div class="nc-site" id="nc-site"></div>
      </div>
    </div>
  `;

  const urlEl = container.querySelector("#nc-url");
  const siteEl = container.querySelector("#nc-site");

  function renderPage(name) {
    currentPage = PAGES[name] ? name : "home";
    const page = PAGES[currentPage];
    urlEl.textContent = page.url;
    container.querySelectorAll(".nc-nav-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.page === currentPage);
    });
    siteEl.innerHTML =
      page.html() +
      `<div class="nc-foot">
        <span>© 2026 NovaCorp (Fictional Offline Simulation)</span>
        <span>All clues stay inside this lab • Happy hunting!</span>
      </div>`;

    const pinForm = siteEl.querySelector("#nc-pin-form");
    if (pinForm) {
      pinForm.onsubmit = (e) => {
        e.preventDefault();
        const val = (siteEl.querySelector("#nc-pin-in").value || "").trim();
        const out = siteEl.querySelector("#nc-pin-out");
        if (val === "1997") {
          out.innerHTML = `<div class="nc-code">Access Granted! Archive Key: FLAG{novacorp_pwned_safely}</div>`;
        } else {
          out.innerHTML = `<span style="color:#ff453a;font-weight:700;">Access Denied. Try checking the CEO's bio.</span>`;
        }
      };
    }
  }

  container.querySelectorAll(".nc-nav-btn").forEach((btn) => {
    btn.onclick = () => renderPage(btn.dataset.page);
  });

  window.NovaCorpTarget = { navigate: renderPage, current: () => currentPage };
  renderPage("home");
})();
