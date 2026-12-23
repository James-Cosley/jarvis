import os
import re
import time
import random
import datetime
import threading
import requests
import wikipedia
from ddgs import DDGS
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from google import genai
import uvicorn

# Replace with your rotated Gemini API key
GEMINI_API_KEY = os.environ.get("AQ.Ab8RN6I7XFjAC-p3pamMLxJXRaAOraqGEcT3LVIF5ng7iDVV6A", "AQ.Ab8RN6I7XFjAC-p3pamMLxJXRaAOraqGEcT3LVIF5ng7iDVV6A")

app = FastAPI()


class CommandRequest(BaseModel):
    text: str


class ChromebookJarvis:
    def __init__(self):
        self.ai = genai.Client(api_key=GEMINI_API_KEY)
        self.chat_history = []
        self.timer_end = 0
        self.timer_name = ""
        self.active_alarms = []
        self.recipe_step = -1
        self.theme = "cyan"
        self.sourdough_steps = [
            "Would you like me to read the instructions for your sourdough bread, Sir?",
            "The first step is to grab 165g starter, 400g water, 650g flour and 20g salt.",
            "Mix the water and starter, then mix in flour and salt.",
            "Stretch and fold 3 times every 20 to 30 minutes and let it sit overnight.",
            "Good morning, Sir. Preheat the oven to 450 and let the dough sit for 20 minutes to an hour.",
            "Score it and cook it for 30 minutes with the lid on and 25 with it off, Sir.",
        ]
        self.spanish_1b_cards = [
            ("La tarea", "Homework"),
            ("La prueba", "Quiz"),
            ("Aprender", "To learn"),
            ("Comprender", "To understand"),
            ("Contestar", "To answer"),
            ("Preguntar", "To ask"),
        ]

    def think(self, text: str) -> dict:
        msg = text.strip()
        low = msg.lower()
        open_url = None

        if "hello" in low:
            reply = "Hello Sir, how can I help?"

        elif "translate" in low:
            prompt = (
                f"Translate the following text to English, or if it is already English, "
                f"translate it to Spanish: {msg}. Return only the translation."
            )
            res = self.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            reply = res.text.replace("*", "").strip()

        elif "search for" in low or "look up" in low:
            query = re.sub(r"(search for|look up)", "", msg, flags=re.IGNORECASE).strip()
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=2))
            context = "\n".join([f"{r['title']}: {r['body']}" for r in results])
            prompt = f"Summarize these search results for '{query}' in a concise British tone, addressing me as Sir: {context}"
            res = self.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            reply = res.text.replace("*", "").strip()

        elif "spanish flashcard" in low:
            card = random.choice(self.spanish_1b_cards)
            reply = f"What is the English translation for {card[0]}? (The answer is {card[1]})"

        elif "roll a die" in low:
            reply = f"You rolled a {random.randint(1, 6)}, Sir."

        elif "what is the time" in low:
            now = datetime.datetime.now().strftime("%I:%M %p")
            reply = f"The current time is {now}, Sir."

        elif "what is the date" in low or "today's date" in low:
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            reply = f"Today's date is {today}, Sir."

        elif "search youtube for" in low:
            query = low.split("search youtube for ", 1)[-1]
            open_url = f"https://youtube.com/results?search_query={query}"
            reply = f"Searching YouTube for {query}, Sir."

        elif "open youtube" in low:
            open_url = "https://youtube.com"
            reply = "Opening YouTube, Sir."

        elif "open gmail" in low:
            open_url = "https://mail.google.com"
            reply = "Opening Gmail, Sir."

        elif "open duolingo" in low:
            open_url = "https://duolingo.com"
            reply = "Opening Duolingo, Sir."

        elif "search wikipedia for" in low:
            query = low.split("search wikipedia for ", 1)[-1]
            try:
                reply = wikipedia.summary(query, sentences=2)
            except Exception:
                reply = "Sorry Sir, I couldn't find a clear Wikipedia article for that."

        elif "what is the weather" in low or "what's the weather" in low:
            reply = requests.get("https://wttr.in/?format=3", timeout=5).text.strip()

        elif "set alarm for" in low:
            time_part = re.search(r"\d{1,2}:\d{2}", msg)
            if not time_part:
                reply = "I couldn't identify the time, Sir."
            else:
                time_str = time_part.group()
                name = msg.split("named")[-1].strip() if "named" in low else "alarm"
                self.active_alarms.append({"time": time_str, "name": name})
                reply = f"Alarm set for {time_str} named {name}, Sir."

        elif "set a timer for" in low:
            raw = low.split("set a timer for ", 1)[-1]
            name = "timer"
            for kw in [" called ", " named "]:
                if kw in raw:
                    raw, name = raw.split(kw, 1)
                    name = f"{name.strip()} timer"
                    break
            words_to_nums = {
                "a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4,
                "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
                "ten": 10, "fifteen": 15, "twenty": 20, "thirty": 30,
                "forty-five": 45, "sixty": 60,
            }
            parts = raw.split()
            try:
                amount = float(words_to_nums.get(parts[0], parts[0]))
                unit = parts[1] if len(parts) > 1 else "seconds"
                mult = 60 if "minute" in unit else 3600 if "hour" in unit else 1
                self.timer_name = name
                self.timer_end = time.time() + (amount * mult)
                reply = f"{name.capitalize()} set for {parts[0]} {unit}, Sir."
            except Exception:
                reply = "I didn't catch the timer duration, Sir."

        elif "cancel timer" in low or "stop timer" in low:
            if self.timer_end > time.time():
                label = self.timer_name or "timer"
                self.timer_end = 0
                self.timer_name = ""
                reply = f"Your {label} has been cancelled, Sir."
            else:
                reply = "There is no timer running at the present, Sir."

        elif "check timer" in low or "how much time" in low:
            if self.timer_end > time.time():
                rem = int(self.timer_end - time.time())
                mins, secs = divmod(rem, 60)
                reply = f"You have {mins} minutes and {secs} seconds remaining on your {self.timer_name}, Sir."
            else:
                reply = "There is no timer running at the present, Sir."

        elif "sourdough recipe" in low:
            self.recipe_step = 0
            reply = self.sourdough_steps[0]

        elif self.recipe_step >= 0 and any(w in low for w in ["yes", "okay", "next", "good morning", "done"]):
            self.recipe_step += 1
            if self.recipe_step < len(self.sourdough_steps):
                reply = self.sourdough_steps[self.recipe_step]
            else:
                self.recipe_step = -1
                reply = "That is the final step, Sir. Enjoy your sourdough!"

        elif "what's today's schedule" in low:
            schedules = {
                "Sunday": "Today, you have church, make sourdough and have to go on a 3 mile run.",
                "Monday": "Today, you have to go on a long run, finish and feed the sourdough, and do school work.",
                "Tuesday": "Today, you have a hard run and have to go to school.",
                "Wednesday": "Today, you have to feed your sourdough, go on an easy run and go to school.",
                "Thursday": "Today, you have to make sourdough bread, go on a hard run, go to youth group and school.",
                "Friday": "Today, you have late start, have to finish and feed the sourdough and have to go on an easy run.",
                "Saturday": "Today, you have to go on a long run.",
            }
            reply = schedules.get(datetime.datetime.now().strftime("%A"), "No schedule found, Sir.")

        elif "stealth mode" in low or "crimson mode" in low:
            self.theme = "stealth"
            reply = "Engaging stealth crimson HUD palette, Sir."

        elif "gold mode" in low or "mark 42" in low:
            self.theme = "gold"
            reply = "Switching to Mark 42 gold telemetry, Sir."

        elif "cyan mode" in low or "standard hud" in low:
            self.theme = "cyan"
            reply = "Restoring standard Mark 7 cyan interface, Sir."

        else:
            self.chat_history.append(f"User: {msg}")
            recent = "\n".join(self.chat_history[-6:])
            prompt = (
                "You are J.A.R.V.I.S., a concise, polite British AI assistant. "
                "Address the user as Sir. Respond in 1 to 3 spoken sentences with no markdown symbols.\n"
                f"{recent}\nJARVIS:"
            )
            res = self.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            reply = res.text.replace("*", "").strip()
            self.chat_history.append(f"JARVIS: {reply}")

        return {
            "reply": reply,
            "theme": self.theme,
            "timer_end": self.timer_end,
            "timer_name": self.timer_name,
            "alarms": self.active_alarms,
            "open_url": open_url,
        }


jarvis = ChromebookJarvis()

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>J.A.R.V.I.S. // CHROMEBOOK HUD</title>
<style>
  :root {
    --accent: #00f0ff;
    --glow: rgba(0, 240, 255, 0.25);
    --bg: #050a12;
    --panel: rgba(10, 22, 38, 0.85);
  }
  body.stealth { --accent: #ff2a4b; --glow: rgba(255, 42, 75, 0.25); --bg: #120508; --panel: rgba(34, 10, 16, 0.85); }
  body.gold { --accent: #ffc400; --glow: rgba(255, 196, 0, 0.25); --bg: #120e04; --panel: rgba(34, 26, 8, 0.85); }

  * { box-sizing: border-box; font-family: 'Segoe UI', system-ui, sans-serif; }
  body {
    margin: 0; background: var(--bg); color: #e6f7ff;
    display: grid; grid-template-columns: 280px 1fr 280px; height: 100vh; gap: 14px; padding: 14px;
    transition: background 0.4s;
  }
  .panel {
    background: var(--panel); border: 1px solid var(--accent);
    box-shadow: 0 0 18px var(--glow); border-radius: 12px; padding: 16px;
    display: flex; flex-direction: column; gap: 12px; overflow-y: auto;
  }
  h2 { margin: 0; font-size: 14px; letter-spacing: 2px; color: var(--accent); text-transform: uppercase; }
  .center { justify-content: space-between; align-items: center; text-align: center; }
  .arc-reactor {
    width: 150px; height: 150px; border-radius: 50%;
    border: 4px solid var(--accent); box-shadow: 0 0 35px var(--glow), inset 0 0 25px var(--glow);
    display: flex; align-items: center; justify-content: center; cursor: pointer;
    font-weight: bold; letter-spacing: 2px; color: var(--accent); user-select: none;
    transition: transform 0.2s;
  }
  .arc-reactor.listening { transform: scale(1.08); animation: pulse 1s infinite; }
  @keyframes pulse { 0%,100% { box-shadow: 0 0 25px var(--accent); } 50% { box-shadow: 0 0 55px var(--accent); } }

  #log {
    width: 100%; flex: 1; background: rgba(0,0,0,0.45); border: 1px solid rgba(255,255,255,0.1);
    border-radius: 8px; padding: 12px; text-align: left; overflow-y: auto; font-size: 14px;
  }
  .msg-user { color: #8ab4f8; margin-bottom: 6px; }
  .msg-jarvis { color: var(--accent); margin-bottom: 12px; }

  .input-row { display: flex; width: 100%; gap: 8px; }
  input {
    flex: 1; padding: 10px 12px; border-radius: 8px; border: 1px solid var(--accent);
    background: rgba(0,0,0,0.6); color: #fff; outline: none;
  }
  button {
    background: transparent; border: 1px solid var(--accent); color: var(--accent);
    padding: 9px 12px; border-radius: 8px; cursor: pointer; font-weight: 600; text-align: left;
    transition: background 0.2s, color 0.2s;
  }
  button:hover { background: var(--accent); color: #000; }
  .stat-box { background: rgba(0,0,0,0.4); padding: 10px; border-radius: 8px; border-left: 3px solid var(--accent); font-size: 13px; }
</style>
</head>
<body>
  <div class="panel">
    <h2>Quick Commands</h2>
    <button onclick="sendCmd(&quot;What's today's schedule?&quot;)">Today's Schedule</button>
    <button onclick="sendCmd('What is the weather?')">Local Weather</button>
    <button onclick="sendCmd('Sourdough recipe')">Sourdough Recipe</button>
    <button onclick="sendCmd('Spanish flashcard')">Spanish 1B Flashcard</button>
    <button onclick="sendCmd('Set a timer for 10 minutes')">10-Min Timer</button>
    <button onclick="sendCmd('Roll a die')">Roll a Die</button>
    <h2>HUD Themes</h2>
    <button onclick="sendCmd('Cyan mode')">Mark 7 Cyan</button>
    <button onclick="sendCmd('Gold mode')">Mark 42 Gold</button>
    <button onclick="sendCmd('Stealth mode')">Stealth Crimson</button>
  </div>

  <div class="panel center">
    <h2>J.A.R.V.I.S. // CHROMEOS INTERFACE</h2>
    <div id="reactor" class="arc-reactor" onclick="toggleMic()">TAP TO SPEAK</div>
    <div id="log"><div class="msg-jarvis">J.A.R.V.I.S.: Online and ready, Sir.</div></div>
    <form class="input-row" onsubmit="event.preventDefault(); sendInput();">
      <input id="cmdInput" placeholder="Enter command (e.g., Search Wikipedia for Mars)..." autocomplete="off">
      <button type="submit">SEND</button>
    </form>
  </div>

  <div class="panel">
    <h2>Telemetry</h2>
    <div class="stat-box" id="clockBox">Time: --:--</div>
    <div class="stat-box" id="timerBox">Active Timer: None</div>
    <div class="stat-box" id="alarmBox">Alarms: None</div>
    <div class="stat-box">Voice Synthesis: <button style="padding:3px 8px;margin-left:6px;" onclick="toggleVoice()" id="voiceBtn">ON</button></div>
  </div>

<script>
  let voiceEnabled = true;
  let timerEnd = 0;
  let timerName = "";
  let alarms = [];

  function toggleVoice() {
    voiceEnabled = !voiceEnabled;
    document.getElementById("voiceBtn").innerText = voiceEnabled ? "ON" : "OFF";
  }

  function speak(text) {
    if (!voiceEnabled || !("speechSynthesis" in window)) return;
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(text);
    const voices = window.speechSynthesis.getVoices();
    const uk = voices.find(v => v.lang.includes("en-GB"));
    if (uk) utter.voice = uk;
    window.speechSynthesis.speak(utter);
  }

  function appendLog(cls, prefix, text) {
    const log = document.getElementById("log");
    const div = document.createElement("div");
    div.className = cls;
    div.textContent = `${prefix}: ${text}`;
    log.appendChild(div);
    log.scrollTop = log.scrollHeight;
  }

  async function sendCmd(text) {
    if (!text.trim()) return;
    appendLog("msg-user", "Sir", text);
    const res = await fetch("/command", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text })
    });
    const data = await res.json();
    appendLog("msg-jarvis", "J.A.R.V.I.S.", data.reply);
    speak(data.reply);

    document.body.className = data.theme === "cyan" ? "" : data.theme;
    timerEnd = data.timer_end || 0;
    timerName = data.timer_name || "";
    alarms = data.alarms || [];
    document.getElementById("alarmBox").innerText = "Alarms: " + (alarms.length ? alarms.map(a => `${a.name} (${a.time})`).join(", ") : "None");

    if (data.open_url) window.open(data.open_url, "_blank");
  }

  function sendInput() {
    const inp = document.getElementById("cmdInput");
    sendCmd(inp.value);
    inp.value = "";
  }

  function toggleMic() {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) { alert("Speech recognition not supported in this browser."); return; }
    const rec = new SR();
    const reactor = document.getElementById("reactor");
    reactor.classList.add("listening");
    reactor.innerText = "LISTENING...";
    rec.onresult = (e) => sendCmd(e.results[0][0].transcript);
    rec.onend = () => { reactor.classList.remove("listening"); reactor.innerText = "TAP TO SPEAK"; };
    rec.start();
  }

  setInterval(() => {
    const now = new Date();
    document.getElementById("clockBox").innerText = "Time: " + now.toLocaleTimeString();
    const rem = Math.round(timerEnd - Date.now() / 1000);
    if (rem > 0) {
      const m = Math.floor(rem / 60), s = rem % 60;
      document.getElementById("timerBox").innerText = `${timerName}: ${m}m ${s}s`;
    } else if (timerEnd > 0) {
      timerEnd = 0;
      document.getElementById("timerBox").innerText = "Active Timer: None";
      speak(`Your ${timerName} is up, Sir.`);
    }
  }, 1000);
</script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def index():
    return HTML_PAGE


@app.post("/command")
def command(req: CommandRequest):
    return jarvis.think(req.text)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)