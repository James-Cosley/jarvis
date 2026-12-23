import os
import json
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from PIL import Image, ImageGrab
from google import genai

load_dotenv()

HUD_STATE_FILE = "hud_state.json"
CAPTURE_FILE = "last_hud_capture.png"

app = FastAPI()
client = genai.Client()


class WatchCommand(BaseModel):
    command: str


def update_hud(updates: dict):
    state = {"voice_status": "IDLE", "theme": "cyan"}
    if os.path.exists(HUD_STATE_FILE):
        try:
            with open(HUD_STATE_FILE, "r", encoding="utf-8") as f:
                state.update(json.load(f))
        except Exception:
            pass
    state.update(updates)
    tmp_file = HUD_STATE_FILE + ".tmp"
    try:
        with open(tmp_file, "w", encoding="utf-8") as f:
            json.dump(state, f)
        os.replace(tmp_file, HUD_STATE_FILE)
    except Exception:
        pass


def capture_pc_screen() -> Image.Image:
    screenshot = ImageGrab.grab()
    screenshot.save(CAPTURE_FILE)
    return screenshot


def process_watch_command(user_text: str) -> str:
    lower = user_text.lower()

    if "stealth" in lower or "red" in lower:
        update_hud({"theme": "stealth", "voice_status": "IDLE"})
        return "Engaging stealth mode, sir."
    if "gold" in lower or "mark 42" in lower:
        update_hud({"theme": "gold", "voice_status": "IDLE"})
        return "Switching to Mark 42 gold protocol."
    if "cyan" in lower or "default" in lower or "blue" in lower:
        update_hud({"theme": "cyan", "voice_status": "IDLE"})
        return "Restoring standard cyan telemetry."

    vision_words = ("screen", "capture", "scan", "look", "this", "image", "read", "explain", "monitor")
    if any(w in lower for w in vision_words):
        update_hud({"voice_status": "ANALYZING"})
        img = capture_pc_screen()
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                img,
                f"You are J.A.R.V.I.S. Look at this Windows PC screenshot and answer concisely in 2 spoken sentences: {user_text}",
            ],
        )
        return response.text.strip()

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"You are J.A.R.V.I.S. Answer concisely in 2 spoken sentences: {user_text}",
    )
    return response.text.strip()


@app.get("/", response_class=HTMLResponse)
def watch_ui():
    return """<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
  <title>J.A.R.V.I.S.</title>
  <style>
    body {
      background: #050b14;
      color: #00f0ff;
      font-family: -apple-system, BlinkMacSystemFont, sans-serif;
      margin: 0;
      padding: 10px;
      text-align: center;
    }
    h3 {
      margin: 2px 0 8px 0;
      font-size: 14px;
      letter-spacing: 2px;
      color: #00f0ff;
    }
    input {
      width: 100%;
      box-sizing: border-box;
      padding: 10px;
      font-size: 15px;
      border-radius: 10px;
      border: 1px solid #00f0ff;
      background: #0a1929;
      color: #ffffff;
      margin-bottom: 8px;
    }
    button {
      width: 100%;
      padding: 10px;
      font-size: 15px;
      font-weight: bold;
      border-radius: 10px;
      border: none;
      background: #00f0ff;
      color: #050b14;
      margin-bottom: 6px;
    }
    .row {
      display: flex;
      gap: 6px;
      margin-bottom: 6px;
    }
    .row button {
      font-size: 12px;
      padding: 7px 4px;
    }
    .stealth { background: #ff3b30; color: #fff; }
    .gold { background: #ffcc00; color: #050b14; }
    .scan { background: #bf5af2; color: #fff; font-size: 13px; padding: 8px; }
    #reply {
      background: #0a1929;
      border-left: 3px solid #00f0ff;
      padding: 8px;
      font-size: 14px;
      line-height: 1.35;
      color: #e0f7fa;
      text-align: left;
      border-radius: 6px;
      min-height: 40px;
    }
  </style>
</head>
<body>
  <h3>J.A.R.V.I.S.</h3>
  <input id="cmd" type="text" placeholder="Tap & dictate..." />
  <button onclick="sendCmd()">SEND</button>
  <button class="scan" onclick="quickCmd('Scan my screen and summarize what is open')">SCAN SCREEN</button>
  <div class="row">
    <button class="stealth" onclick="quickCmd('stealth mode')">STEALTH</button>
    <button class="gold" onclick="quickCmd('gold protocol')">GOLD</button>
    <button class="cyan" onclick="quickCmd('cyan default')">CYAN</button>
  </div>
  <div id="reply">Online and ready, sir.</div>

  <script>
    async function quickCmd(text) {
      document.getElementById('cmd').value = text;
      await sendCmd();
    }
    async function sendCmd() {
      const input = document.getElementById('cmd');
      const replyBox = document.getElementById('reply');
      const text = input.value.trim();
      if (!text) return;
      replyBox.innerText = "Processing...";
      try {
        const res = await fetch('/jarvis', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ command: text })
        });
        const data = await res.json();
        replyBox.innerText = data.reply || "No response.";
        input.value = "";
      } catch (e) {
        replyBox.innerText = "Offline: Check PC server & Wi-Fi.";
      }
    }
  </script>
</body>
</html>"""


@app.post("/jarvis")
def handle_watch_command(payload: WatchCommand):
    user_text = payload.command.strip()
    if not user_text:
        return {"reply": "Standing by, sir."}

    update_hud({"voice_status": "SPEAKING"})
    try:
        reply = process_watch_command(user_text)
    except Exception as e:
        reply = f"Apologies sir, I encountered an error: {e}"
    finally:
        update_hud({"voice_status": "IDLE"})

    return {"reply": reply}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
