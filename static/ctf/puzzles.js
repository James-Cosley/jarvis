/* JARVIS NovaCorp CTF — Part 4/5: Cipher Workbench, Token Lab & Logic Gate Vault */
(function () {
  const container = document.getElementById("view-puzzles");
  if (!container) return;

  if (!document.getElementById("ctf-puzzles-style")) {
    const st = document.createElement("style");
    st.id = "ctf-puzzles-style";
    st.textContent = `
      .pz-wrap{max-width:980px;margin:0 auto;display:flex;flex-direction:column;gap:12px}
      .pz-shell{background:#0a0f18;border:1px solid rgba(255,255,255,.12);border-radius:14px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.45)}
      .pz-tabs{display:flex;align-items:center;gap:6px;padding:8px 12px;background:#131c2e;border-bottom:1px solid rgba(255,255,255,.08);flex-wrap:wrap}
      .pz-tab{border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.05);color:#94a3b8;padding:5px 11px;border-radius:8px;font-size:12px;font-weight:700;cursor:pointer}
      .pz-tab.active{background:#0a84ff;border-color:#0a84ff;color:#fff}
      .pz-pane{display:none;padding:16px;flex-direction:column;gap:14px}
      .pz-pane.active{display:flex}
      .pz-card{background:#0f172a;border:1px solid rgba(255,255,255,.1);border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:10px}
      .pz-card h3{font-size:.98rem;color:#eaf0f8}
      .pz-card p{font-size:.82rem;color:#94a3b8;line-height:1.45}
      .pz-ta{width:100%;min-height:82px;background:#060a10;border:1px solid rgba(255,255,255,.14);border-radius:9px;padding:10px;color:#e2e8f0;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;resize:vertical;outline:none}
      .pz-row{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
      .pz-btn{border:none;border-radius:8px;padding:7px 12px;background:#0a84ff;color:#fff;font-size:12px;font-weight:700;cursor:pointer}
      .pz-btn:hover{filter:brightness(1.08)}
      .pz-btn.sec{background:rgba(255,255,255,.09);color:#eaf0f8;border:1px solid rgba(255,255,255,.12)}
      .pz-btn.ok{background:#30d158;color:#052e16}
      .pz-out{background:#060a10;border:1px solid rgba(255,255,255,.09);border-radius:9px;padding:10px 12px;font-family:ui-monospace,Menlo,monospace;font-size:12.5px;color:#30d158;word-break:break-all;min-height:38px;user-select:all}
      .pz-out.err{color:#ff453a}
      .pz-gates{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin-top:4px}
      .pz-sw{display:flex;align-items:center;justify-content:space-between;padding:10px 12px;border-radius:10px;background:#060a10;border:1px solid rgba(255,255,255,.12);cursor:pointer;font-family:ui-monospace,Menlo,monospace;font-size:13px;font-weight:700;color:#94a3b8}
      .pz-sw.on{border-color:#30d158;color:#30d158;background:rgba(48,209,88,.1)}
      .pz-wire{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 12px;border-radius:10px;background:#090f18;border:1px solid rgba(255,255,255,.08);font-family:ui-monospace,Menlo,monospace;font-size:12px;flex-wrap:wrap}
      .pz-pill{padding:3px 9px;border-radius:999px;font-weight:800;font-size:11px;background:rgba(255,69,58,.18);color:#ff453a}
      .pz-pill.true{background:rgba(48,209,88,.18);color:#30d158}
    `;
    document.head.appendChild(st);
  }

  container.innerHTML = `
    <div class="pz-wrap">
      <div class="pz-shell">
        <div class="pz-tabs">
          <button class="pz-tab active" data-pane="ciphers">Cipher Workbench</button>
          <button class="pz-tab" data-pane="token">Token Lab</button>
          <button class="pz-tab" data-pane="vault">Logic Vault</button>
        </div>

        <div class="pz-pane active" id="pz-pane-ciphers">
          <div class="pz-card">
            <h3>Base64 Encoder / Decoder</h3>
            <p>Paste a Base64 string (like the memo from the NovaCorp blog) to decode it.</p>
            <textarea class="pz-ta" id="pz-b64-in" placeholder="RkxBR3tiYXNlNjRfaXNfbm90X2VuY3J5cHRpb259"></textarea>
            <div class="pz-row">
              <button class="pz-btn" id="pz-b64-dec">Decode</button>
              <button class="pz-btn sec" id="pz-b64-enc">Encode</button>
              <button class="pz-btn sec" id="pz-b64-demo">Load Blog Clue</button>
            </div>
            <div class="pz-out" id="pz-b64-out">Result will appear here...</div>
          </div>

          <div class="pz-card">
            <h3>Caesar Cipher (ROT Shift)</h3>
            <p>Shift letters backward or forward. Classic ROT13 uses shift <strong>13</strong>.</p>
            <textarea class="pz-ta" id="pz-rot-in" placeholder="SYNT{pnrfne_fuvsg_guvegrra}"></textarea>
            <div class="pz-row">
              <label style="font-size:12px;color:#cbd5e1;display:flex;align-items:center;gap:8px;">
                Shift: <strong id="pz-rot-val">13</strong>
                <input type="range" id="pz-rot-shift" min="0" max="25" value="13">
              </label>
              <button class="pz-btn" id="pz-rot-run">Transform</button>
              <button class="pz-btn sec" id="pz-rot-demo">Load Team Clue</button>
            </div>
            <div class="pz-out" id="pz-rot-out">Result will appear here...</div>
          </div>

          <div class="pz-card">
            <h3>Hex ↔ Text Converter</h3>
            <p>Convert pairs of hexadecimal digits (0–9, A–F) into readable ASCII text.</p>
            <textarea class="pz-ta" id="pz-hex-in" placeholder="464c41477b6865785f737065616b735f61736369697d"></textarea>
            <div class="pz-row">
              <button class="pz-btn" id="pz-hex-dec">Hex → Text</button>
              <button class="pz-btn sec" id="pz-hex-enc">Text → Hex</button>
              <button class="pz-btn sec" id="pz-hex-demo">Load Network Clue</button>
            </div>
            <div class="pz-out" id="pz-hex-out">Result will appear here...</div>
          </div>
        </div>

        <div class="pz-pane" id="pz-pane-token">
          <div class="pz-card">
            <h3>Simulated Client Cookie / Token Lab</h3>
            <p>This fictional app trusts a client-side JSON badge to decide your permissions. Edit the payload below to escalate your simulated role from <code>guest</code> to <code>admin</code>, then click <strong>Apply Token</strong>.</p>
            <textarea class="pz-ta" id="pz-tok-in">{\n  "user": "student_analyst",\n  "role": "guest",\n  "lab": "novacorp_sim"\n}</textarea>
            <div class="pz-row">
              <button class="pz-btn ok" id="pz-tok-apply">Apply Token</button>
              <button class="pz-btn sec" id="pz-tok-reset">Reset to Guest</button>
            </div>
            <div class="pz-out" id="pz-tok-out">Current simulated role: guest (Restricted)</div>
          </div>
        </div>

        <div class="pz-pane" id="pz-pane-vault">
          <div class="pz-card">
            <h3>Logic Gate Vault</h3>
            <p>Flip the switches so the final circuit outputs <strong>TRUE</strong>. Equation: <code>(A OR B) AND (C XOR D)</code></p>
            <div class="pz-gates">
              <button class="pz-sw" data-sw="A"><span>Switch A</span><span>0</span></button>
              <button class="pz-sw" data-sw="B"><span>Switch B</span><span>0</span></button>
              <button class="pz-sw" data-sw="C"><span>Switch C</span><span>0</span></button>
              <button class="pz-sw" data-sw="D"><span>Switch D</span><span>0</span></button>
            </div>
            <div class="pz-wire">
              <span>Gate 1: (A OR B)</span>
              <span class="pz-pill" id="pz-g1">FALSE</span>
            </div>
            <div class="pz-wire">
              <span>Gate 2: (C XOR D)</span>
              <span class="pz-pill" id="pz-g2">FALSE</span>
            </div>
            <div class="pz-wire">
              <span>Final: Gate 1 AND Gate 2</span>
              <span class="pz-pill" id="pz-g3">LOCKED</span>
            </div>
            <div class="pz-out" id="pz-vault-out">Vault is locked. Flip the right switches above!</div>
          </div>
        </div>
      </div>
    </div>
  `;

  // Tab Switching
  container.querySelectorAll(".pz-tab").forEach((btn) => {
    btn.onclick = () => {
      const target = btn.dataset.pane;
      container.querySelectorAll(".pz-tab").forEach((b) => b.classList.toggle("active", b === btn));
      container.querySelectorAll(".pz-pane").forEach((p) => p.classList.toggle("active", p.id === "pz-pane-" + target));
    };
  });

  // Base64
  const b64In = container.querySelector("#pz-b64-in");
  const b64Out = container.querySelector("#pz-b64-out");
  container.querySelector("#pz-b64-dec").onclick = () => {
    try {
      b64Out.classList.remove("err");
      b64Out.textContent = atob(b64In.value.trim());
    } catch (_) {
      b64Out.classList.add("err");
      b64Out.textContent = "Invalid Base64 string.";
    }
  };
  container.querySelector("#pz-b64-enc").onclick = () => {
    try {
      b64Out.classList.remove("err");
      b64Out.textContent = btoa(b64In.value);
    } catch (_) {
      b64Out.classList.add("err");
      b64Out.textContent = "Could not encode text.";
    }
  };
  container.querySelector("#pz-b64-demo").onclick = () => {
    b64In.value = "RkxBR3tiYXNlNjRfaXNfbm90X2VuY3J5cHRpb259";
  };

  // Caesar Cipher
  const rotIn = container.querySelector("#pz-rot-in");
  const rotShift = container.querySelector("#pz-rot-shift");
  const rotVal = container.querySelector("#pz-rot-val");
  const rotOut = container.querySelector("#pz-rot-out");
  function runRot() {
    const s = Number(rotShift.value);
    rotVal.textContent = s;
    const text = rotIn.value || "";
    rotOut.textContent = text.replace(/[a-zA-Z]/g, (ch) => {
      const base = ch <= "Z" ? 65 : 97;
      return String.fromCharCode(((ch.charCodeAt(0) - base + s) % 26) + base);
    });
  }
  rotShift.oninput = runRot;
  container.querySelector("#pz-rot-run").onclick = runRot;
  container.querySelector("#pz-rot-demo").onclick = () => {
    rotIn.value = "SYNT{pnrfne_fuvsg_guvegrra}";
    rotShift.value = 13;
    runRot();
  };

  // Hex Converter
  const hexIn = container.querySelector("#pz-hex-in");
  const hexOut = container.querySelector("#pz-hex-out");
  container.querySelector("#pz-hex-dec").onclick = () => {
    const clean = hexIn.value.replace(/[^0-9a-fA-F]/g, "");
    if (!clean || clean.length % 2 !== 0) {
      hexOut.classList.add("err");
      hexOut.textContent = "Invalid hex string (must be an even number of 0-9 / A-F chars).";
      return;
    }
    hexOut.classList.remove("err");
    let out = "";
    for (let i = 0; i < clean.length; i += 2) {
      out += String.fromCharCode(parseInt(clean.slice(i, i + 2), 16));
    }
    hexOut.textContent = out;
  };
  container.querySelector("#pz-hex-enc").onclick = () => {
    hexOut.classList.remove("err");
    hexOut.textContent = Array.from(hexIn.value)
      .map((c) => c.charCodeAt(0).toString(16).padStart(2, "0"))
      .join("");
  };
  container.querySelector("#pz-hex-demo").onclick = () => {
    hexIn.value = "464c41477b6865785f737065616b735f61736369697d";
  };

  // Token Lab
  const tokIn = container.querySelector("#pz-tok-in");
  const tokOut = container.querySelector("#pz-tok-out");
  const defaultTok = `{\n  "user": "student_analyst",\n  "role": "guest",\n  "lab": "novacorp_sim"\n}`;
  container.querySelector("#pz-tok-apply").onclick = () => {
    try {
      const obj = JSON.parse(tokIn.value);
      const role = String(obj.role || "").trim().toLowerCase();
      if (role === "admin") {
        tokOut.classList.remove("err");
        tokOut.textContent = "Admin badge accepted! Flag: FLAG{never_trust_client_cookies}";
      } else {
        tokOut.classList.add("err");
        tokOut.textContent = `Role "${role || "none"}" does not have admin access.`;
      }
    } catch (_) {
      tokOut.classList.add("err");
      tokOut.textContent = "Invalid JSON syntax.";
    }
  };
  container.querySelector("#pz-tok-reset").onclick = () => {
    tokIn.value = defaultTok;
    tokOut.classList.remove("err");
    tokOut.textContent = "Current simulated role: guest (Restricted)";
  };

  // Logic Vault
  const sw = { A: false, B: false, C: false, D: false };
  const g1El = container.querySelector("#pz-g1");
  const g2El = container.querySelector("#pz-g2");
  const g3El = container.querySelector("#pz-g3");
  const vOut = container.querySelector("#pz-vault-out");

  function evalVault() {
    const g1 = sw.A || sw.B;
    const g2 = sw.C !== sw.D;
    const g3 = g1 && g2;
    g1El.textContent = g1 ? "TRUE" : "FALSE";
    g1El.classList.toggle("true", g1);
    g2El.textContent = g2 ? "TRUE" : "FALSE";
    g2El.classList.toggle("true", g2);
    g3El.textContent = g3 ? "UNLOCKED" : "LOCKED";
    g3El.classList.toggle("true", g3);
    vOut.textContent = g3
      ? "Circuit TRUE! Vault unlocked: FLAG{boolean_gates_unlocked}"
      : "Vault is locked. Flip the right switches above!";
  }

  container.querySelectorAll(".pz-sw").forEach((btn) => {
    btn.onclick = () => {
      const k = btn.dataset.sw;
      sw[k] = !sw[k];
      btn.classList.toggle("on", sw[k]);
      btn.querySelectorAll("span")[1].textContent = sw[k] ? "1" : "0";
      evalVault();
    };
  });
})();
