import os
import re
import time
import base64
import random
import datetime
import requests
import wikipedia
import yt_dlp
from ddgs import DDGS
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from google import genai
from google.genai import types
import uvicorn

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_NEW_GEMINI_API_KEY")

app = FastAPI()


class CommandRequest(BaseModel):
    text: str


class VisionRequest(BaseModel):
    image_b64: str
    prompt: str = "Describe what is on my Chromebook screen concisely in 1 to 3 spoken sentences for Sir without markdown symbols."


class ChromebookJarvis:
    def __init__(self):
        self.ai = genai.Client(api_key=GEMINI_API_KEY)
        self.chat_history = []
        self.timer_end = 0
        self.timer_name = ""
        self.active_alarms = []
        self.recipe_step = -1
        self.theme = "cyan"
        self.music_volume = 80
        self.now_playing = ""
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

    def _search_youtube_id(self, query: str):
        ydl_opts = {
            "quiet": True,
            "noplaylist": True,
            "extract_flat": True,
            "default_search": "ytsearch1",
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(query, download=False)
            entry = info["entries"][0] if "entries" in info and info["entries"] else info
            return entry.get("id"), entry.get("title", query)

    def think(self, text: str) -> dict:
        msg = text.strip()
        low = msg.lower()
        open_url = None
        music_action = None
        copy_text = None

        if low.startswith("play ") or "play music" in low:
            query = "lofi hip hop radio" if low == "play music" else re.sub(r"^play\s+", "", msg, flags=re.IGNORECASE).strip()
            try:
                vid_id, title = self._search_youtube_id(query)
                if vid_id:
                    self.now_playing = title
                    music_action = {"type": "play", "video_id": vid_id, "title": title, "volume": self.music_volume}
                    reply = f"Playing {title} on your Chromebook, Sir."
                else:
                    reply = f"Sorry Sir, I couldn't find a playable track for {query}."
            except Exception:
                reply = "Sorry Sir, I ran into an error searching YouTube."

        elif "pause music" in low or low == "pause":
            music_action = {"type": "pause"}
            reply = "Music paused, Sir."

        elif "resume music" in low or low == "resume":
            music_action = {"type": "resume"}
            reply = "Resuming playback, Sir."

        elif "stop music" in low:
            self.now_playing = ""
            music_action = {"type": "stop"}
            reply = "Music stopped, Sir."

        elif "what is playing" in low or "now playing" in low:
            if self.now_playing:
                reply = f"Currently playing {self.now_playing} at {self.music_volume} percent volume, Sir."
            else:
                reply = "Nothing is currently playing, Sir."

        elif "what is the volume" in low:
            reply = f"The music volume is currently at {self.music_volume} percent, Sir."

        elif "volume" in low and re.search(r"\d+", low):
            level = max(0, min(100, int(re.search(r"\d+", low).group())))
            self.music_volume = level
            music_action = {"type": "volume", "volume": level}
            reply = f"Music volume set to {level} percent, Sir."

        elif "volume up" in low or "turn it up" in low:
            self.music_volume = min(100, self.music_volume + 15)
            music_action = {"type": "volume", "volume": self.music_volume}
            reply = f"Volume increased to {self.music_volume} percent, Sir."

        elif "volume down" in low or "turn it down" in low:
            self.music_volume = max(0, self.music_volume - 15)
            music_action = {"type": "volume", "volume": self.music_volume}
            reply = f"Volume lowered to {self.music_volume} percent, Sir."

        elif "mute" in low or "unmute" in low:
            music_action = {"type": "toggle_mute"}
            reply = "Audio mute toggled, Sir."

        elif "hello" in low:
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

        elif "search google for" in low:
            query = low.split("search google for ", 1)[-1]
            open_url = f"https://www.google.com/search?q={query}"
            reply = f"Searching Google for {query}, Sir."

        elif "new doc" in low or "google doc" in low:
            open_url = "https://docs.new"
            reply = "Opening a blank Google Doc for you, Sir."

        elif "new sheet" in low or "spreadsheet" in low:
            open_url = "https://sheets.new"
            reply = "Creating a new Google Sheet, Sir."

        elif "new slide" in low or "presentation" in low:
            open_url = "https://slides.new"
            reply = "Opening a fresh presentation, Sir."

        elif "compose email" in low or "send an email" in low:
            open_url = "https://mail.google.com/mail/?view=cm"
            reply = "Opening a new email draft, Sir."

        elif low.startswith("write a ") or low.startswith("write an ") or low.startswith("draft a "):
            topic = re.sub(r"^(write an?|draft a)\s+", "", msg, flags=re.IGNORECASE).strip()
            res = self.ai.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"Write {topic}. Return only the clean text with no intro or markdown symbols.",
            )
            copy_text = res.text.replace("*", "").strip()
            open_url = "https://docs.new"
            reply = "I've written that and copied it to your clipboard, Sir. Press Control V in the new document."

        elif low.startswith("draft an email ") or low.startswith("write an email "):
            topic = re.sub(r"^(draft|write) an email\s+", "", msg, flags=re.IGNORECASE).strip()
            res = self.ai.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"Write a short, polite email {topic}. Return only the email body.",
            )
            copy_text = res.text.replace("*", "").strip()
            open_url = "https://mail.google.com/mail/?view=cm"
            reply = "Email drafted and copied to your clipboard, Sir. Press Control V to paste it."

        elif low.startswith("open ") or low.startswith("launch "):
            target = re.split(r"\b(?:open|launch)\b", low, maxsplit=1)[1].strip()
            chrome_apps = {
                "youtube": "https://youtube.com",
                "gmail": "https://mail.google.com",
                "google": "https://google.com",
                "docs": "https://docs.google.com",
                "google docs": "https://docs.google.com",
                "drive": "https://drive.google.com",
                "classroom": "https://classroom.google.com",
                "duolingo": "https://duolingo.com",
                "spotify": "https://open.spotify.com",
                "github": "https://github.com",
                "calculator": "https://www.desmos.com/scientific",
            }
            if target in chrome_apps:
                open_url = chrome_apps[target]
            elif "." in target and " " not in target:
                open_url = target if target.startswith("http") else f"https://{target}"
            else:
                open_url = f"https://www.google.com/search?q={target}"
            reply = f"Opening {target} on your Chromebook, Sir."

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
            "music": music_action,
            "copy_text": copy_text,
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
    display: grid; grid-template-columns: 270px 1fr 310px; height: 100vh; gap: 14px; padding: 14px;
    transition: background 0.4s;
  }
  .panel {
    background: var(--panel); border: 1px solid var(--accent);
    box-shadow: 0 0 18px var(--glow); border-radius: 12px; padding: 16px;
    display: flex; flex-direction: column; gap: 10px; overflow-y: auto;
  }
  h2 { margin: 0; font-size: 13px; letter-spacing: 2px; color: var(--accent); text-transform: uppercase; }
  .center { justify-content: space-between; align-items: center; text-align: center; }
  .arc-reactor {
    width: 140px; height: 140px; border-radius: 50%;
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
  input[type="text"], #cmdInput {
    flex: 1; padding: 10px 12px; border-radius: 8px; border: 1px solid var(--accent);
    background: rgba(0,0,0,0.6); color: #fff; outline: none;
  }
  button {
    background: transparent; border: 1px solid var(--accent); color: var(--accent);
    padding: 8px 11px; border-radius: 8px; cursor: pointer; font-weight: 600; text-align: left;
    transition: background 0.2s, color 0.2s;
  }
  button:hover { background: var(--accent); color: #000; }
  .stat-box { background: rgba(0,0,0,0.4); padding: 10px; border-radius: 8px; border-left: 3px solid var(--accent); font-size: 13px; }
  .media-row { display: flex; gap: 6px; margin-top: 8px; }
  .media-row button { flex: 1; text-align: center; padding: 6px; font-size: 12px; }
  #ytContainer { margin-top: 8px; border-radius: 8px; overflow: hidden; border: 1px solid var(--accent); }
  input[type="range"] { width: 100%; accent-color: var(--accent); margin-top: 6px; }
</style>
</head>
<body>
  <div class="panel">
    <h2>Chromebook Controls</h2>
    <button onclick="scanChromebookScreen()">Scan Chromebook Screen</button>
    <button onclick="stopScreenFeed()">Stop Screen Feed</button>
    <button onclick="sendCmd('Play music')">Play Music</button>
    <button onclick="sendCmd(&quot;What's today's schedule?&quot;)">Today's Schedule</button>
    <button onclick="sendCmd('What is the weather?')">Local Weather</button>
    <button onclick="sendCmd('Sourdough recipe')">Sourdough Recipe</button>
    <button onclick="sendCmd('Spanish flashcard')">Spanish 1B Flashcard</button>
    <button onclick="sendCmd('Set a timer for 10 minutes')">10-Min Timer</button>
    <h2>HUD Themes</h2>
    <button onclick="sendCmd('Cyan mode')">Mark 7 Cyan</button>
    <button onclick="sendCmd('Gold mode')">Mark 42 Gold</button>
    <button onclick="sendCmd('Stealth mode')">Stealth Crimson</button>
  </div>

  <div class="panel center">
    <h2>J.A.R.V.I.S. // CHROMEOS INTERFACE</h2>
    <div id="reactor" class="arc-reactor" onclick="toggleMic()">TAP TO SPEAK</div>
    <div id="log"><div class="msg-jarvis">J.A.R.V.I.S.: Online and ready, Sir. Say "Play [song]", "Write a...", or "What is on my screen?".</div></div>
    <form class="input-row" onsubmit="event.preventDefault(); sendInput();">
      <input id="cmdInput" placeholder="Enter command (e.g., Play Starboy, Write a summary)..." autocomplete="off">
      <button type="submit">SEND</button>
    </form>
  </div>

  <div class="panel">
    <h2>Telemetry & Audio</h2>
    <div class="stat-box" id="clockBox">Time: --:--</div>
    <div class="stat-box" id="timerBox">Active Timer: None</div>
    <div class="stat-box" id="alarmBox">Alarms: None</div>
    <div class="stat-box">Voice Synthesis: <button style="padding:3px 8px;margin-left:6px;" onclick="toggleVoice()" id="voiceBtn">ON</button></div>

    <h2>Chromebook Audio Deck</h2>
    <div class="stat-box">
      <div id="nowPlayingText">Now Playing: Idle</div>
      <div style="margin-top:6px;">Music Volume: <span id="volLabel">80</span>%</div>
      <input type="range" id="volSlider" min="0" max="100" value="80" oninput="setLocalVolume(this.value)">
      <div class="media-row">
        <button onclick="playerControl('pause')">Pause</button>
        <button onclick="playerControl('resume')">Play</button>
        <button onclick="playerControl('stop')">Stop</button>
      </div>
      <div id="ytContainer"><div id="ytPlayer"></div></div>
    </div>
  </div>

<script src="https://www.youtube.com/iframe_api"></script>
<script>
  let voiceEnabled = true;
  let timerEnd = 0;
  let timerName = "";
  let alarms = [];
  let ytPlayer = null;
  let ytReady = false;
  let pendingVideo = null;

  let activeScreenStream = null;
  let activeScreenVideo = null;

  function onYouTubeIframeAPIReady() {
    ytPlayer = new YT.Player("ytPlayer", {
      height: "145",
      width: "100%",
      playerVars: { autoplay: 1, controls: 1, modestbranding: 1 },
      events: {
        onReady: () => {
          ytReady = true;
          if (pendingVideo) {
            ytPlayer.setVolume(pendingVideo.volume);
            ytPlayer.loadVideoById(pendingVideo.video_id);
            pendingVideo = null;
          }
        }
      }
    });
  }

  function setLocalVolume(val) {
    const vol = parseInt(val, 10);
    document.getElementById("volLabel").innerText = vol;
    document.getElementById("volSlider").value = vol;
    if (ytReady && ytPlayer) {
      ytPlayer.unMute();
      ytPlayer.setVolume(vol);
    }
  }

  function playerControl(action) {
    if (!ytReady || !ytPlayer) return;
    if (action === "pause") ytPlayer.pauseVideo();
    if (action === "resume") ytPlayer.playVideo();
    if (action === "stop") {
      ytPlayer.stopVideo();
      document.getElementById("nowPlayingText").innerText = "Now Playing: Idle";
    }
  }

  function handleMusic(m) {
    if (!m) return;
    if (m.type === "play") {
      document.getElementById("nowPlayingText").innerText = "Now Playing: " + m.title;
      setLocalVolume(m.volume);
      if (ytReady && ytPlayer) {
        ytPlayer.loadVideoById(m.video_id);
      } else {
        pendingVideo = m;
      }
    } else if (m.type === "pause") {
      playerControl("pause");
    } else if (m.type === "resume") {
      playerControl("resume");
    } else if (m.type === "stop") {
      playerControl("stop");
    } else if (m.type === "volume") {
      setLocalVolume(m.volume);
    } else if (m.type === "toggle_mute" && ytReady && ytPlayer) {
      if (ytPlayer.isMuted()) ytPlayer.unMute();
      else ytPlayer.mute();
    }
  }

  function toggleVoice() {
    voiceEnabled = !voiceEnabled;
    document.getElementById("voiceBtn").innerText = voiceEnabled ? "ON" : "OFF";
  }

  function speak(text) {
    if (!voiceEnabled || !("speechSynthesis" in window)) return;
    window.speechSynthesis.cancel();
    window.speechSynthesis.resume();
    const utter = new SpeechSynthesisUtterance(text);
    const voices = window.speechSynthesis.getVoices();
    const uk = voices.find(v => v.lang.includes("en-GB") && v.localService) || voices.find(v => v.localService);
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

  function stopScreenFeed() {
    if (activeScreenStream) {
      activeScreenStream.getTracks().forEach(t => t.stop());
      activeScreenStream = null;
      activeScreenVideo = null;
      appendLog("msg-jarvis", "J.A.R.V.I.S.", "Screen feed disconnected, Sir.");
    } else {
      appendLog("msg-jarvis", "J.A.R.V.I.S.", "No screen feed is currently active, Sir.");
    }
  }

  async function scanChromebookScreen(customPrompt = "What is on my screen?") {
    try {
      if (!activeScreenStream || !activeScreenStream.active) {
        activeScreenStream = await navigator.mediaDevices.getDisplayMedia({ video: true });
        activeScreenVideo = document.createElement("video");
        activeScreenVideo.srcObject = activeScreenStream;
        await activeScreenVideo.play();

        activeScreenStream.getVideoTracks()[0].onended = () => {
          activeScreenStream = null;
          activeScreenVideo = null;
        };
      }

      const canvas = document.createElement("canvas");
      canvas.width = activeScreenVideo.videoWidth;
      canvas.height = activeScreenVideo.videoHeight;
      canvas.getContext("2d").drawImage(activeScreenVideo, 0, 0);

      const image_b64 = canvas.toDataURL("image/jpeg", 0.8);
      appendLog("msg-user", "Sir", customPrompt);

      const res = await fetch("/vision", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ image_b64, prompt: customPrompt })
      });
      const data = await res.json();
      if (data.reply && navigator.clipboard) {
        navigator.clipboard.writeText(data.reply).catch(() => {});
      }
      appendLog("msg-jarvis", "J.A.R.V.I.S.", data.reply);
      speak(data.reply);
    } catch (err) {
      activeScreenStream = null;
      appendLog("msg-jarvis", "J.A.R.V.I.S.", "Screen capture cancelled or blocked, Sir.");
    }
  }

  async function sendCmd(text) {
    if (!text.trim()) return;
    const low = text.toLowerCase();
    if (
      low.includes("look at my screen") ||
      low.includes("what is on my screen") ||
      low.includes("scan screen") ||
      low.includes("read my screen") ||
      low.includes("solve my screen") ||
      low.includes("explain my screen")
    ) {
      return scanChromebookScreen(text);
    }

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

    handleMusic(data.music);
    if (data.copy_text && navigator.clipboard) {
      navigator.clipboard.writeText(data.copy_text).catch(() => {});
    }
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


@app.post("/vision")
def analyze_chromebook_screen(req: VisionRequest):
    raw_b64 = req.image_b64.split(",", 1)[-1]
    img_bytes = base64.b64decode(raw_b64)
    vision_prompt = (
        f"You are J.A.R.V.I.S., a concise British AI assistant. Address the user as Sir. "
        f"Answer in 1 to 3 clear sentences with no markdown symbols. Request: {req.prompt}"
    )
    res = jarvis.ai.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            types.Part.from_bytes(data=img_bytes, mime_type="image/jpeg"),
            vision_prompt,
        ],
    )
    return {"reply": res.text.replace("*", "").strip()}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
