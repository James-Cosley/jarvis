try:
    import winsound
except ImportError:
    class _DummyWinsound:
        SND_FILENAME = SND_ASYNC = SND_NODEFAULT = 0
        def Beep(self, *args, **kwargs): pass
        def PlaySound(self, *args, **kwargs): pass
        def MessageBeep(self, *args, **kwargs): pass
    winsound = _DummyWinsound()
try:
    import sounddevice as sd
except ImportError:
    sd = None
from datetime import datetime, timedelta
import urllib.request
import urllib.parse
import os, pathlib
import os, pathlib

# --- PORTABLE LOCAL .ENV LOADER ---
def _load_local_env():
    env_file = pathlib.Path(__file__).with_name(".env")
    if not env_file.exists():
        return
    try:
        from dotenv import load_dotenv
        load_dotenv(dotenv_path=env_file, override=False)
    except Exception:
        for raw_line in env_file.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v

_load_local_env()

_ep = pathlib.Path(__file__).with_name('.env')
if _ep.exists():
    for _l in _ep.read_text(encoding='utf-8').splitlines():
        if '=' in _l and not _l.strip().startswith('#'):
            _k, _v = _l.split('=', 1)
            os.environ.setdefault(_k.strip(), _v.strip().strip('"').strip("'"))
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')
import os
import re
import time
import random
import datetime
import requests
import wikipedia
import socket
import gspread
from ddgs import DDGS
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from google import genai
import uvicorn
import io
import numpy as np
import time
import json
from google import genai
from google.genai import types
import gspread
import scipy.io.wavfile as wav
try:
    import sounddevice as sd
except ImportError:
    sd = None
if sd is not None:
    sd.default.device = (9, 3) 
try:
    import speech_recognition as sr
except ImportError:
    sr = None
try:
    import speech_recognition.audio
except ImportError:
    speech_recognition = None
import threading
import wikipedia
import requests
import webbrowser
import asyncio
import edge_tts
import datetime
try:
    import soundfile as sf
except ImportError:
    sf = None
import yt_dlp
try:
    import vlc
except ImportError:
    vlc = None
import sys
import threading
try:
    import pystray
except ImportError:
    pystray = None
from PIL import Image, ImageDraw
import ctypes
import subprocess
import re
try:
    from pycaw.pycaw import AudioUtilities
except ImportError:
    AudioUtilities = None
import ast
import shutil
try:
    import customtkinter as ctk
except ImportError:
    class _DummyCTkModule:
        CTk = object
    ctk = _DummyCTkModule()
import random
import importlib
import sys
import os
from ddgs import DDGS
import psutil
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import custom_skills

def record_audio(seconds=4, target_sr=16000):
    dev_id = sd.default.device[0]
    if dev_id is None or dev_id < 0:
        dev_id = 1  
    info = sd.query_devices(dev_id)
    native_sr = int(info["default_samplerate"])
    native_ch = min(int(info["max_input_channels"]), 2)

    rec = sd.rec(int(seconds * native_sr), samplerate=native_sr, channels=native_ch, device=dev_id, dtype="float32")
    sd.wait()

    mono = np.mean(rec, axis=1) if native_ch > 1 else rec.flatten()
    if native_sr != target_sr:
        num_samples = int(len(mono) * target_sr / native_sr)
        mono = np.interp(
            np.linspace(0, len(mono), num_samples, endpoint=False),
            np.arange(len(mono)),
            mono
        ).astype(np.float32)

    return mono


def run_skill(jarvis, text):
    msg = text.lower()
    return None


def _in_memory_flac(self, convert_rate=None, convert_width=None):
    wav_bytes = self.get_wav_data(convert_rate, convert_width)
    data, fs = sf.read(io.BytesIO(wav_bytes), dtype="int16")
    flac_buf = io.BytesIO()
    sf.write(flac_buf, data, fs, format="FLAC", subtype="PCM_16")
    return flac_buf.getvalue()

if sr is not None:
    sr.AudioData.get_flac_data = _in_memory_flac
if speech_recognition is not None:
    speech_recognition.audio.AudioData.get_flac_data = _in_memory_flac



class jarvis:

    def __init__(self):
        self.Recognizer = sr.Recognizer()
        gc = gspread.service_account(filename=str(pathlib.Path(__file__).with_name("credentials.json")))
        self.sheet = gc.open("Running Log").sheet1
        
        self.active_timer = None
        self.timer_end = None
        self.timer_name = None
        self.active_alarms = []
        self.recipe_step = -1
        _lock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        _lock.bind(("127.0.0.1", 47291))
        self.sourdough_steps = [
            "Would you like me to read the instructions for your sourdough bread?",
            "The first step is to grab 165g starter, 400g water, 650g flour and 20g salt.",
            "Mix the water and starter, then mix in flour and salt.",
            "Stretch and fold 3 times every 20 to 30 minutes and let it sit overnight.",
            "Good morning. Preheat the oven to 450 and let the dough sit for 20 minutes to an hour.",
            "Score it and cook it for 30 minutes with the lid on and 25 with it off."
        ]
        self.spanish_1b_cards = [
            ("La tarea", "Homework"), ("La prueba", "Quiz"), ("Aprender", "To learn"),
            ("Comprender", "To understand"), ("Contestar", "To answer"), ("Preguntar", "To ask")
        ]
        self.ai = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.chat_history =  []
        sr.AudioData.get_flac_data = _in_memory_flac
        self.cancel_speech = False
        self.hud = None
        self.apps = {
            "chrome": "chrome.exe",
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "spotify": "spotify:",
            "vs code": "code",
            "youtube": "https://youtube.com",
            "duolingo": "https://duolingo.com",
            "gmail": "https://google.com",
            "google": "https://google.com",
            "github": "https://github.com",
        }
        threading.Thread(target=self._alarm_monitor, daemon=True).start()
        self.music_player = None
        self.music_volume = 80
        self.gesture_proc = None
        self.hud_state_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hud_state.json")
        self.hud_state = {
            "voice_status": "IDLE",
            "dock_mode": "center",
            "cursor_locked": False,
            "now_playing": "",
            "timer_name": "",
            "timer_end": 0
        }
        self._sync_hud_state()

    def play_music(self, query):
        self.stop_music()
        ydl_opts = {
            "format": "bestaudio/best",
            "quiet": True,
            "noplaylist": True,
            "default_search": "ytsearch1",
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(query, download=False)
            entry = info["entries"][0] if "entries" in info else info
            stream_url = entry["url"]
            title = entry.get("title", query)

        self.music_player = vlc.MediaPlayer(stream_url)
        self.music_player.play()
        self.music_player.audio_set_volume(self.music_volume)
        self._sync_hud_state(now_playing=title)
        return title

    def set_music_volume(self, level):
        level = max(0, min(100, int(level)))
        self.music_volume = level
        if self.music_player:
            self.music_player.audio_set_volume(level)
        return level

    def pause_music(self):
        if self.music_player and self.music_player.is_playing():
            self.music_player.pause()
            return True
        return False

    def resume_music(self):
        if self.music_player and not self.music_player.is_playing():
            self.music_player.play()
            return True
        return False

    def stop_music(self):
        if self.music_player:
            self.music_player.stop()
            self.music_player = None
            self._sync_hud_state(now_playing="")
    def _sync_hud_state(self, **updates):
        self.hud_state.update(updates)
        self.hud_state["timer_name"] = self.timer_name or ""
        self.hud_state["timer_end"] = self.timer_end or 0
        tmp_path = self.hud_state_path + ".tmp"
        try:
            with open(tmp_path, "w", encoding="utf-8") as f:
                json.dump(self.hud_state, f)
            os.replace(tmp_path, self.hud_state_path)
        except Exception:
            pass

    def _alarm_monitor(self):
        while True:
            now = datetime.datetime.now().strftime("%H:%M")
            for alarm in self.active_alarms[:]:
                if now == alarm["time"]:
                    self.speak(f"Sir, it is time for your {alarm['name']} alarm.")
                    self.active_alarms.remove(alarm)
            time.sleep(30)
    def open_app(self, app_name):
        app_name = app_name.lower().strip()
        if app_name in self.apps:
            target = self.apps[app_name]
            if target.startswith("http"):
                webbrowser.open(target)
            else:
                subprocess.Popen(target, shell=True)
            return f"Opening {app_name}."
        try:
            subprocess.Popen(f'start "" "{app_name}"', shell=True)
            return f"Opening {app_name}."
        except Exception:
            return f"Sorry Sir, I couldn't open {app_name}."

    def self_edit_code(self, instruction):
        file_path = os.path.abspath(__file__)
        backup_path = file_path + ".bak"
        with open(file_path, "r", encoding="utf-8") as f:
            current_code = f.read()
            prompt = f"""Upgrage request: {instruction}
            Return ONLY valid raw Python code for the entire Jarvis.py file. Do NOT use markdown backticks.
            Keep all existing features and jarvisHUD intact, and put new triggers inside think() before the final else: block.
            Current code:
            {current_code}"""
            available_models = [
    m.name.replace("models/", "")
    for m in self.ai.models.list()
    if "gemini" in m.name and "flash" in m.name and "image" not in m.name
            ]
            new_code = None
            for model_name in available_models:
                try:
                    response = self.ai.models.generate_content(model=model_name, contents=prompt)
                    candidate = response.text.strip()
                    if candidate.startswith("```"):
                        candidate = "\n".join(candidate.splitlines()[1:-1]).strip()
                    ast.parse(candidate)
                    new_code = candidate
                    break
                except Exception: continue
            if not new_code: return "Sorry Sir, I couldn't generate valid code for that upgrade."
            shutil.copy2(file_path, backup_path)
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(new_code)
            return "Upgrade complete. Restarting now."

    def undo_upgrade(self):
        file_path = os.path.abspath(__file__)
        backup_path = file_path + ".bak"
        if os.path.exists(backup_path):
            shutil.copy2(backup_path, file_path)
            return "Reverting to previous backup. Restarting now."
        return "No backup file found to undo upgrade."

        
    def _pick_input_device(self):
            # Prefer MME (1) or DirectSound (5) Intel SST array, or first valid input device
        for idx in (1, 5, sd.default.device[0]):
            if idx is not None and idx >= 0:
                try:
                    info = sd.query_devices(idx)
                    if info["max_input_channels"] > 0:
                        return idx, int(info["default_samplerate"])
                except Exception:
                    pass
        for idx, info in enumerate(sd.query_devices()):
            if info["max_input_channels"] > 0:
                return idx, int(info["default_samplerate"])
        return None, 16000

    def listen(self, awake=True):
        if awake:
            print("Listening...")
        self._sync_hud_state(voice_status="LISTENING")

        dev_id, native_sr = self._pick_input_device()
        target_sr = 16000
        chunk_size = int(native_sr * 0.15)
        chunks = []
        started = False
        silent_chunks = 0
        threshold = 90  # Lowered so Intel SST digital mic array triggers reliably

        try:
            with sd.InputStream(device=dev_id, samplerate=native_sr, channels=1,
                                dtype="int16") as stream:
                while True:
                    chunk, _ = stream.read(chunk_size)
                    volume = np.abs(chunk).mean()
                    if volume > threshold:
                        started = True
                        silent_chunks = 0
                        chunks.append(chunk)
                    elif started:
                        chunks.append(chunk)
                        silent_chunks += 1
                        if silent_chunks > 4:
                            break
        except Exception as e:
            print(f"[MIC ERROR] Device {dev_id} @ {native_sr}Hz failed: {e}")
            self._sync_hud_state(voice_status="MIC_ERR")
            time.sleep(1.0)
            return ""
        finally:
            self._sync_hud_state(voice_status="IDLE")

        if not chunks:
            return ""

        audio = np.concatenate(chunks, axis=0).flatten().astype(np.float32)

        if native_sr != target_sr:
            new_len = int(len(audio) * target_sr / native_sr)
            audio = np.interp(
                np.linspace(0, len(audio), new_len, endpoint=False),
                np.arange(len(audio)),
                audio
            )

        audio_int16 = np.clip(audio, -32768, 32767).astype(np.int16)
        audio = sr.AudioData(audio_int16.tobytes(), target_sr, 2)
        def _wav_as_flac(convert_rate=None, convert_width=None):
            data, fs = sf.read(io.BytesIO(audio.get_wav_data(convert_rate, convert_width)), dtype="int16")
            buf = io.BytesIO()
            sf.write(buf, data, fs, format="FLAC", subtype="PCM_16")
            return buf.getvalue()

        audio.get_flac_data = _wav_as_flac
        try:
                text = self.Recognizer.recognize_google(audio)
                if not awake and "vision" not in text.lower():
                    return ""
                print(f"You said: {text}")
                return text
        except sr.UnknownValueError:
            if awake == True:
                print("Sorry, I didn't hear you.")
            return ""
            
    def press_media_key(self, vk_code, times=1):
        for _ in range(times):
            ctypes.windll.user32.keybd_event(vk_code, 0, 0, 0)
            ctypes.windll.user32.keybd_event(vk_code, 0, 2, 0)
    def set_volume(self, percent):
        percent = max(0, min(100, int(percent)))
        device = AudioUtilities.GetSpeakers()
        volume = device.EndpointVolume
        volume.SetMasterVolumeLevelScalar(percent / 100.0, None)
        return percent

    def think(self, text):
        self.text = text
        if "what is the volume" in text.lower():
            return f"The music volume is currently at {self.music_volume} percent."
        if "what is playing" in text.lower():
            playing = self.hud_state.get("now_playing")
            if playing:
                return f"Currently playing {playing} at {self.music_volume} percent volume."
            return "Nothing is currently playing."
        if "change the background" in text.lower() or "switch the background" in text.lower():
             if self.hud:
                self.hud.set_daily_background()
                return "Background updated."
        if "hello" in text.lower():
            return "Hello Sir, how can I help?"
        elif "system status" in text.lower() or "battery level" in text.lower():
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            batt = psutil.sensors_battery()
            batt_str = f"{batt.percent}%" if batt else "Plugged in or unknown"
            return f"System usage is at {cpu}% CPU and {ram}% RAM. Battery is at {batt_str}."
        elif "translate" in text.lower():
            prompt = f"Translate the following text to English, or if it is already English, translate it to Spanish: {text}. Return only the translation."
            response = self.ai.models.generate_content(model="gemini-2.0-flash", contents=prompt)
            return response.text.replace("*", "").strip()
        elif "screen vision scale" in text.lower():
            from PIL import ImageGrab
            img = ImageGrab.grab()
            prompt = f"Analyze the following screenshot and return ONLY a single number from 1 to 10 representing the visual complexity or scale of the interface elements present, where 1 is minimal and 10 is very dense. Just return the number."
            response = self.ai.models.generate_content(model="gemini-2.0-flash", contents=[img, prompt])
            return f"The screen vision scale is {response.text.strip()}."
        elif "look at my screen" in text.lower() or "what is on my screen" in text.lower():
            from PIL import ImageGrab
            img = ImageGrab.grab()
            response = self.ai.models.generate_content(model="gemini-2.0-flash", contents=[img, f"Answer the user's request concisely in 1 to 5 spoken sentences for Sir without markdown symbols: {text}"])
            return response.text.replace("*", "")
        elif "search for" in text.lower() or "look up" in text.lower():
            query = re.sub(r'(search for|look up)', '', text, flags=re.IGNORECASE).strip()
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=2))
            context = "\n".join([f"{r['title']}: {r['body']}" for r in results])
            prompt = f"Summarize the following search results for '{query}' in a concise British tone, addressing me as Sir: {context}"
            available_models = [m.name.replace("models/", "") for m in self.ai.models.list() if "gemini" in m.name and "flash" in m.name and "image" not in m.name]
            response = self.ai.models.generate_content(model=available_models[0], contents=prompt)
            return response.text.replace("*", "")
        elif "open capture" in text.lower() or "show capture" in text.lower():
            if os.path.exists("last_hud_capture.png"):
                os.startfile("last_hud_capture.png")
                return "Opening your last captured frame."
            return "No frame capture found yet."
        elif "spanish flashcard" in text.lower():
            card = random.choice(self.spanish_1b_cards)
            return f"What is the English translation for {card[0]}? (The answer is {card[1]})"
        elif "roll a die" in text.lower():
            result = random.randint(1, 6)
            return f"You rolled a {result}."
        elif "what is the time" in text.lower():
            now = datetime.datetime.now().strftime("%I:%M %p")
            return f"The current time is {now}."
        elif "what is the date" in text.lower() or "today's date" in text.lower():            
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            return f"Today's date is {today}."
        elif "open youtube" in text.lower():
            webbrowser.open("https://youtube.com")
            return "Opening YouTube."
        elif "who is the best dog" in text.lower():
            return "It is impossible to decide."
        elif "open windows" in text.lower():
            os.startfile("notepad.exe")
            return "opening windows."
        elif "search youtube for" in text.lower():
            query = text.lower().split("search youtube for ")[-1] 
            webbrowser.open(f"https://youtube.com/results?search_query={query}")
            return "Alright."
        elif "gesture hud" in text.lower() or "hologram" in text.lower():
            if any(w in text.lower() for w in ["close", "stop", "exit", "off", "disable"]):
                if self.gesture_proc and self.gesture_proc.poll() is None:
                    self.gesture_proc.terminate()
                    self.gesture_proc = None
                    return "Closing the gesture HUD."
                return "The gesture HUD is not currently open."
            else:
                if self.gesture_proc is None or self.gesture_proc.poll() is not None:
                    hud_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gesture_hud.py")
                    python_exe = sys.executable.replace("pythonw.exe", "python.exe")
                    self.gesture_proc = subprocess.Popen([python_exe, hud_script])
                    return "Launching the gesture HUD."
                return "The gesture HUD is already active."
        elif "search wikipedia for" in text.lower():
            query = text.lower().split("search wikipedia for ")[-1]
            try: 
                summary = wikipedia.summary(query, sentences=2)
                return summary
            except Exception:
                return "Sorry Sir, I couldn't find a clear Wikipedia article for that."
        elif "what is the weather" in text.lower() or "what's the weather" in text.lower():
            weather = requests.get("https://wttr.in/?format=3").text
            return weather
        elif "set alarm for" in text.lower():
            try:
                time_part = re.search(r"\d{1,2}:\d{2}", text)
                if not time_part: return "I couldn't identify the time."
                time_str = time_part.group()
                name = "alarm"
                if "named" in text: name = text.split("named")[-1].strip()
                self.active_alarms.append({"time": time_str, "name": name})
                return f"Alarm set for {time_str} named {name}."
            except: return "Failed to set alarm."
        elif "log run" in text.lower():
            entry = text.lower().split("log run ")[-1]
            parts = entry.replace(",", " comma ").split(" comma ")
            today_str = datetime.datetime.now().strftime("%A %#m/%#d/%Y")
            cell = self.sheet.find(today_str)
            if cell is None:
                return "I couldn't find today's date in the sheet."
            row = cell.row
            daily_miles = float(parts[0].replace("miles", "").replace("mi", ""))
            effort = parts[1].strip().capitalize()
            workout = parts[2].strip()
            notes = parts[3].strip()
            today = datetime.datetime.now().strftime("%Y-%m-%d")
            self.sheet.update(f"C{row}:F{row}", [[daily_miles, effort, workout, notes]])
            return f"Logged {entry} to your running log."

        
        elif "thank you" in text.lower():
            return f"You are welcome"

        
        elif "set a timer for" in text.lower():
            raw = text.lower().split("set a timer for ")[-1]
            name = "timer"
            for keyword in [" called ", " named "]:
                if keyword in raw:
                    raw, name = raw.split(keyword, 1)
                    name = f"{name.strip()} timer"
                    break
            words_to_nums = {
                "a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4,
                "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
                "ten": 10, "fifteen": 15, "twenty": 20, "thirty": 30,
                "forty": 40, "forty-five": 45, "fifty": 50, "sixty": 60
            }

            parts = raw.split()
            try:
                amount = float(words_to_nums.get(parts[0], parts[0]))
            except (ValueError, IndexError):
                return "I didn't catch the timer duration."
            unit = parts[1] if len(parts) > 1 else "seconds"
            if "minute" in unit:
                seconds = amount * 60
            elif "hour" in unit:
                seconds = amount * 3600
            elif "day" in unit:
                seconds = amount * 86400
            else:
                seconds = amount

            def _timer_done(label=name):
                self.active_timer = None
                self.timer_end = None
                self.timer_name = None
                self.speak(f"Your {label} is up.")

            self.timer_name = name
            self.timer_end = time.time() + seconds
            self.active_timer = threading.Timer(seconds, _timer_done)
            self.active_timer.start()
            return f"{name.capitalize()} set for {parts[0]} {unit}."

        elif "cancel timer" in text.lower() or "stop timer" in text.lower():
            if self.active_timer and self.active_timer.is_alive():
                label = self.timer_name or "timer"
                self.active_timer.cancel()
                self.active_timer = None
                self.timer_end = None
                self.timer_name = None
                return f"Your {label} has been cancelled."
            return "There is no timer running at the present."

        elif "check timer" in text.lower() or "how much time" in text.lower():
            if self.active_timer and self.active_timer.is_alive():
                label = self.timer_name or "timer"
                remaining = int(self.timer_end - time.time())
                mins, secs = divmod(max(remaining, 0), 60)
                return f"You have {mins} minutes and {secs} seconds remaining on your {label}."
            return "There is no timer running at the present."

        elif "sourdough recipe" in text.lower():
            self.recipe_step = 0
            return self.sourdough_steps[0]


        elif self.recipe_step >= 0 and any(word in text.lower() for word in ["yes", "okay", "next", "good morning", "done"]):
            self.recipe_step += 1
            if self.recipe_step < len(self.sourdough_steps):
                return self.sourdough_steps[self.recipe_step]
            else:
                return "That is the final step. Enjoy your sourdough!"

        elif "what's today's schedule" in text.lower():
            today = datetime.datetime.now().strftime("%A")
            if today == "Sunday":
                return "Today, you have church, make sourdough and have to go on a 3 mile run."
            elif today == "Monday":
                return "Today, you have to go on a long run, finish and feed the sourdough, and do school work."
            elif today == "Tuesday":
                return "Today, you have a hard run and have to go to school."
            elif today == "Wednesday":
                return "Today, you have to feed your sourdough, go on a easy run and go to school."
            elif today == "Thursday":
                return "Today, you have to make sourdough bread, go on a hard run, go to youth group and school."
            elif today == "Friday":
                return "Today, you have late start, have to finish and feed the sourdough and have to go on a easy run"
            else:
                return "Today, you have to go on a long run."
        elif ("make " in text.lower() or "build a" in text.lower()) and "app" in text.lower():
            prompt = (
                f"Write a complete, single_file Python desktop GUI app using built-in tkinter for: {text}. "
                "Output ONLY valid Python code with no markdown backticks, no explanions, and no external pip dependencies."                
            )
            try:
                response = None
                available_models = [
                    m.name.replace("models/", "")
                    for m in self.ai.models.list()
                    if "gemini" in m.name and "flash" in m.name
                ]
                for model_name in available_models:
                    for attempt in range(2):
                        try:
                            response = self.ai.models.generate_content(
                                model=model_name,
                                contents=prompt,
                            )
                            break
                        except Exception as model_err:
                            print(f"Tried {model_name} (attempt {attempt + 1}): {model_err}")
                            if "503" in str(model_err):
                                time.sleep(2)
                                continue
                            break
                    if response is not None:
                        break

                if response is None:
                    return "Sorry Sir, the AI servers are temporarily overloaded. Please try again in a moment."

                code = response.text.replace("```python", "").replace("```", "").strip()
                app_path = str(pathlib.Path(__file__).with_name("generated_app.py"))
                with open(app_path, "w", encoding="utf-8") as f:
                    f.write(code)

                venv_python = sys.executable
                subprocess.Popen([venv_python, app_path])
                return "I have built and launched your app."
            except Exception as e:
                print(f"APP BUILDER ERROR: {e}")
                return "Sorry Sir, I ran into an error building that app."
        elif "volume" in text.lower() and re.search(r"\d+", text):
            level = int(re.search(r"\d+", text).group())
            actual = self.set_volume(level)
            return f"Volume set to {actual} percent."

        elif "volume up" in text.lower() or "turn it up" in text.lower():
            self.press_media_key(0xAF, times=5)
            return "Turning the volume up."

        elif "volume down" in text.lower() or "turn it down" in text.lower():
            self.press_media_key(0xAE, times=5)
            return "Turning the volume down."

        elif "mute" in text.lower() or "unmute" in text.lower():
            self.press_media_key(0xAD)
            return "Audio toggled."

        elif "pause" in text.lower() or "resume" in text.lower() or "play music" in text.lower():
            self.press_media_key(0xB3)
            return "Done."

        elif "next song" in text.lower() or "next track" in text.lower() or "skip" in text.lower():
            self.press_media_key(0xB0)
            return "Skipping to the next track."

        elif "previous song" in text.lower() or "previous track" in text.lower() or "go back" in text.lower():
            self.press_media_key(0xB1)
            return "Going back to the previous track."
        elif text.lower().startswith("open ") or text.lower().startswith("launch "):
            target = re.split(r"\b(?:open|launch)\b", text.lower(), maxsplit=1)[1].strip()
            return self.open_app(target)
        elif "undo upgrade" in text.lower():
            result = self.undo_upgrade()
            if "Restarting" in result:
                def _restart():
                    _lock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    _lock.bind(("127.0.0.1", 47291))
                    if "_lock" in globals():
                        _lock.close()
                    os.execv(sys.executable, [sys.executable] + sys.argv)
                threading.Timer(2.5, _restart).start()
            return result
        elif any(x in text.lower() for x in ["change the background", "change the theme", "switch the background", "next background theme"]):
            if getattr(self, "hud", None):
                self.hud.set_daily_background()
            return "Changing background theme."
        elif "upgrade yourself" in text.lower() or "add a feature" in text.lower() or "make it where" in text.lower():
            result = self.self_edit_code(text)
            if "Restarting" in result:
                def _restart():
                    _lock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    _lock.bind(("127.0.0.1", 47291))
                    if "_lock" in globals():
                        _lock.close()
                    os.execv(sys.executable, [sys.executable] + sys.argv)
                threading.Timer(2.5, _restart).start()
            return result
        elif "dock the hud" in text.lower() or "dock hud" in text.lower() or "corner mode" in text.lower():
            self._sync_hud_state(dock_mode="corner")
            return "Docking the HUD to the lower right corner."
        elif "center the hud" in text.lower() or "center hud" in text.lower():
            self._sync_hud_state(dock_mode="center")
            return "Centering the HUD display."
        elif "lock cursor" in text.lower() or "freeze cursor" in text.lower():
            self._sync_hud_state(cursor_locked=True)
            return "Air cursor locked."
        elif "unlock cursor" in text.lower() or "enable cursor" in text.lower():
            self._sync_hud_state(cursor_locked=False)
            return "Air cursor unlocked."
        elif "stealth mode" in text.lower() or "crimson mode" in text.lower():
            self._sync_hud_state(theme="stealth")
            return "Engaging stealth crimson HUD palette."
        elif "gold mode" in text.lower() or "mark 42" in text.lower():
            self._sync_hud_state(theme="gold")
            return "Switching to Mark 42 gold telemetry."
        elif "cyan mode" in text.lower() or "standard hud" in text.lower():
            self._sync_hud_state(theme="cyan")
            return "Restoring standard Mark 7 cyan interface."


        else:
            importlib.reload(custom_skills)
            skill_reply = custom_skills.run_skill(self, text)
            if skill_reply:
                return skill_reply
            try:
                api_key = (os.environ.get("GEMINI_API_KEY") or "").strip()
                if not api_key:
                    return "My apologies, Sir. My API credentials are not currently configured on the server."
                if not getattr(self, "ai", None):
                    self.ai = genai.Client(api_key=api_key)
                available_models = ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-2.0-flash-lite"]
                try:
                    listed = [
                        m.name.replace("models/", "")
                        for m in self.ai.models.list()
                        if m.name and "gemini" in m.name and "flash" in m.name and "image" not in m.name
                    ]
                    for m in listed:
                        if m not in available_models:
                            available_models.append(m)
                except Exception as list_err:
                    print(f"GEMINI MODEL LIST WARNING: {list_err}", flush=True)
                history = getattr(self, "chat_history", [])
                history_text = "\n".join(history[-6:])
                prompt = (
                    "You are J.A.R.V.I.S., Tony Stark's personal AI butler and chief systems architect. Speak with calm British sophistication, effortless competence, and dry, understated wit. Address the user as \"Sir\" naturally, keep answers crisp and high-signal without robotic filler, and occasionally add a subtle, deadpan remark when an idea is bold, late at night, or delightfully reckless. "
                    "Address the user as 'Sir'."
                    "and avoid markdown symbols like asterisks or bullet points since this will be read aloud.\n"
                    f"Recent conversation:\n{history_text}\n"
                    f"User: {text}\nJarvis:"
                )
                last_err = None
                for model_name in available_models:
                    try:
                        response = self.ai.models.generate_content(
                            model=model_name,
                            contents=prompt,
                        )
                        reply = response.text.replace("*", "").strip()
                        history.append(f"User: {text}")
                        history.append(f"jarvis: {reply}")
                        self.chat_history = history
                        return reply
                    except Exception as model_err:
                        last_err = f"{model_name}: {model_err}"
                        print(f"GEMINI MODEL ERROR ({model_name}): {model_err}", flush=True)
                        continue
                return "My apologies, Sir. My cloud intelligence links appear to be momentarily congested."
            except Exception as e:
                print(f"GEMINI FALLBACK ERROR: {e}", flush=True)
                return "My apologies, Sir. I ran into a brief neural-link interruption."

            
    def speak(self, text):
            audio_buffer = io.BytesIO()
            async def _generate():
                communicate = edge_tts.Communicate(text, voice="en-GB-RyanNeural")
                async for chunk in communicate.stream():
                    if chunk["type"] == "audio":
                        audio_buffer.write(chunk["data"])
            asyncio.run(_generate())
            audio_buffer.seek(0)
            data, fs = sf.read(audio_buffer)
            if getattr(self, "cancel_speech", False):
                self.cancel_speech = False
                return
            self._sync_hud_state(voice_status="SPEAKING")
            try:
                sd.play(data, fs)
                sd.wait()
            finally:
                self._sync_hud_state(voice_status="IDLE")
            print(f"jarvis: {text}")
    def __init__(self):
        from dotenv import load_dotenv; load_dotenv(pathlib.Path(__file__).with_name('.env')); global GEMINI_API_KEY; GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', ''); self.ai = genai.Client(api_key=GEMINI_API_KEY) if (GEMINI_API_KEY and GEMINI_API_KEY != "your_gemini_api_key_here") else _FallbackGenAIClient() if (GEMINI_API_KEY and GEMINI_API_KEY != "your_gemini_api_key_here") else None
        self.chat_history = []
        self.timer_end = 0
        self.timer_name = ""
        self.active_alarms = []
        self.recipe_step = -1
        self.theme = "cyan"
        self.music_player = None
        self.music_volume = 80

        # Connect Google Sheets Running Log if credentials.json is present
        self.sheet = None
        cred_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "credentials.json")
        if os.path.exists(cred_path):
            try:
                gc = gspread.service_account(filename=cred_path)
                self.sheet = gc.open("Running Log").sheet1
            except Exception as e:
                print(f"[Sheets Warning] Could not open Running Log: {e}")

        self.sourdough_steps = [
            "Would you like me to read the instructions for your sourdough bread?",
            "The first step is to grab 165g starter, 400g water, 650g flour and 20g salt.",
            "Mix the water and starter, then mix in flour and salt.",
            "Stretch and fold 3 times every 20 to 30 minutes and let it sit overnight.",
            "Good morning. Preheat the oven to 450 and let the dough sit for 20 minutes to an hour.",
            "Score it and cook it for 30 minutes with the lid on and 25 with it off.",
        ]
        self.spanish_1b_cards = [
            ("La tarea", "Homework"),
            ("La prueba", "Quiz"),
            ("Aprender", "To learn"),
            ("Comprender", "To understand"),
            ("Contestar", "To answer"),
            ("Preguntar", "To ask"),
        ]



jarvis = jarvis()

WEBSITE_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>J.A.R.V.I.S. // Web Portal</title>
<style>
  :root {
    --accent: #38bdf8;
    --bg: #0f172a;
    --card: #1e293b;
    --text: #f8fafc;
    --muted: #94a3b8;
  }
  body.stealth { --accent: #fb7185; --bg: #180c10; --card: #29131a; }
  body.gold { --accent: #fbbf24; --bg: #171207; --card: #29200c; }

  * { box-sizing: border-box; font-family: 'Segoe UI', system-ui, sans-serif; }
  body { margin: 0; background: var(--bg); color: var(--text); transition: background 0.3s; }

  nav {
    display: flex; justify-content: space-between; align-items: center;
    padding: 16px 32px; background: var(--card); border-bottom: 1px solid rgba(255,255,255,0.1);
  }
  .brand { font-weight: 800; letter-spacing: 2px; color: var(--accent); font-size: 18px; }
  nav { flex-wrap: wrap; gap: 12px; }
  .nav-links { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
  .nav-links button {
    background: transparent; border: 1px solid rgba(255,255,255,0.15); border-radius: 6px;
    padding: 6px 10px; color: var(--text); font-weight: 600; cursor: pointer; font-size: 13px;
  }
  .nav-links button:hover { color: var(--accent); }

  .container {
    max-width: 1100px; margin: 28px auto; padding: 0 20px;
    display: grid; grid-template-columns: 1fr 320px; gap: 24px;
  }
  @media (max-width: 850px) { .container { grid-template-columns: 1fr; } }

  .card {
    background: var(--card); border-radius: 14px; padding: 22px;
    border: 1px solid rgba(255,255,255,0.08); box-shadow: 0 10px 25px rgba(0,0,0,0.25);
  }
  h2 { margin-top: 0; font-size: 16px; color: var(--accent); letter-spacing: 1px; text-transform: uppercase; }

  #chatBox {
    height: 400px; overflow-y: auto; background: rgba(0,0,0,0.25);
    border-radius: 10px; padding: 16px; margin-bottom: 14px; line-height: 1.5;
  }
  .user-msg { color: #e2e8f0; margin-bottom: 8px; }
  .bot-msg { color: var(--accent); margin-bottom: 14px; }

  .input-bar { display: flex; gap: 10px; }
  input {
    flex: 1; padding: 12px 14px; border-radius: 10px; border: 1px solid rgba(255,255,255,0.15);
    background: rgba(0,0,0,0.3); color: #fff; font-size: 15px; outline: none;
  }
  input:focus { border-color: var(--accent); }
  .btn {
    background: var(--accent); color: #0f172a; border: none; border-radius: 10px;
    padding: 12px 18px; font-weight: 700; cursor: pointer;
  }
  .btn-outline {
    background: transparent; border: 1px solid var(--accent); color: var(--accent);
    border-radius: 8px; padding: 9px 12px; width: 100%; text-align: left;
    margin-bottom: 8px; cursor: pointer; font-weight: 600;
  }
  .btn-outline:hover { background: var(--accent); color: #0f172a; }
  .pill { background: rgba(0,0,0,0.25); padding: 10px 12px; border-radius: 8px; margin-bottom: 10px; font-size: 14px; }
</style>
<link rel="preconnect" href="https://www.youtube.com">
<link rel="preconnect" href="https://www.youtube-nocookie.com">
<link rel="preconnect" href="https://i.ytimg.com">
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <nav>
    <div class="brand">jarvis WEB</div>
    <div class="nav-links">
      <button onclick="sendMessage(&quot;What's today's schedule?&quot;)">Schedule</button>
      <button onclick="sendMessage('What is the weather?')">Weather</button>
      <button onclick="sendMessage('Sourdough recipe')">Sourdough</button>
      <button onclick="sendMessage('Spanish flashcard')">Flashcards</button>
      <button id="jarvis-wake-toggle" style="border-color:#00f3ff; color:#00f3ff;" title="Toggle continuous Hey jarvis listener">HANDS-FREE: OFF</button>
      <button id="jarvis-undo-btn" style="border-color:#fb7185; color:#fb7185;" title="Restore previous backup (jarvis_website.py.bak)">UNDO UPGRADE</button>
    </div>
  </nav>

  <div class="container">
    <div class="card">
      <h2>Assistant Console</h2>
      <div id="chatBox">
        <div class="bot-msg"><strong>jarvis:</strong> Online and ready. Ask a question, log a run, or use a quick tool on the right.</div>
      </div>
      <form class="input-bar" onsubmit="event.preventDefault(); handleForm();">
        <input id="msgInput" placeholder="Ask anything or type a command (e.g., Log run 4 miles, easy, base, felt great)..." autocomplete="off">
        <button class="btn" type="button" onclick="startVoice()">Mic</button>
        <button class="btn" type="submit">Send</button>
      </form>
    </div>

    <div class="card">
      <h2>Live Status</h2>
      <div class="pill" id="clock">Time: --:--</div>
      <div class="pill" id="timer">Timer: None</div>
      <div class="pill" id="alarms">Alarms: None</div>
      <div class="pill" id="now-playing">Now Playing: None</div>
      <div class="pill" id="music-volume">Music Volume: 80%</div>
      <div class="pill" id="tunnel-status">Server: 8090 | Tunnel: Checking...</div>
      <div class="pill" id="sys-telemetry">
        <div style="display:flex; justify-content:space-between; font-size:0.78rem; margin-bottom:4px;">
          <span id="cpu-label">CPU: --%</span>
          <span id="ram-label">RAM: --%</span>
          <span id="bat-label">BAT: --</span>
        </div>
        <div style="background:rgba(255,255,255,0.08); height:5px; border-radius:4px; overflow:hidden; display:flex; gap:2px;">
          <div id="cpu-bar" style="width:0%; background:#38bdf8; transition:width 0.4s;"></div>
          <div id="ram-bar" style="width:0%; background:#a855f7; transition:width 0.4s;"></div>
        </div>
      </div>
      <div class="pill" id="local-weather">Ramona Weather: Loading...</div>
      <div class="pill" id="kbd-legend" style="font-size:0.78rem; color:var(--muted);">
        Keys: <strong style="color:var(--cyan);">Space</strong> Play/Pause &bull;
        <strong style="color:var(--cyan);">&larr;/&rarr;</strong> Skip &bull;
        <strong style="color:var(--cyan);">M</strong> Mute
      </div>

      <h2>Quick Tools</h2>
      <button class="btn-outline" onclick="quickJournalNote()">&#128221; Add Journal Note</button>
      <button class="btn-outline" onclick="viewJournalNotes()">&#128214; View Journal Log</button>
      <button class="btn-outline" onclick="searchJournalNotes()">&#128269; Search Journal</button>
      <button class="btn-outline" onclick="exportJournalNotes()">&#128190; Export Journal (.txt)</button>
      <button class="btn-outline" onclick="deleteJournalNote()">&#128465; Delete Note</button>
      <button class="btn-outline" id="jarvis-voice-toggle" onclick="toggleJarvisVoice()">&#128264; Voice: OFF</button>
      <a class="btn-outline" href="/watch" style="text-decoration:none;display:inline-flex;align-items:center;position:relative;z-index:2;margin:2px;">&#8986; Watch Mode</a> <a class="btn-outline" href="/console" style="text-decoration:none;display:inline-flex;align-items:center;">&#128752; Orbit</a>
      <button class="btn-outline" id="jarvis-hud-timer" onclick="toggleHudTimer()">&#9201; Timer: 00:00</button>
      <span id="jarvis-status-pill" style="display:inline-flex;align-items:center;gap:6px;padding:6px 10px;border-radius:999px;font-size:0.75rem;font-weight:700;background:rgba(34,197,94,0.14);border:1px solid rgba(34,197,94,0.45);color:#86efac;">
        <span style="width:7px;height:7px;border-radius:50%;background:#22c55e;"></span> ONLINE
      </span>
      <button class="btn-outline" onclick="triggerMorningRoutine('worship')">&#9728; Morning Routine (Worship)</button>
      <button class="btn-outline" onclick="triggerMorningRoutine('mix')">&#9728; Morning Routine (Mix)</button>
      <button class="btn-outline" onclick="editMorningRoutine()">&#9881; Edit Morning Routine</button>
      <button class="btn-outline" onclick="triggerPomodoroFocus()">&#9201; 25-Min Focus + Music</button>
      <button class="btn-outline" id="wake-word-btn" onclick="toggleWakeWordMode()">&#127908; Wake Word: OFF ("Hey Jarvis")</button>
      <button class="btn-outline" onclick="importYouTubePlaylist()">&#128229; Import YouTube Playlist URL</button>
      <a class="btn-outline" href="/api/playlists/backup" download style="display:inline-block; text-decoration:none; text-align:center;">&#128190; Backup Playlists (.json)</a>
      <button class="btn-outline" onclick="document.getElementById('restore-pl-file').click()">&#128194; Restore Playlists (.json)</button>
      <input type="file" id="restore-pl-file" accept=".json" style="display:none;" onchange="restorePlaylistsFile(event)">
      <button class="btn-outline" onclick="sendMessage('play worship playlist')">&#9654; Play Worship</button>
      <button class="btn-outline" onclick="sendMessage('shuffle mix playlist')">&#128256; Shuffle Mix</button>
      <button class="btn-outline" onclick="sendMessage('next song')">&#9197; Next Song</button>
      <button class="btn-outline" onclick="sendMessage('stop music')">&#9632; Stop Music</button>
      <button class="btn-outline" onclick="sendMessage('mute volume')">&#128263; Mute PC</button>
      <button class="btn-outline" onclick="sendMessage(&quot;What's today's schedule?&quot;)">Today's Schedule</button>
      <button class="btn-outline" onclick="sendMessage('Sourdough recipe')">Start Sourdough Guide</button>
      <button class="btn-outline" onclick="sendMessage('Spanish flashcard')">Practice Spanish 1B</button>
      <button class="btn-outline" onclick="sendMessage('Set a timer for 10 minutes')">Start 10-Min Timer</button>
      <button class="btn-outline" onclick="JarvisVisionScan('screen')">Scan Screen</button>
      <button class="btn-outline" onclick="JarvisVisionScan('webcam')">Scan Webcam</button>

      <h2>Theme</h2>
      <button class="btn-outline" onclick="sendMessage('Cyan mode')">Cyan</button>
      <button class="btn-outline" onclick="sendMessage('Gold mode')">Gold</button>
      <button class="btn-outline" onclick="sendMessage('Stealth mode')">Crimson</button>
    </div>
  </div>

<script>
  let timerEnd = 0;
  let timerName = "";

  function addMessage(sender, text, cls) {
    if (typeof jarvisSpeak === 'function' && sender === 'Jarvis') { jarvisSpeak(text); }
    const box = document.getElementById("chatBox");
    const div = document.createElement("div");
    div.className = cls;
    div.innerHTML = `<strong>${sender}:</strong> ${text}`;
    box.appendChild(div);
    box.scrollTop = box.scrollHeight;
  }

  let _JarvisMainAudio = null;
  let _JarvisAudioSpeaking = false;
  function speak(text) {
    try {
      if ("speechSynthesis" in window) window.speechSynthesis.cancel();
      if (_jarvisMainAudio) {
        try { _jarvisMainAudio.pause(); } catch (_) {}
      }
      const clean = String(text || "").replace(/[*#`>_~]+/g, " ").trim();
      if (!clean) return;
      _jarvisAudioSpeaking = true;
      const audio = new Audio("/tts/jarvis?text=" + encodeURIComponent(clean.slice(0, 2500)));
      _JarvisMainAudio = audio;
      audio.onended = () => { _JarvisAudioSpeaking = false; };
      audio.onerror = () => { _JarvisAudioSpeaking = false; };
      audio.play().catch(() => {
        _jarvisAudioSpeaking = false;
        if ("speechSynthesis" in window) {
          const u = new SpeechSynthesisUtterance(clean);
          const uk = window.speechSynthesis.getVoices().find(v => v.lang.includes("en-GB"));
          if (uk) u.voice = uk;
          window.speechSynthesis.speak(u);
        }
      });
    } catch (_) {
      _JarvisAudioSpeaking = false;
    }
  }

  async function sendMessage(text) {
    if (!text.trim()) return;
    const cleanCmd = text.trim().replace(/[.!?]+$/, "");

    // Voice shortcut: Vision & Screen Scan
    if (/^(?:please\\s+)?(?:look\\s+at\\s+(?:this|my\\s+screen)|scan\\s+(?:my\\s+)?(?:screen|desktop|monitor)|what(?:'s|\\s+is)\\s+on\\s+my\\s+screen)$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      jarvisVisionScan("screen");
      return;
    }
    if (/^(?:please\s+)?(?:scan\s+(?:with\s+)?(?:webcam|camera)|look\s+through\s+(?:the\s+)?camera|what\s+do\s+you\s+see)$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      jarvisVisionScan("webcam");
      return;
    }

    // Voice shortcut: Open Tactical Command
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:tactical|diagnostics|telemetry|command)(?:\s+center|\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening Tactical Command and system diagnostics.";
      addMessage("jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/tactical"; }, 1100);
      return;
    }

    // Voice shortcut: Open Hologram Deck
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:holo|hologram|3d)(?:\s+deck|\s+viewer|\s+page)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Initializing the 3D Hologram Deck.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/holo"; }, 1100);
      return;
    }

    // Voice shortcut: Switch Global jarvis HUD Theme Protocols
    const themeMatch = cleanCmd.match(/^(?:please\s+)?(?:engage|activate|enable|switch\s+to|set|change\s+(?:hud\s+)?theme\s+to)?\s*(?:the\s+)?(stealth\s+crimson|crimson|red\s+alert|overdrive\s+gold|gold|mark\s*85|mark\s*lxxxv|standard\s+cyan|cyan|default\s+theme)(?:\s+protocol|\s+mode|\s+theme)?$/i);
    if (themeMatch) {
      addMessage("You", text, "user-msg");
      const rawPhrase = themeMatch[1].toLowerCase();
      let mode = "cyan";
      if (rawPhrase.includes("crimson") || rawPhrase.includes("red")) mode = "crimson";
      else if (rawPhrase.includes("gold") || rawPhrase.includes("85") || rawPhrase.includes("lxxxv")) mode = "gold";
      const label = window.setjarvisTheme ? window.setjarvisTheme(mode) : mode;
      const ack = `Engaging ${label} across all jarvis OS interfaces.`;
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      return;
    }

    // Voice shortcut: Change or Reset jarvis Active Location
    const locCmdMatch = cleanCmd.match(/^(?:please\s+)?(?:change|set|switch|update|move)\s+(?:my\s+)?(?:location|city|weather\s+location|coordinates)(?:\s+to)?\s+(.+)$/i);
    if (locCmdMatch) {
      addMessage("You", text, "user-msg");
      const targetPlace = locCmdMatch[1].trim();
      const isReset = /^(?:default|ramona|home)$/i.test(targetPlace);
      fetch("/api/location", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(isReset ? { reset: true } : { query: targetPlace })
      }).then(r => r.json()).then(d => {
        if (d.ok && d.location) {
          const pill = document.getElementById("sgb-loc-pill");
          if (pill) pill.textContent = "?? " + d.location.name;
          const ack = `Coordinates updated to ${d.location.name}.`;
          addMessage("Jarvis", ack, "bot-msg");
          speak(ack);
        } else {
          const errAck = d.error || "I could not resolve those coordinates.";
          addMessage("Jarvis", errAck, "bot-msg");
          speak(errAck);
        }
      });
      return;
    }

    // Voice shortcut: Open Automations Hub or Match Custom Saved Protocol
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:automations|macros|protocols|macro\s+builder)(?:\s+hub|\s+page)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the jarvis Protocol and Macro Automation Builder.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/automations"; }, 1100);
      return;
    }

    // Check if user's spoken phrase matches any saved automation trigger
    if (!window._JarvisAutomationsCache) {
      try {
        const res = await fetch("/api/automations");
        const d = await res.json();
        if (d.ok) window._jarvisAutomationsCache = d.automations || [];
      } catch(e) {}
    }
    if (Array.isArray(window._jarvisAutomationsCache)) {
      const lowerCmd = cleanCmd.toLowerCase();
      const matchedMacro = window._jarvisAutomationsCache.find(m => m.trigger && lowerCmd.includes(m.trigger.toLowerCase()));
      if (matchedMacro) {
        addMessage("You", text, "user-msg");
        addMessage("Jarvis", `Executing protocol: ${matchedMacro.name}.`, "bot-msg");
        if (window.runJarvisAutomation) window.runJarvisAutomation(matchedMacro);
        return;
      }
    }

    // Voice shortcuts: App Store Featured Apps (Hoops, Focus, Sketch, Periodic)
    if (/^(?:please\s+)?(?:open|play|launch|start)\s+(?:jarvis\s+)?(?:basketball|hoops|basketball\s+random)(?:\s+game)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Launching jarvis Hoops Random on the arena court.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/hoops"; }, 1100);
      return;
    }
    if (/^(?:please\s+)?(?:open|start|launch)\s+(?:arc\s+)?(?:focus|pomodoro|focus\s+timer)$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Initializing the Arc Focus Timer.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/focus"; }, 1100);
      return;
    }
    if (/^(?:please\s+)?(?:open|launch)\s+(?:holo\s+)?(?:sketch|sketchpad|drawing\s+board|blueprint\s+canvas)$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening Holo-Sketchpad.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/sketch"; }, 1100);
      return;
    }
    if (/^(?:please\s+)?(?:open|launch)\s+(?:the\s+)?(?:periodic\s+table|elements|element\s+explorer)$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the jarvis Periodic Element Explorer.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/periodic"; }, 1100);
      return;
    }

    // Voice shortcut: Open jarvis OS Settings App
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:system\s+)?(?:settings|preferences|control\s+center|config)(?:\s+app|\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening jarvis OS System Settings.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/settings"; }, 1100);
      return;
    }

    // Voice shortcut: Open Ambient Media & HUD Sound Deck
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:media|soundboard|sound\s+deck|audio\s+deck|ambient\s+deck)(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the jarvis Ambient Soundscape and HUD Audio Deck.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/media"; }, 1100);
      return;
    }

    // Voice shortcut: Open App Launcher Grid
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:all\s+apps|app\s+grid|launcher|home\s+screen|springboard)(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the jarvis OS App Launcher grid.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/launcher"; }, 1100);
      return;
    }

    // Voice shortcut: Open Page Forge / Builder
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:page\s+)?(?:forge|builder|creator|maker)(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the jarvis Page Forge.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/builder"; }, 1100);
      return;
    }

    // Voice shortcut: Open jarvis App Store
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:jarvis\s+)?(?:app\s+)?store(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the jarvis App Store.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/store"; }, 1100);
      return;
    }

    // Voice shortcut: Open Self-Upgrade Lab
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:self[\s-])?(?:upgrade|evolution|architect)(?:\s+lab|\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the Self-Upgrade Architecture Lab.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/upgrade"; }, 1100);
      return;
    }

    // Voice shortcut: Open Weather Telemetry
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:weather|forecast|radar|atmospheric)(?:\s+deck|\s+hud|\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening Atmospheric Telemetry and global weather forecasts.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/weather"; }, 1100);
      return;
    }

    // Voice shortcut: Open Code Workbench
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:code\s+)?(?:workbench|sandbox|editor|ide)(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the jarvis Code Workbench.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/workbench"; }, 1100);
      return;
    }

    // Voice shortcut: Open Knowledge Vault
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:knowledge\s+)?(?:vault|archive|dossiers)(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Accessing the Knowledge Vault.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/vault"; }, 1100);
      return;
    }

    // Voice shortcut: Open Academy
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:study\s+)?(?:academy|study\s+lab|tutor|flashcards)(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the jarvis Study Academy.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/academy"; }, 1100);
      return;
    }

    // Voice shortcut: Open Studio
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:the\s+)?(?:fabrication\s+)?(?:studio|creator|builder)(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the fabrication studio.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/studio"; }, 1100);
      return;
    }

    // Voice shortcut: Open Music
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:music|audio|playlists?)(?:\s+page|\s+panel|\s+matrix)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening the audio matrix.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/music"; }, 1100);
      return;
    }

    // Voice shortcut: Open Comms
    if (/^(?:please\s+)?(?:open|go\s+to|launch|show)\s+(?:comms|communications)(?:\s+page|\s+panel)?$/i.test(cleanCmd)) {
      addMessage("You", text, "user-msg");
      const ack = "Opening communications.";
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      setTimeout(() => { window.location.href = "/comms"; }, 1100);
      return;
    }

    // Voice shortcut: Call / Video Call [Name]
    const callMatch = cleanCmd.match(/^(?:please\s+)?(?:(video|voice|audio)\s+)?(?:call|ring|dial)\s+(.+)$/i);
    if (callMatch) {
      const rawKind = (callMatch[1] || "").toLowerCase();
      const callModeReq = rawKind === "video" ? "video" : "audio";
      const targetContact = callMatch[2].trim();
      addMessage("You", text, "user-msg");
      const ack = `Initiating ${callModeReq} call with ${targetContact}.`;
      addMessage("Jarvis", ack, "bot-msg");
      speak(ack);
      sessionStorage.setItem("Jarvis_auto_call", JSON.stringify({ target: targetContact, mode: callModeReq }));
      setTimeout(() => { window.location.href = "/comms"; }, 1300);
      return;
    }

    addMessage("You", text, "user-msg");
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text })
    });
    const data = await res.json();
    addMessage("Jarvis", data.reply, "bot-msg");
    speak(data.reply);

    document.body.className = data.theme === "cyan" ? "" : data.theme;
    timerEnd = data.timer_end || 0;
    timerName = data.timer_name || "";
    const alarms = data.alarms || [];
    document.getElementById("alarms").innerText = "Alarms: " + (alarms.length ? alarms.map(a => `${a.name} (${a.time})`).join(", ") : "None");
    if (data.now_playing) {
      document.getElementById("now-playing").innerText = "Now Playing: " + data.now_playing;
    } else {
      document.getElementById("now-playing").innerText = "Now Playing: None";
    }
    if (data.music_volume !== undefined) {
      document.getElementById("music-volume").innerText = "Music Volume: " + data.music_volume + "%";
    }
    if (data.open_url) window.open(data.open_url, "_blank");
  }

  async function triggerMorningRoutine(plName = "worship") {
    addMessage("You", `Start Morning Routine (${plName})`, "user-msg");
    try {
      const res = await fetch("/api/morning_routine", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ playlist: plName })
      });
      const d = await res.json();
      addMessage("Jarvis", d.reply, "bot-msg");
      speak(d.reply);
      if (d.song) {
        document.getElementById("now-playing").innerText = "Now Playing: " + d.song;
      }
      if (typeof applyPlaybackResponse === "function" && d.song) {
        selectedPl = d.playlist || plName;
        applyPlaybackResponse(d, d.song);
      }
    } catch (e) {
      addMessage("Jarvis", "Morning Routine failed to trigger.", "bot-msg");
    }
  }

  document.addEventListener("keydown", (ev) => {
    const tag = (ev.target && ev.target.tagName || "").toUpperCase();
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || (ev.target && ev.target.isContentEditable)) {
      return;
    }
    if (ev.code === "Space") {
      ev.preventDefault();
      if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.getPlayerState === "function") {
        const st = window._jarvisYtPlayer.getPlayerState();
        if (st === 1) window._jarvisYtPlayer.pauseVideo();
        else window._jarvisYtPlayer.playVideo();
      } else if (typeof queueAction === "function") {
        queueAction("toggle_pause");
      }
    } else if (ev.code === "ArrowRight") {
      ev.preventDefault();
      if (typeof queueAction === "function") queueAction("next");
      else sendMessage("next song");
    } else if (ev.code === "ArrowLeft") {
      ev.preventDefault();
      if (typeof queueAction === "function") queueAction("prev");
    } else if (ev.key && ev.key.toLowerCase() === "m") {
      ev.preventDefault();
      if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.isMuted === "function") {
        if (window._jarvisYtPlayer.isMuted()) window._jarvisYtPlayer.unMute();
        else window._jarvisYtPlayer.mute();
      } else {
        sendMessage("mute volume");
      }
    }
  });

  function handleForm() {
    const inp = document.getElementById("msgInput");
    sendMessage(inp.value);
    inp.value = "";
  }

  function startVoice() {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) { alert("Voice input is not supported in this browser."); return; }
    const rec = new SR();
    rec.onresult = (e) => sendMessage(e.results[0][0].transcript);
    rec.start();
  }

  async function refreshTunnelHud() {
    try {
      const r = await fetch("/api/system_status");
      const s = await r.json();
      const el = document.getElementById("tunnel-status");
      if (el) {
        el.innerText = s.ngrok_active
          ? "Server: 8090 ONLINE | Tunnel: ACTIVE"
          : "Server: 8090 ONLINE | Tunnel: LOCAL ONLY";
      }
      if (s.active_playlist && s.queue_total > 0) {
        const np = document.getElementById("now-playing");
        if (np && np.innerText === "Now Playing: None") {
          np.innerText = `Playlist: ${s.active_playlist} (${s.queue_index + 1}/${s.queue_total})`;
        }
      }
    } catch (e) {}
  }
  async function refreshWeatherHud() {
    try {
      const r = await fetch("/api/weather");
      const w = await r.json();
      const el = document.getElementById("local-weather");
      if (el) el.innerText = `Ramona: ${w.summary || "Unavailable"}`;
    } catch (e) {}
  }

  async function quickJournalNote() {
    const text = prompt("Enter a daily journal entry or voice note:");
    if (!text || !text.trim()) return;
    const r = await fetch("/api/notes", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action: "add", text: text.trim() })
    });
    const d = await r.json();
    if (d.ok && d.entry) {
      addMessage("Jarvis", `Logged note (${d.entry.timestamp}): ${d.entry.text}`, "bot-msg");
    }
  }

  async function viewJournalNotes() {
    const r = await fetch("/api/notes");
    const d = await r.json();
    const notes = d.notes || [];
    if (!notes.length) {
      addMessage("Jarvis", "No journal notes saved yet. Click 'Add Journal Note' or say 'Note: ...' to start.", "bot-msg");
      return;
    }
    const recent = notes.slice(0, 8).map((n, i) => `${i + 1}. [${n.timestamp}] ${n.text}`).join("\\n");
    addMessage("Jarvis", "Recent Journal Notes:\\n" + recent, "bot-msg");
  }

  async function searchJournalNotes() {
    const q = prompt("Search journal notes for keyword:");
    if (!q || !q.trim()) return;
    const r = await fetch("/api/notes");
    const d = await r.json();
    const notes = (d.notes || []).filter(n =>
      (n.text || "").toLowerCase().includes(q.trim().toLowerCase()) ||
      (n.timestamp || "").toLowerCase().includes(q.trim().toLowerCase())
    );
    if (!notes.length) {
      addMessage("Jarvis", `No journal notes matched "${q.trim()}".`, "bot-msg");
      return;
    }
    const matches = notes.slice(0, 10).map((n, i) => `${i + 1}. [${n.timestamp}] ${n.text}`).join("\\n");
    addMessage("Jarvis", `Journal matches for "${q.trim()}":\\n` + matches, "bot-msg");
  }

  async function exportJournalNotes() {
    const r = await fetch("/api/notes");
    const d = await r.json();
    const notes = d.notes || [];
    if (!notes.length) {
      addMessage("Jarvis", "No journal notes to export yet, Sir.", "bot-msg");
      return;
    }
    const textOut = notes.map(n => `[${n.timestamp}] ${n.text}`).join("\n");
    const blob = new Blob([textOut], { type: "text/plain;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "jarvis_journal_export.txt";
    a.click();
    URL.revokeObjectURL(url);
    addMessage("Jarvis", `Exported ${notes.length} journal notes to jarvis_journal_export.txt.`, "bot-msg");
  }

  let jarvisVoiceEnabled = false;
  let jarvisVoiceAudio = new Audio();
  let _hudTimerSec = 0, _hudTimerId = null;
  function toggleHudTimer() {
    const btn = document.getElementById("jarvis-hud-timer");
    if (_hudTimerId) {
      clearInterval(_hudTimerId);
      _hudTimerId = null;
      if (btn) btn.innerHTML = "&#9201; Timer: " + String(Math.floor(_hudTimerSec / 60)).padStart(2, "0") + ":" + String(_hudTimerSec % 60).padStart(2, "0") + " (paused)";
    } else {
      _hudTimerId = setInterval(() => {
        _hudTimerSec++;
        if (btn) btn.innerHTML = "&#9201; Timer: " + String(Math.floor(_hudTimerSec / 60)).padStart(2, "0") + ":" + String(_hudTimerSec % 60).padStart(2, "0");
      }, 1000);
    }
  }

  function toggleJarvisVoice() {
    jarvisVoiceEnabled = !jarvisVoiceEnabled;
    const btn = document.getElementById("jarvis-voice-toggle");
    if (btn) btn.innerHTML = jarvisVoiceEnabled ? "&#128266; Voice: ON" : "&#128264; Voice: OFF";
    if (!jarvisVoiceEnabled) {
      jarvisVoiceAudio.pause();
    } else {
      jarvisSpeak("Voice systems online, Sir.");
    }
  }

  function jarvisSpeak(text) {
    if (!jarvisVoiceEnabled || !text) return;
    const clean = String(text).replace(/[*#`]/g, "").slice(0, 450);
    jarvisVoiceAudio.pause();
    jarvisVoiceAudio.src = "/speak?text=" + encodeURIComponent(clean);
    jarvisVoiceAudio.play().catch(() => {});
  }

  async function deleteJournalNote() {
    const r = await fetch("/api/notes");
    const d = await r.json();
    const notes = d.notes || [];
    if (!notes.length) {
      addMessage("Jarvis", "No journal notes to delete, Sir.", "bot-msg");
      return;
    }
    const list = notes.slice(0, 10).map((n, i) => `${i + 1}. [${n.timestamp}] ${n.text}`).join("\n");
    const pick = prompt("Enter the note number to delete:\n\n" + list);
    const idx = parseInt(pick, 10) - 1;
    if (isNaN(idx) || idx < 0 || idx >= notes.length) return;
    const target = notes[idx];
    const delRes = await fetch("/api/notes", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action: "delete", index: idx, id: target.id, timestamp: target.timestamp })
    });
    const delData = await delRes.json().catch(() => ({}));
    if (delData.ok) {
      addMessage("Jarvis", `Deleted note: ${target.text}`, "bot-msg");
    } else {
      addMessage("Jarvis", "Could not delete that note on the server yet (check /api/notes delete handler).", "bot-msg");
    }
  }

  refreshTunnelHud();
  refreshWeatherHud();
  setInterval(refreshTunnelHud, 10000);
  setInterval(refreshWeatherHud, 600000);

  setInterval(() => {
    document.getElementById("clock").innerText = "Time: " + new Date().toLocaleTimeString();
    const rem = Math.round(timerEnd - Date.now() / 1000);
    if (rem > 0) {
      document.getElementById("timer").innerText = `${timerName}: ${Math.floor(rem / 60)}m ${rem % 60}s`;
    } else if (timerEnd > 0) {
      timerEnd = 0;
      document.getElementById("timer").innerText = "Timer: None";
      speak(`Your ${timerName} is up.`);
    }
  }, 1000);
</script>



<style>
  #jarvis-upgrade-modal {
    display: none; position: fixed; inset: 0; z-index: 100000;
    background: rgba(0, 8, 14, 0.85); align-items: center; justify-content: center;
    font-family: 'Consolas', 'Courier New', monospace;
  }
  #jarvis-upgrade-box {
    background: #061522; border: 1px solid #00f3ff;
    box-shadow: 0 0 25px rgba(0, 243, 255, 0.35); border-radius: 8px;
    padding: 20px; width: 90%; max-width: 440px; color: #e0f7fa;
  }
  #jarvis-upgrade-box input, #jarvis-upgrade-box textarea {
    width: 100%; box-sizing: border-box; margin: 8px 0 14px 0; padding: 9px;
    background: #020b12; border: 1px solid #00f3ff; color: #00f3ff;
    border-radius: 4px; font-family: inherit;
  }
</style>



<script>
(() => {
  // Self-Upgrade Modal Handlers
  const modal = document.getElementById("jarvis-upgrade-modal");
  const upgBtn = document.getElementById("jarvis-upgrade-btn");
  const cancelBtn = document.getElementById("jarvis-upgrade-cancel");
  const submitBtn = document.getElementById("jarvis-upgrade-submit");

  if (upgBtn && modal) {
    upgBtn.onclick = () => { modal.style.display = "flex"; };
  }
  const undoBtn = document.getElementById("jarvis-undo-btn");
  if (undoBtn) {
    undoBtn.onclick = async () => {
      const password = prompt("Enter authorization password to restore previous backup:");
      if (!password) return;
      undoBtn.textContent = "ROLLING BACK...";
      try {
        const res = await fetch("/undo-upgrade", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ password })
        });
        const data = await res.json();
        alert(data.message || "Rollback processed.");
        if (data.ok) {
          setTimeout(() => location.reload(), 4000);
        } else {
          undoBtn.textContent = "UNDO UPGRADE";
        }
      } catch (err) {
        alert("Rollback request failed: " + err);
        undoBtn.textContent = "UNDO UPGRADE";
      }
    };
  }
  if (cancelBtn && modal) {
    cancelBtn.onclick = () => { modal.style.display = "none"; };
  }
  if (submitBtn) {
    submitBtn.onclick = async () => {
      const password = document.getElementById("jarvis-upgrade-pass").value;
      const instruction = document.getElementById("jarvis-upgrade-desc").value.trim();
      const statusEl = document.getElementById("jarvis-upgrade-status");
      if (!instruction) { statusEl.textContent = "Please enter an upgrade instruction."; return; }
      statusEl.textContent = "Authenticating and rewriting core code...";
      try {
        const res = await fetch("/self-upgrade", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ password, instruction })
        });
        const data = await res.json();
        statusEl.textContent = data.message || "Upgrade processed.";
        if (data.ok) setTimeout(() => location.reload(), 4000);
      } catch (err) {
        statusEl.textContent = "Upgrade request failed: " + err;
      }
    };
  }

  // Continuous Hands-Free Listener
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const wakeBtn = document.getElementById("jarvis-wake-toggle");
  if (!SR || !wakeBtn) return;

  let handsFree = localStorage.getItem("jarvis_hands_free") === "true";
  let isSpeaking = false;
  let awaitingCommand = false;
  let commandTimeout = null;
  let lastSentText = "";
  let lastSentTime = 0;

  const rec = new SR();
  rec.continuous = true;
  rec.interimResults = false;
  rec.lang = "en-US";

  function setBtn(label, color) {
    wakeBtn.textContent = label;
    wakeBtn.style.borderColor = color;
    wakeBtn.style.color = color;
  }

  function safeStart() {
    if (!handsFree || isSpeaking) return;
    try { rec.start(); } catch (_) {}
  }

  function dispatchCommand(text) {
    const clean = text.trim();
    if (!clean || clean.length < 2) return;
    const now = Date.now();
    if (clean.toLowerCase() === lastSentText.toLowerCase() && (now - lastSentTime) < 4000) return;
    lastSentText = clean;
    lastSentTime = now;
    if (typeof sendMessage === "function") {
      sendMessage(clean);
    }
  }

  rec.onresult = (event) => {
    const res = event.results[event.results.length - 1];
    if (!res.isFinal) return;
    const transcript = res[0].transcript.trim();
    const m = transcript.toLowerCase().match(/^(?:hey|ok|okay)?\\s*jarvis[\\s,.:;?!-]*(.*)$/i);
    if (m) {
      const rem = m[1].trim();
      if (rem.length > 0) {
        awaitingCommand = false;
        clearTimeout(commandTimeout);
        setBtn("HANDS-FREE: ON", "#00f3ff");
        dispatchCommand(rem);
      } else {
        awaitingCommand = true;
        setBtn("COMMAND...", "#ffae00");
        clearTimeout(commandTimeout);
        commandTimeout = setTimeout(() => {
          awaitingCommand = false;
          if (handsFree) setBtn("HANDS-FREE: ON", "#00f3ff");
        }, 8000);
      }
    } else if (awaitingCommand) {
      awaitingCommand = false;
      clearTimeout(commandTimeout);
      setBtn("HANDS-FREE: ON", "#00f3ff");
      dispatchCommand(transcript);
    }
  };

  rec.onerror = () => { if (handsFree && !isSpeaking) setTimeout(safeStart, 400); };
  rec.onend = () => { if (handsFree && !isSpeaking) setTimeout(safeStart, 250); };

  setInterval(() => {
    if (!handsFree) return;
    const speakingNow = _jarvisAudioSpeaking || ("speechSynthesis" in window && window.speechSynthesis.speaking);
    if (speakingNow && !isSpeaking) {
      isSpeaking = true;
      try { rec.stop(); } catch (_) {}
    } else if (!speakingNow && isSpeaking) {
      isSpeaking = false;
      setTimeout(safeStart, 300);
    }
  }, 250);

  wakeBtn.onclick = () => {
    handsFree = !handsFree;
    localStorage.setItem("jarvis_hands_free", handsFree ? "true" : "false");
    if (handsFree) {
      setBtn("HANDS-FREE: ON", "#00f3ff");
      safeStart();
    } else {
      setBtn("HANDS-FREE: OFF", "#888888");
      try { rec.stop(); } catch (_) {}
    }
  };

  if (handsFree) {
    setBtn("HANDS-FREE: ON", "#00f3ff");
    safeStart();
  } else {
    setBtn("HANDS-FREE: OFF", "#888888");
  }
})();
</script>



<script>
(function() {
  const _origFetch = window.fetch;
  window.fetch = function(input, init) {
    try {
      const url = typeof input === "string" ? input : (input && input.url) || "";
      if (init && init.method && init.method.toUpperCase() === "POST" && typeof init.body === "string") {
        const trimmed = init.body.trim();
        if (trimmed.startsWith("{") && trimmed.endsWith("}")) {
          const parsed = JSON.parse(trimmed);
          if (!parsed.user) {
            parsed.user = (localStorage.getItem("Jarvis_comms_name") || "").trim();
            init = Object.assign({}, init, { body: JSON.stringify(parsed) });
          }
        }
      }
    } catch (e) {}
    return _origFetch.call(this, input, init);
  };
})();
</script>
<!-- jarvis Web Audio Sci-Fi Cue Engine & Mute Button -->
<button id="jarvis-sfx-toggle" type="button" title="Toggle HUD Sound Effects" style="position:fixed; bottom:84px; left:20px; width:54px; height:32px; border-radius:999px; z-index:9999; background:#0D1424; border:1px solid rgba(56,189,248,0.45); color:#38BDF8; font-size:10px; font-weight:800; letter-spacing:0.8px; text-transform:uppercase; cursor:pointer; box-shadow:0 4px 14px rgba(0,0,0,0.45); transition:all 0.15s ease;">SFX ON</button>
<script>
(function() {
  let audioCtx = null;
  let isMuted = localStorage.getItem("Jarvis_sfx_muted") === "1";
  const toggleBtn = document.getElementById("jarvis-sfx-toggle");

  function updateToggleUI() {
    if (!toggleBtn) return;
    if (isMuted) {
      toggleBtn.textContent = "MUTED";
      toggleBtn.style.borderColor = "rgba(148,163,184,0.35)";
      toggleBtn.style.color = "#64748B";
    } else {
      toggleBtn.textContent = "SFX ON";
      toggleBtn.style.borderColor = "rgba(56,189,248,0.55)";
      toggleBtn.style.color = "#38BDF8";
    }
  }
  updateToggleUI();

  function getCtx() {
    if (!audioCtx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) audioCtx = new AC();
    }
    if (audioCtx && audioCtx.state === "suspended") {
      audioCtx.resume().catch(() => {});
    }
    return audioCtx;
  }

  function playTone(freq, duration, startOffset, vol, type) {
    const ctx = getCtx();
    if (!ctx || isMuted) return;
    const now = ctx.currentTime + (startOffset || 0);
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = type || "sine";
    osc.frequency.setValueAtTime(freq, now);

    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.exponentialRampToValueAtTime(vol || 0.06, now + 0.012);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);

    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.start(now);
    osc.stop(now + duration + 0.02);
  }

  window.JarvisPlayCue = function(kind) {
    if (isMuted) return;
    if (kind === "cmd") {
      // Subtle rising cyber chirp
      playTone(540, 0.07, 0.00, 0.05, "sine");
      playTone(810, 0.09, 0.05, 0.05, "triangle");
    } else if (kind === "comms") {
      // Soft two-note incoming message chime
      playTone(659.25, 0.14, 0.00, 0.06, "sine");
      playTone(987.77, 0.22, 0.09, 0.06, "sine");
    } else if (kind === "timer") {
      // Triple-pulse harmonic alert
      for (let i = 0; i < 3; i++) {
        const base = i * 0.34;
        playTone(587.33, 0.12, base + 0.00, 0.07, "triangle");
        playTone(880.00, 0.12, base + 0.08, 0.07, "sine");
        playTone(1174.66, 0.18, base + 0.16, 0.07, "sine");
      }
    }
  };

  if (toggleBtn) {
    toggleBtn.onclick = () => {
      isMuted = !isMuted;
      localStorage.setItem("Jarvis_sfx_muted", isMuted ? "1" : "0");
      updateToggleUI();
      if (!isMuted) {
        window.JarvisPlayCue("cmd");
      }
    };
  }

  // Unlock AudioContext on first user interaction
  document.addEventListener("pointerdown", () => { getCtx(); }, { once: true });

  // 1. Trigger command cue on form submissions & playlist buttons
  document.addEventListener("submit", () => {
    window.jarvisPlayCue("cmd");
  }, true);

  document.addEventListener("click", (e) => {
    const btn = e.target && e.target.closest ? e.target.closest("button") : null;
    if (btn && btn.id !== "jarvis-sfx-toggle") {
      window.JarvisPlayCue("cmd");
    }
  }, true);

  // 2. Watch the Comms unread badge for newly arrived messages
  let lastUnreadCount = null;
  const badgeEl = document.getElementById("jarvis-comms-badge");
  if (badgeEl) {
    const badgeObserver = new MutationObserver(() => {
      const visible = badgeEl.style.display !== "none";
      const val = visible ? (parseInt(badgeEl.textContent, 10) || 1) : 0;
      if (lastUnreadCount !== null && val > lastUnreadCount) {
        window.JarvisPlayCue("comms");
      }
      lastUnreadCount = val;
    });
    badgeObserver.observe(badgeEl, { childList: true, attributes: true, attributeFilter: ["style"] });
  }

  // 3. Watch HUD DOM text for timer/alarm completion indicators ("00:00", "TIME'S UP", "ALARM")
  let lastTimerAlertAt = 0;
  setInterval(() => {
    try {
      const bodyText = (document.body.innerText || "").toUpperCase();
      if (bodyText.includes("TIME'S UP") || bodyText.includes("TIMER COMPLETE") || bodyText.includes("ALARM TRIGGERED")) {
        const now = Date.now();
        if (now - lastTimerAlertAt > 8000) {
          lastTimerAlertAt = now;
          window.JarvisPlayCue("timer");
        }
      }
    } catch (e) {}
  }, 1500);
})();
</script>
<!-- jarvis Quick-Notes & Scratchpad Drawer -->
<div id="jarvis-notes-drawer" style="position:fixed; bottom:126px; left:20px; width:280px; background:#0D1424; border:1px solid rgba(56,189,248,0.35); border-radius:12px; box-shadow:0 8px 24px rgba(0,0,0,0.5); z-index:9998; font-family:inherit; display:flex; flex-direction:column; overflow:hidden;">
  <div id="jarvis-notes-header" style="display:flex; justify-content:space-between; align-items:center; padding:8px 12px; background:rgba(56,189,248,0.12); border-bottom:1px solid rgba(56,189,248,0.25); cursor:pointer; user-select:none;">
    <span style="font-size:11px; font-weight:700; letter-spacing:1.3px; color:#38BDF8; text-transform:uppercase;">Quick-Notes</span>
    <div style="display:flex; align-items:center; gap:8px;">
      <span id="jarvis-notes-count" style="font-size:10px; color:#94A3B8;">0</span>
      <span id="jarvis-notes-toggle" style="color:#94A3B8; font-size:11px; font-weight:700;">_</span>
    </div>
  </div>
  <div id="jarvis-notes-body" style="display:none; flex-direction:column; padding:9px; gap:7px;">
    <div style="display:flex; gap:5px;">
      <input id="jarvis-note-input" type="text" placeholder="Jot a quick note..." style="flex:1; background:#131C31; border:1px solid rgba(56,189,248,0.35); color:#F8FAFC; border-radius:6px; padding:4px 8px; font-size:12px; outline:none;" />
      <button id="jarvis-note-add-btn" type="button" style="background:#38BDF8; color:#070B14; border:none; border-radius:6px; padding:4px 9px; font-size:11px; font-weight:700; cursor:pointer;">+</button>
    </div>
    <div id="jarvis-notes-list" style="max-height:175px; overflow-y:auto; display:flex; flex-direction:column; gap:4px;"></div>
    <div style="display:flex; justify-content:flex-end;">
      <button id="jarvis-notes-clear-btn" type="button" style="background:transparent; border:none; color:#94A3B8; font-size:10px; cursor:pointer; text-decoration:underline;">Clear All</button>
    </div>
  </div>
</div>
<script>
(function() {
  const header = document.getElementById("jarvis-notes-header");
  const body = document.getElementById("jarvis-notes-body");
  const toggle = document.getElementById("jarvis-notes-toggle");
  const countEl = document.getElementById("jarvis-notes-count");
  const inputEl = document.getElementById("jarvis-note-input");
  const addBtn = document.getElementById("jarvis-note-add-btn");
  const clearBtn = document.getElementById("jarvis-notes-clear-btn");
  const listEl = document.getElementById("jarvis-notes-list");

  let open = localStorage.getItem("Jarvis_notes_open") === "1";
  function syncOpenState() {
    body.style.display = open ? "flex" : "none";
    toggle.textContent = open ? "X" : "+";
  }
  syncOpenState();

  header.onclick = () => {
    open = !open;
    localStorage.setItem("Jarvis_notes_open", open ? "1" : "0");
    syncOpenState();
  };

  function getCallsign() {
    return (localStorage.getItem("Jarvis_comms_name") || "").trim();
  }

  async function noteAction(payload) {
    try {
      await fetch("/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...payload, user: getCallsign() })
      });
      loadNotes();
    } catch (e) {}
  }

  async function submitNewNote() {
    const txt = inputEl.value.trim();
    if (!txt) return;
    inputEl.value = "";
    await noteAction({ action: "add", text: txt });
  }

  addBtn.onclick = submitNewNote;
  inputEl.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      submitNewNote();
    }
  });

  clearBtn.onclick = () => {
    if (window.confirm("Clear all notes in your scratchpad?")) {
      noteAction({ action: "clear" });
    }
  };

  async function loadNotes() {
    try {
      const res = await fetch("/notes?user=" + encodeURIComponent(getCallsign()));
      const data = await res.json();
      const notes = data.notes || [];
      countEl.textContent = String(notes.length);
      listEl.innerHTML = "";

      if (!notes.length) {
        const empty = document.createElement("div");
        empty.style.cssText = "font-size:11px; color:#64748B; text-align:center; padding:6px 0;";
        empty.textContent = "No notes yet. Type above or say 'note to self: ...'";
        listEl.appendChild(empty);
        return;
      }

      notes.forEach(n => {
        const row = document.createElement("div");
        row.style.cssText = "display:flex; align-items:center; justify-content:space-between; gap:6px; padding:5px 7px; border-radius:6px; background:rgba(255,255,255,0.03); font-size:12px;";
        const left = document.createElement("span");
        left.style.cssText = `flex:1; cursor:pointer; word-break:break-word; color:${n.done ? "#64748B" : "#E2E8F0"}; text-decoration:${n.done ? "line-through" : "none"};`;
        left.textContent = (n.done ? "[x] " : "? ") + n.text;
        left.onclick = () => noteAction({ action: "toggle", id: n.id });

        const del = document.createElement("button");
        del.type = "button";
        del.textContent = "X";
        del.style.cssText = "background:transparent; border:none; color:#94A3B8; font-size:10px; cursor:pointer;";
        del.onclick = () => noteAction({ action: "delete", id: n.id });

        row.appendChild(left);
        row.appendChild(del);
        listEl.appendChild(row);
      });
    } catch (e) {}
  }

  loadNotes();
  setInterval(loadNotes, 5000);
})();
</script>
<!-- jarvis Custom HUD Theme & Accent Color Switcher -->
<style id="jarvis-dynamic-theme-style"></style>
<script>
(function() {
  const THEMES = {
    cyan: {
      name: "Arc Cyan",
      hex: "#38BDF8",
      rgb: "56, 189, 248",
      bgTint: "rgba(56, 189, 248, 0.14)",
      borderTint: "rgba(56, 189, 248, 0.42)"
    },
    emerald: {
      name: "Stealth Emerald",
      hex: "#10B981",
      rgb: "16, 185, 129",
      bgTint: "rgba(16, 185, 129, 0.14)",
      borderTint: "rgba(16, 185, 129, 0.42)"
    },
    gold: {
      name: "Mark L Gold",
      hex: "#F59E0B",
      rgb: "245, 158, 11",
      bgTint: "rgba(245, 158, 11, 0.15)",
      borderTint: "rgba(245, 158, 11, 0.45)"
    },
    crimson: {
      name: "Crimson Protocol",
      hex: "#F43F5E",
      rgb: "244, 63, 94",
      bgTint: "rgba(244, 63, 94, 0.15)",
      borderTint: "rgba(244, 63, 94, 0.45)"
    }
  };

  const styleEl = document.getElementById("jarvis-dynamic-theme-style");
  const labelEl = document.getElementById("jarvis-theme-label");
  const barEl = document.getElementById("jarvis-theme-bar");
  const btns = barEl ? barEl.querySelectorAll("button[data-jtheme]") : [];

  function applyTheme(key) {
    const t = THEMES[key] || THEMES.cyan;
    localStorage.setItem("Jarvis_hud_theme", key);

    if (labelEl) {
      labelEl.textContent = t.name;
      labelEl.style.color = t.hex;
    }
    if (barEl) {
      barEl.style.borderColor = t.borderTint;
    }

    btns.forEach(b => {
      const active = b.getAttribute("data-jtheme") === key;
      b.style.border = active ? "2px solid #F8FAFC" : "1px solid rgba(255,255,255,0.35)";
      b.style.transform = active ? "scale(1.18)" : "scale(1)";
    });

    // Override cyan accent colors across HUD cards, headers, drawers, and buttons
    styleEl.textContent = `
      :root {
        --jarvis-accent: ${t.hex};
        --jarvis-accent-rgb: ${t.rgb};
      }
      #jarvis-playlist-drawer,
      #jarvis-notes-drawer,
      #jarvis-mc-drawer,
      #jarvis-sfx-toggle,
      #jarvis-comms-btn,
      #jarvis-comms-modal {
        border-color: ${t.borderTint} !important;
      }
      #jarvis-pl-header,
      #jarvis-notes-header,
      #jarvis-mc-header {
        background: ${t.bgTint} !important;
        border-bottom-color: ${t.borderTint} !important;
      }
      #jarvis-pl-header span:first-child,
      #jarvis-notes-header span:first-child,
      #jarvis-mc-header span:first-child,
      #jarvis-sfx-toggle:not(:disabled),
      #jarvis-comms-btn {
        color: ${t.hex} !important;
      }
      #jpl-add-song-btn,
      #jarvis-note-add-btn,
      #jarvis-mc-add-btn {
        background: ${t.hex} !important;
      }
      /* Shift default sky-blue card borders & headings on the main dashboard */
      .card, .panel, [style*="38BDF8"], [style*="56, 189, 248"], [style*="56,189,248"] {
        border-color: ${t.borderTint} !important;
      }
      h1, h2, h3, .hud-title, .section-title {
        color: ${t.hex} !important;
      }
    `;
  }

  btns.forEach(b => {
    b.onclick = () => {
      const key = b.getAttribute("data-jtheme");
      applyTheme(key);
    };
  });

  const saved = localStorage.getItem("Jarvis_hud_theme") || "cyan";
  applyTheme(saved);
})();
</script>
<!-- jarvis Mission Clocks Event Countdown Drawer -->
<div id="jarvis-mc-drawer" style="position:fixed; top:16px; left:20px; width:295px; background:rgba(13,20,36,0.94); border:1px solid rgba(56,189,248,0.4); border-radius:12px; box-shadow:0 8px 24px rgba(0,0,0,0.5); z-index:9998; font-family:inherit; display:flex; flex-direction:column; overflow:hidden; backdrop-filter:blur(6px);">
  <div id="jarvis-mc-header" style="display:flex; justify-content:space-between; align-items:center; padding:8px 12px; background:rgba(56,189,248,0.12); border-bottom:1px solid rgba(56,189,248,0.25); cursor:pointer; user-select:none;">
    <span style="font-size:11px; font-weight:800; letter-spacing:1.3px; color:#38BDF8; text-transform:uppercase;">Mission Clocks</span>
    <div style="display:flex; align-items:center; gap:8px;">
      <span id="jarvis-mc-badge" style="font-size:10px; color:#94A3B8;">0</span>
      <span id="jarvis-mc-toggle" style="color:#94A3B8; font-size:11px; font-weight:700;">+</span>
    </div>
  </div>
  <div id="jarvis-mc-body" style="display:none; flex-direction:column; padding:9px; gap:7px;">
    <div style="display:flex; flex-direction:column; gap:5px;">
      <input id="jarvis-mc-title" type="text" placeholder="Event name (e.g., Finals Week)" style="background:#131C31; border:1px solid rgba(56,189,248,0.35); color:#F8FAFC; border-radius:6px; padding:4px 8px; font-size:12px; outline:none;" />
      <div style="display:flex; gap:5px;">
        <input id="jarvis-mc-date" type="datetime-local" style="flex:1; background:#131C31; border:1px solid rgba(56,189,248,0.35); color:#E2E8F0; border-radius:6px; padding:4px 6px; font-size:11px; outline:none;" />
        <button id="jarvis-mc-add-btn" type="button" style="background:#38BDF8; color:#070B14; border:none; border-radius:6px; padding:4px 10px; font-size:11px; font-weight:700; cursor:pointer;">Add</button>
      </div>
    </div>
    <div id="jarvis-mc-list" style="max-height:190px; overflow-y:auto; display:flex; flex-direction:column; gap:6px;"></div>
  </div>
</div>
<script>
(function() {
  const header = document.getElementById("jarvis-mc-header");
  const body = document.getElementById("jarvis-mc-body");
  const toggle = document.getElementById("jarvis-mc-toggle");
  const badge = document.getElementById("jarvis-mc-badge");
  const titleIn = document.getElementById("jarvis-mc-title");
  const dateIn = document.getElementById("jarvis-mc-date");
  const addBtn = document.getElementById("jarvis-mc-add-btn");
  const listEl = document.getElementById("jarvis-mc-list");

  let clocksCache = [];
  let open = localStorage.getItem("Jarvis_mc_open") === "1";

  function syncOpen() {
    body.style.display = open ? "flex" : "none";
    toggle.textContent = open ? "X" : "+";
  }
  syncOpen();

  header.onclick = () => {
    open = !open;
    localStorage.setItem("Jarvis_mc_open", open ? "1" : "0");
    syncOpen();
  };

  addBtn.onclick = async () => {
    const title = titleIn.value.trim();
    const target = dateIn.value;
    if (!title || !target) return;
    titleIn.value = "";
    dateIn.value = "";
    await fetch("/mission-clocks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action: "add", title, target })
    });
    fetchMissionClocks();
  };

  function formatRemaining(targetIso) {
    const targetMs = new Date(targetIso).getTime();
    if (isNaN(targetMs)) return "Invalid Date";
    const diff = targetMs - Date.now();
    if (diff <= 0) return "EVENT ARRIVED";
    const sec = Math.floor(diff / 1000);
    const d = Math.floor(sec / 86400);
    const h = Math.floor((sec % 86400) / 3600);
    const m = Math.floor((sec % 3600) / 60);
    const s = sec % 60;
    const pad = n => String(n).padStart(2, "0");
    return `${d}d ${pad(h)}h ${pad(m)}m ${pad(s)}s`;
  }

  function renderMissionClocks() {
    badge.textContent = String(clocksCache.length);
    listEl.innerHTML = "";
    if (!clocksCache.length) {
      const empty = document.createElement("div");
      empty.style.cssText = "font-size:11px; color:#64748B; text-align:center; padding:6px 0;";
      empty.textContent = "No countdowns yet. Add one above!";
      listEl.appendChild(empty);
      return;
    }
    clocksCache.forEach(c => {
      const card = document.createElement("div");
      card.style.cssText = "display:flex; justify-content:space-between; align-items:center; padding:6px 8px; border-radius:7px; background:rgba(255,255,255,0.04); border:1px solid rgba(56,189,248,0.22);";
      const left = document.createElement("div");
      left.style.cssText = "display:flex; flex-direction:column; gap:2px;";
      const rem = formatRemaining(c.target);
      const isArrived = rem === "EVENT ARRIVED";
      left.innerHTML = `<span style="font-size:12px; font-weight:700; color:#F8FAFC;">${c.title}</span><span style="font-size:11px; font-family:monospace; color:${isArrived ? "#22C55E" : "#38BDF8"};">${rem}</span>`;

      const del = document.createElement("button");
      del.type = "button";
      del.textContent = "X";
      del.style.cssText = "background:transparent; border:none; color:#94A3B8; font-size:11px; cursor:pointer;";
      del.onclick = async () => {
        await fetch("/mission-clocks", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ action: "delete", id: c.id })
        });
        fetchMissionClocks();
      };

      card.appendChild(left);
      card.appendChild(del);
      listEl.appendChild(card);
    });
  }

  async function fetchMissionClocks() {
    try {
      const res = await fetch("/mission-clocks");
      const data = await res.json();
      clocksCache = data.clocks || [];
      renderMissionClocks();
    } catch (e) {}
  }

  fetchMissionClocks();
  setInterval(renderMissionClocks, 1000);
  setInterval(fetchMissionClocks, 10000);
})();
</script>

<!-- jarvis Multi-User Interactive Schedule -->
<script>
(function() {
  if (document.getElementById("jarvis-multi-schedule")) return;

  let jmsUser = localStorage.getItem("jarvis_schedule_user") || (localStorage.getItem("jarvis_comms_name") || "Commander");

  function findScheduleContainer() {
    // 1. Search headings and card labels for "Schedule"
    const candidates = Array.from(document.querySelectorAll("h1, h2, h3, h4, .card-title, .panel-title, .section-title, div, span"));
    for (const el of candidates) {
      if (el.closest("#jarvis-mc-drawer, #jarvis-notes-drawer, #jarvis-playlist-drawer, #jarvis-comms-modal, #jarvis-theme-bar")) continue;
      const txt = (el.textContent || "").trim();
      if (/^(?:??\s*)?(?:Today's\s+|Daily\s+)?Schedule$/i.test(txt) && el.children.length <= 2) {
        return el.parentElement || el;
      }
    }
    return null;
  }

  function mountMultiSchedule() {
    if (document.getElementById("jarvis-multi-schedule")) return true;
    const host = findScheduleContainer();
    if (!host) return false;

    // Only hide old static schedule list elements, never chat/message inputs or buttons
    Array.from(host.children).forEach(c => {
      if (c.querySelector("input, textarea, form, button, select") || /chat|message|comms|console|send/i.test(c.id + " " + c.className)) {
        c.style.display = "";
        return;
      }
      if (c.tagName === "UL" || c.tagName === "OL") {
        c.style.display = "none";
      }
    });

    const wrap = document.createElement("div");
    wrap.id = "jarvis-multi-schedule";
    wrap.style.cssText = "margin-top:10px; width:100%;";
    wrap.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:12px; padding-bottom:8px; border-bottom:1px solid rgba(56,189,248,0.25);">
        <span id="jms-title" style="font-size:13px; font-weight:700; color:#38BDF8; letter-spacing:0.5px;">${jmsUser}'s Schedule</span>
        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
          <div id="jarvis-theme-bar" style="display:inline-flex; align-items:center; gap:5px; padding:3px 8px; background:rgba(13,20,36,0.9); border:1px solid rgba(56,189,248,0.4); border-radius:999px;">
  <span id="jarvis-theme-label" style="font-size:10px; font-weight:800; letter-spacing:0.8px; color:#38BDF8; text-transform:uppercase; margin-right:2px;">Arc Cyan</span>
  <button type="button" data-jtheme="cyan" title="Quantum Core Cyan" style="width:12px; height:12px; border-radius:50%; background:#38BDF8; border:2px solid #F8FAFC; cursor:pointer; padding:0;"></button>
  <button type="button" data-jtheme="emerald" title="Stealth Emerald" style="width:12px; height:12px; border-radius:50%; background:#10B981; border:1px solid rgba(255,255,255,0.35); cursor:pointer; padding:0;"></button>
  <button type="button" data-jtheme="gold" title="Mark L Gold" style="width:12px; height:12px; border-radius:50%; background:#F59E0B; border:1px solid rgba(255,255,255,0.35); cursor:pointer; padding:0;"></button>
  <button type="button" data-jtheme="crimson" title="Crimson Protocol" style="width:12px; height:12px; border-radius:50%; background:#F43F5E; border:1px solid rgba(255,255,255,0.35); cursor:pointer; padding:0;"></button>
</div>
          <select id="jms-user-select" style="background:rgba(15,23,42,0.92); color:#E2E8F0; border:1px solid rgba(56,189,248,0.45); border-radius:6px; font-size:11px; padding:3px 7px; outline:none; cursor:pointer;">
            <option value="Commander">Commander</option>
            <option value="Tony">Tony</option>
            <option value="Pepper">Pepper</option>
          </select>
          <button id="jms-new-user-btn" type="button" title="Add New Person" style="background:rgba(56,189,248,0.18); color:#38BDF8; border:1px solid rgba(56,189,248,0.45); border-radius:6px; font-size:11px; font-weight:700; padding:2px 7px; cursor:pointer;">+User</button>
        </div>
      </div>
      <div style="display:flex; gap:6px; margin-bottom:10px;">
        <input id="jms-task-input" type="text" placeholder="Add task to ${jmsUser}'s schedule..." style="flex:1; background:#131C31; border:1px solid rgba(56,189,248,0.35); color:#F8FAFC; border-radius:6px; padding:5px 8px; font-size:12px; outline:none;" />
        <input id="jms-time-input" type="text" placeholder="Time" style="width:68px; background:#131C31; border:1px solid rgba(56,189,248,0.35); color:#E2E8F0; border-radius:6px; padding:5px 7px; font-size:11px; outline:none;" />
        <button id="jms-add-btn" type="button" style="background:#38BDF8; color:#070B14; border:none; border-radius:6px; padding:5px 10px; font-size:11px; font-weight:700; cursor:pointer;">Add</button>
      </div>
      <div id="jms-list" style="display:flex; flex-direction:column; gap:8px;"></div>
    `;
    host.appendChild(wrap);

    const jmsSelect = document.getElementById("jms-user-select");
    const jmsTitle = document.getElementById("jms-title");
    const taskIn = document.getElementById("jms-task-input");
    const timeIn = document.getElementById("jms-time-input");
    const addBtn = document.getElementById("jms-add-btn");
    const newUserBtn = document.getElementById("jms-new-user-btn");

    function updateLabels() {
      jmsTitle.innerText = jmsUser + "'s Schedule";
      taskIn.placeholder = "Add task to " + jmsUser + "'s schedule...";
    }

    jmsSelect.addEventListener("change", (e) => {
      jmsUser = e.target.value;
      localStorage.setItem("jarvis_schedule_user", jmsUser);
      updateLabels();
      syncSchedule();
    });

    newUserBtn.onclick = () => {
      const name = window.prompt("Enter person's name for a new schedule:");
      if (!name || !name.trim()) return;
      const clean = name.trim().charAt(0).toUpperCase() + name.trim().slice(1);
      jmsUser = clean;
      localStorage.setItem("Jarvis_schedule_user", jmsUser);
      updateLabels();
      syncSchedule();
    };

    async function addTaskFromUI() {
      const task = taskIn.value.trim();
      const tm = timeIn.value.trim();
      if (!task) return;
      taskIn.value = "";
      timeIn.value = "";
      const cmd = `add ${task} to ${jmsUser}'s schedule` + (tm ? ` at ${tm}` : "");
      await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: cmd })
      });
      syncSchedule();
    }

    addBtn.onclick = addTaskFromUI;
    taskIn.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); addTaskFromUI(); } });

    window.syncSchedule = function() {
      fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: "__SYNC_SCHEDULE__|" + jmsUser })
      }).then(r => r.json()).then(d => {
        if (Array.isArray(d.users)) {
          const allUsers = new Set(["Commander", "Tony", "Pepper", jmsUser, ...d.users]);
          const existing = Array.from(jmsSelect.options).map(o => o.value);
          allUsers.forEach(u => {
            if (!existing.includes(u)) {
              const opt = document.createElement("option");
              opt.value = u;
              opt.textContent = u;
              jmsSelect.appendChild(opt);
            }
          });
          jmsSelect.value = jmsUser;
        }
        if (d.schedule_data) {
          const listEl = document.getElementById("jms-list");
          if (!listEl) return;
          if (d.schedule_data.length === 0) {
            listEl.innerHTML = '<div style="color:#64748B; font-size:12px; font-style:italic;">No tasks scheduled for ' + jmsUser + ' yet.</div>';
            return;
          }
          listEl.innerHTML = d.schedule_data.map(t => `
            <div data-task="${t.task.replace(/"/g, '&quot;')}" style="display:flex; justify-content:space-between; align-items:center; padding:6px 8px; border-radius:6px; background:rgba(255,255,255,0.03); font-size:13px; color:${t.done ? '#64748B' : '#E2E8F0'}; text-decoration:${t.done ? 'line-through' : 'none'}; cursor:pointer;">
              <span style="display:flex; align-items:center; gap:8px;">
                <span style="color:${t.done ? '#64748B' : '#38BDF8'}; font-size:12px;">${t.done ? '?' : '?'}</span>
                ${t.task}
              </span>
              <span style="color:${t.done ? '#64748B' : '#94A3B8'}; font-size:11px; font-family:monospace; text-transform:uppercase;">${t.time || ''}</span>
            </div>
          `).join("");

          listEl.querySelectorAll("[data-task]").forEach(row => {
            row.onclick = async () => {
              const tName = row.getAttribute("data-task");
              await fetch("/chat", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ text: `cross off ${tName} from ${jmsUser}'s schedule` })
              });
              syncSchedule();
            };
          });
        }
      }).catch(() => {});
    };

    syncSchedule();
    setInterval(syncSchedule, 2500);
    return true;
  }

  let attempts = 0;
  const bootTimer = setInterval(() => {
    attempts++;
    if (mountMultiSchedule() || attempts > 20) {
      clearInterval(bootTimer);
    }
  }, 250);
})();
</script>
<script>
  // Re-bind click listeners once the docked theme bar mounts inside the Schedule card
  const rebindTimer = setInterval(() => {
    const bar = document.getElementById("jarvis-theme-bar");
    if (bar && !bar.dataset.bound) {
      bar.dataset.bound = "1";
      bar.querySelectorAll("button[data-jtheme]").forEach(b => {
        b.onclick = () => {
          const key = b.getAttribute("data-jtheme");
          localStorage.setItem("Jarvis_hud_theme", key);
          location.reload();
        };
      });
      const saved = localStorage.getItem("Jarvis_hud_theme") || "cyan";
      const names = { cyan: "Arc Cyan", emerald: "Stealth Emerald", gold: "Mark L Gold", crimson: "Crimson Protocol" };
      const colors = { cyan: "#38BDF8", emerald: "#10B981", gold: "#F59E0B", crimson: "#F43F5E" };
      const lbl = document.getElementById("jarvis-theme-label");
      if (lbl) {
        lbl.textContent = names[saved] || "Arc Cyan";
        lbl.style.color = colors[saved] || "#38BDF8";
      }
      clearInterval(rebindTimer);
    }
  }, 250);
</script>
<a href="/comms" id="jarvis-comms-nav" title="Open Comms & Direct Messages" style="position:fixed; bottom:20px; left:20px; width:54px; height:54px; border-radius:50%; z-index:9999; background:#0D1424; border:1px solid rgba(56,189,248,0.55); color:#38BDF8; text-decoration:none; display:flex; align-items:center; justify-content:center; font-size:11px; font-weight:800; letter-spacing:0.6px; text-transform:uppercase; box-shadow:0 6px 20px rgba(0,0,0,0.55), 0 0 12px rgba(56,189,248,0.22); transition:transform 0.15s ease, background 0.15s ease;" onmouseover="this.style.transform='scale(1.07)'; this.style.background='rgba(56,189,248,0.18)';" onmouseout="this.style.transform='scale(1)'; this.style.background='#0D1424';">
  <span>Comms</span>
  <span id="jarvis-comms-badge" style="display:none; position:absolute; top:-4px; right:-4px; min-width:20px; height:20px; padding:0 5px; border-radius:999px; background:#FB7185; color:#070B14; font-size:11px; font-weight:800; align-items:center; justify-content:center; border:2px solid #070B14; box-shadow:0 0 10px rgba(251,113,133,0.75);">0</span>
</a>
<script>
(function() {
  const badge = document.getElementById("jarvis-comms-badge");
  const navBtn = document.getElementById("jarvis-comms-nav");
  if (!badge || !navBtn) return;

  async function checkCommsUnread() {
    try {
      const myName = localStorage.getItem("Jarvis_comms_name") || "";
      const seen = JSON.parse(localStorage.getItem("Jarvis_comms_seen") || "{}");
      const url = "/comms/feed?user=" + encodeURIComponent(myName);
      const res = await fetch(url);
      const data = await res.json();
      const counts = data.counts || {};

      let unreadTotal = 0;
      for (const [threadKey, countVal] of Object.entries(counts)) {
        const diff = (Number(countVal) || 0) - (Number(seen[threadKey]) || 0);
        if (diff > 0) unreadTotal += diff;
      }

      if (unreadTotal > 0) {
        badge.textContent = unreadTotal > 99 ? "99+" : String(unreadTotal);
        badge.style.display = "flex";
        navBtn.style.borderColor = "#FB7185";
      } else {
        badge.style.display = "none";
        navBtn.style.borderColor = "rgba(56,189,248,0.55)";
      }
    } catch (e) {}
  }

  checkCommsUnread();
  setInterval(checkCommsUnread, 4000);
})();
</script>
<!-- jarvis Audio & Playlist Recovery Guard -->
<script>
(function() {
  function restoreAudio() {
    document.querySelectorAll("audio, video").forEach(el => {
      el.muted = false;
      if (el.volume === 0) el.volume = 0.85;
    });
  }
  restoreAudio();

  // Ensure clicking Play in the playlist drawer unmutes, restores volume, and surfaces errors
  document.addEventListener("click", (e) => {
    const btn = e.target.closest("button, [role='button']");
    if (!btn) return;
    const label = (btn.textContent || btn.title || btn.getAttribute("aria-label") || "").toLowerCase();
    if (/play|music|track|song|resume|next|prev/.test(label)) {
      restoreAudio();
      const media = document.querySelector("audio, video");
      if (media && media.paused && media.src) {
        media.play().catch(err => console.warn("Audio playback blocked or missing source:", err));
      }
    }
  }, true);
})();
</script>
<!-- jarvis Playlist Instant-Start Preloader -->
<script>
(function() {
  function warmUpMedia() {
    // Pre-buffer any HTML5 <audio> or <video> tags on the page
    document.querySelectorAll("audio, video").forEach(el => {
      if (el.preload !== "auto") el.preload = "auto";
      if (el.src && el.readyState < 2) {
        try { el.load(); } catch (e) {}
      }
    });

    // Ensure any playlist iframe is eagerly loaded rather than lazy-loaded
    document.querySelectorAll("iframe").forEach(frame => {
      if (frame.loading === "lazy") frame.loading = "eager";
    });
  }

  // Run immediately and again shortly after dynamic playlist data hydrates
  warmUpMedia();
  setTimeout(warmUpMedia, 800);
  setTimeout(warmUpMedia, 2500);

  // Unlock browser AudioContext on the very first pointer/key interaction anywhere on the HUD
  function unlockAudioContext() {
    document.querySelectorAll("audio, video").forEach(el => {
      if (el.paused && el.src && el.readyState < 3) {
        try { el.load(); } catch (e) {}
      }
    });
    window.removeEventListener("pointerdown", unlockAudioContext);
    window.removeEventListener("keydown", unlockAudioContext);
  }
  window.addEventListener("pointerdown", unlockAudioContext, { once: true });
  window.addEventListener("keydown", unlockAudioContext, { once: true });
})();
</script>
<script>
window._JarvisAudio = null;
window.jarvisSpeak = function(text, force) {
  try {
    const enabled = localStorage.getItem("jarvis_voice_enabled") !== "false";
    if (!enabled && !force) return;
    if (window._jarvisAudio) {
      try { window._JarvisAudio.pause(); } catch (e) {}
    }
    const audio = new Audio("/tts/jarvis?text=" + encodeURIComponent(text));
    window._jarvisAudio = audio;
    audio.play().catch(() => {
      if ("speechSynthesis" in window) {
        const u = new SpeechSynthesisUtterance(text);
        u.pitch = 0.92; u.rate = 1.02;
        window.speechSynthesis.speak(u);
      }
    });
  } catch (e) {}
};
if ("speechSynthesis" in window) {
  window.speechSynthesis.onvoiceschanged = () => window.speechSynthesis.getVoices();
}
</script>
<div id="hud-incoming-call" style="display:none; position:fixed; top:18px; right:18px; z-index:10000; background:#090F1D; border:1px solid #22C55E; box-shadow:0 10px 30px rgba(0,0,0,0.7), 0 0 20px rgba(34,197,94,0.35); border-radius:12px; padding:14px 18px; align-items:center; gap:14px; font-family:'Segoe UI',sans-serif;">
  <div>
    <div style="font-size:11px; text-transform:uppercase; letter-spacing:1px; color:#86EFAC; font-weight:700;">Incoming jarvis Call</div>
    <div id="hud-caller-name" style="font-size:15px; font-weight:800; color:#F8FAFC; margin-top:2px;">Caller</div>
  </div>
  <div style="display:flex; gap:8px;">
    <button type="button" id="hud-btn-answer" style="background:#22C55E; color:#052E16; border:none; padding:7px 14px; border-radius:8px; font-weight:800; cursor:pointer;">Answer</button>
    <button type="button" id="hud-btn-decline" style="background:#EF4444; color:#FFF; border:none; padding:7px 12px; border-radius:8px; font-weight:700; cursor:pointer;">Decline</button>
  </div>
</div>
<script>
(function() {
  const banner = document.getElementById("hud-incoming-call");
  const callerEl = document.getElementById("hud-caller-name");
  const ansBtn = document.getElementById("hud-btn-answer");
  const decBtn = document.getElementById("hud-btn-decline");
  let hudOffer = null;
  let hudRingTimer = null;

  function hudRing() {
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      const ctx = new Ctx();
      const now = ctx.currentTime;
      [523.25, 659.25].forEach((f, i) => {
        const o = ctx.createOscillator();
        const g = ctx.createGain();
        o.type = "sine";
        o.frequency.setValueAtTime(f, now + i * 0.22);
        g.gain.setValueAtTime(0.001, now + i * 0.22);
        g.gain.exponentialRampToValueAtTime(0.18, now + i * 0.22 + 0.04);
        g.gain.exponentialRampToValueAtTime(0.0001, now + i * 0.22 + 0.20);
        o.connect(g); g.connect(ctx.destination);
        o.start(now + i * 0.22); o.stop(now + i * 0.22 + 0.21);
      });
      setTimeout(() => { try { ctx.close(); } catch (e) {} }, 700);
    } catch (e) {}
  }

  function stopHudAlert() {
    if (hudRingTimer) { clearInterval(hudRingTimer); hudRingTimer = null; }
    banner.style.display = "none";
  }

  ansBtn.onclick = () => {
    if (!hudOffer) return;
    sessionStorage.setItem("Jarvis_pending_offer", JSON.stringify(hudOffer));
    stopHudAlert();
    window.location.href = "/comms";
  };

  decBtn.onclick = async () => {
    const me = (localStorage.getItem("Jarvis_comms_name") || "").trim();
    if (hudOffer && me) {
      fetch("/comms/call/signal", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ from: me, to: hudOffer.from, type: "hangup", data: null, mode: hudOffer.mode || "audio" })
      }).catch(() => {});
    }
    hudOffer = null;
    stopHudAlert();
  };

  async function pollHudCalls() {
    const me = (localStorage.getItem("Jarvis_comms_name") || "").trim();
    if (!me) return;
    try {
      const res = await fetch("/comms/call/poll?user=" + encodeURIComponent(me));
      const data = await res.json();
      for (const sig of (data.signals || [])) {
        if (sig.type === "offer") {
          hudOffer = sig;
          callerEl.textContent = `${sig.from} (${(sig.mode || "audio").toUpperCase()})`;
          banner.style.display = "flex";
          if (!hudRingTimer) {
            hudRing();
            window.JarvisSpeak(`Incoming ${(sig.mode || "audio")} call from ${sig.from}.`);
            hudRingTimer = setInterval(hudRing, 1800);
          }
        } else if (sig.type === "hangup" && hudOffer && sig.from === hudOffer.from) {
          hudOffer = null;
          stopHudAlert();
        }
      }
    } catch (e) {}
  }
  setInterval(pollHudCalls, 1500);
})();
</script>
<script>
async function jarvisVisionScan(source = "screen", customPrompt = "") {
  const promptText = customPrompt || window.prompt(
    "Optional question about what jarvis should look for (or leave blank for a general scan):",
    ""
  );
  if (promptText === null) return;

  let stream = null;
  try {
    addMessage("Jarvis", "Initializing optical " + source + " capture...", "bot-msg");
    if (source === "webcam") {
      stream = await navigator.mediaDevices.getUserMedia({ video: { width: 1280, height: 720 }, audio: false });
    } else {
      stream = await navigator.mediaDevices.getDisplayMedia({ video: true, audio: false });
    }

    const video = document.createElement("video");
    video.srcObject = stream;
    video.muted = true;
    await video.play();
    await new Promise(r => setTimeout(r, 350));

    const canvas = document.createElement("canvas");
    const maxW = 1280;
    const scale = Math.min(1, maxW / (video.videoWidth || 1280));
    canvas.width = Math.round((video.videoWidth || 1280) * scale);
    canvas.height = Math.round((video.videoHeight || 720) * scale);
    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

    stream.getTracks().forEach(t => t.stop());
    stream = null;

    const dataUrl = canvas.toDataURL("image/jpeg", 0.82);

    // Show captured thumbnail in chat feed
    const chatBox = document.getElementById("chat-box") || document.getElementById("messages") || document.querySelector(".chat-messages");
    if (chatBox) {
      const wrap = document.createElement("div");
      wrap.className = "user-msg";
      wrap.style.margin = "8px 0";
      wrap.innerHTML = `<div style="font-size:11px; opacity:0.75; margin-bottom:4px;">Optical Capture (${source.toUpperCase()})</div><img src="${dataUrl}" style="max-width:260px; border-radius:8px; border:1px solid rgba(0,243,255,0.45);" />`;
      chatBox.appendChild(wrap);
      chatBox.scrollTop = chatBox.scrollHeight;
    }

    const res = await fetch("/vision/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ image: dataUrl, prompt: promptText.trim() })
    });
    const data = await res.json();
    const reply = data.ok ? data.reply : ("Optical scan failed: " + (data.error || "Unknown error"));
    addMessage("jarvis", reply, "bot-msg");
    if (data.ok && chatBox) {
      const actionRow = document.createElement("div");
      actionRow.style.cssText = "margin: 4px 0 10px 0; display: flex; gap: 8px; align-items: center;";
      const archBtn = document.createElement("button");
      archBtn.className = "btn-outline";
      archBtn.style.cssText = "font-size: 12px; padding: 4px 10px; border-color: rgba(255,174,0,0.55); color: #ffae00;";
      archBtn.textContent = "Archive Scan to Vault";
      archBtn.onclick = async () => {
        archBtn.disabled = true;
        archBtn.textContent = "Archiving...";
        const scanTitle = (promptText.trim() || ("Optical " + source.toUpperCase() + " Scan")).slice(0, 56);
        try {
          const saveRes = await fetch("/vault/notes", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              title: scanTitle,
              tag: "VISION",
              body: reply,
              image_data: dataUrl
            })
          });
          const saveJson = await saveRes.json();
          if (saveJson.ok) {
            archBtn.textContent = "Archived in Vault";
            archBtn.style.borderColor = "#22c55e";
            archBtn.style.color = "#86efac";
          } else {
            archBtn.disabled = false;
            archBtn.textContent = "Archive Failed - Retry";
          }
        } catch (e) {
          archBtn.disabled = false;
          archBtn.textContent = "Archive Failed - Retry";
        }
      };
      actionRow.appendChild(archBtn);
      chatBox.appendChild(actionRow);
      chatBox.scrollTop = chatBox.scrollHeight;
    }
    if (typeof speak === "function") speak(reply);
  } catch (err) {
    if (stream) stream.getTracks().forEach(t => t.stop());
    const msg = "Optical capture cancelled or permission denied.";
    addMessage("Jarvis", msg, "bot-msg");
  }
}
</script>

<script>
function jarvisTogglePause() {
  let handledLocal = false;
  try {
    if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.getPlayerState === "function") {
      const st = window._jarvisYtPlayer.getPlayerState();
      if (st === 1) { window._jarvisYtPlayer.pauseVideo(); handledLocal = true; }
      else if (st === 2 || st === 5 || st === -1) { window._jarvisYtPlayer.playVideo(); handledLocal = true; }
    }
  } catch (e) {}
  try {
    document.querySelectorAll("audio, video").forEach(a => {
      if (a && a.src) {
        if (!a.paused) { a.pause(); handledLocal = true; }
        else { a.play(); handledLocal = true; }
      }
    });
  } catch (e) {}
  fetch("/api/transport", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ action: "toggle_pause" })
  }).catch(() => {});
}

function jarvisSeek(deltaSec) {
  try {
    if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.getCurrentTime === "function") {
      const cur = window._jarvisYtPlayer.getCurrentTime() || 0;
      window._jarvisYtPlayer.seekTo(Math.max(0, cur + deltaSec), true);
    }
  } catch (e) {}
  try {
    document.querySelectorAll("audio, video").forEach(a => {
      if (a && a.src && !isNaN(a.currentTime)) {
        a.currentTime = Math.max(0, a.currentTime + deltaSec);
      }
    });
  } catch (e) {}
  fetch("/api/transport", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ action: deltaSec < 0 ? "seek_back_15" : "seek_fwd_15" })
  }).catch(() => {});
}
</script>

<script>
document.addEventListener("click", function(e) {
  const btn = e.target && e.target.closest ? e.target.closest("button") : null;
  if (btn) {
    setTimeout(() => btn.blur(), 10);
  }
}, true);
</script>

<script>
(function() {
  let _lastDur = 0;
  let _lastSyncId = 0;

  function fmtSec(s) {
    s = Math.max(0, Math.floor(s || 0));
    const m = Math.floor(s / 60);
    const sec = s % 60;
    return m + ":" + (sec < 10 ? "0" + sec : sec);
  }

  window.jarvisScrubClick = function(e) {
    const track = document.getElementById("jarvis-progress-track");
    if (!track) return;
    const rect = track.getBoundingClientRect();
    const ratio = Math.max(0, Math.min(1, (e.clientX - rect.left) / Math.max(1, rect.width)));

    try {
      if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.getDuration === "function") {
        const dur = window._jarvisYtPlayer.getDuration() || 0;
        if (dur > 0) {
          window._jarvisYtPlayer.seekTo(dur * ratio, true);
          return;
        }
      }
    } catch (err) {}

    let handledHtml = false;
    try {
      document.querySelectorAll("audio, video").forEach(a => {
        if (a && a.src && a.duration > 0) {
          a.currentTime = a.duration * ratio;
          handledHtml = true;
        }
      });
    } catch (err) {}
    if (handledHtml) return;

    if (_lastDur > 0) {
      fetch("/api/transport", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "seek_to", seconds: _lastDur * ratio })
      }).catch(() => {});
    }
  };

  setInterval(async function() {
    const curEl = document.getElementById("jarvis-time-cur");
    const durEl = document.getElementById("jarvis-time-dur");
    const fillEl = document.getElementById("jarvis-progress-fill");
    if (!curEl || !durEl || !fillEl) return;

    try {
      if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.getDuration === "function") {
        const dur = window._jarvisYtPlayer.getDuration() || 0;
        const cur = window._jarvisYtPlayer.getCurrentTime() || 0;
        if (dur > 0) {
          _lastDur = dur;
          curEl.textContent = fmtSec(cur);
          durEl.textContent = fmtSec(dur);
          fillEl.style.width = Math.min(100, (cur / dur) * 100).toFixed(1) + "%";
          return;
        }
      }
    } catch (err) {}

    const media = Array.from(document.querySelectorAll("audio, video")).find(a => a && a.src && a.duration > 0);
    if (media) {
      _lastDur = media.duration;
      curEl.textContent = fmtSec(media.currentTime);
      durEl.textContent = fmtSec(media.duration);
      fillEl.style.width = Math.min(100, (media.currentTime / media.duration) * 100).toFixed(1) + "%";
      return;
    }

    try {
      const r = await fetch("/api/transport/status");
      const d = await r.json();
      if (d && d.ok && d.duration_sec > 0) {
        _lastDur = d.duration_sec;
        curEl.textContent = fmtSec(d.position_sec);
        durEl.textContent = fmtSec(d.duration_sec);
        fillEl.style.width = Math.min(100, (d.position_sec / d.duration_sec) * 100).toFixed(1) + "%";
      }
    } catch (err) {}
  }, 500);

  // Poll synced Comms messages from JarvisHUD
  setInterval(async function() {
    try {
      const r = await fetch("/api/comms_sync?since=" + _lastSyncId);
      const d = await r.json();
      if (d && d.ok && Array.isArray(d.messages) && d.messages.length > 0) {
        _lastSyncId = d.latest_id || _lastSyncId;
        const chatBox = document.getElementById("chat-log") || document.getElementById("messages") || document.querySelector(".chat-messages");
        if (chatBox) {
          d.messages.forEach(m => {
            if (m.source === "web") return;
            const row = document.createElement("div");
            row.style.cssText = "padding:6px 10px; margin:4px 0; border-radius:8px; background:rgba(56,189,248,0.10); font-size:0.86rem;";
            row.innerHTML = "<strong style='color:#38BDF8;'>" + m.sender + " (HUD):</strong> " + m.message;
            chatBox.appendChild(row);
            chatBox.scrollTop = chatBox.scrollHeight;
          });
        }
      }
    } catch (err) {}
  }, 2000);
})();
</script>

<script>
(function() {
  window._jarvisAutoNext = true;
  window._jarvisRepeatSong = false;

  window.jarvisToggleRepeat = function() {
    window._jarvisRepeatSong = !window._jarvisRepeatSong;
    const btn = document.getElementById("jarvis-repeat-btn");
    if (btn) {
      btn.innerHTML = window._jarvisRepeatSong ? "&#128258; Repeat: ON" : "&#128258; Repeat: OFF";
      btn.classList.toggle("primary", window._jarvisRepeatSong);
    }
  };
  let _wasPlaying = false;
  let _autoAdvanceCooldown = 0;

  window.jarvisToggleAutoNext = function() {
    window._jarvisAutoNext = !window._jarvisAutoNext;
    const btn = document.getElementById("jarvis-autonext-btn");
    if (btn) {
      btn.innerHTML = window._jarvisAutoNext ? "&#128257; Auto-Next: ON" : "&#128257; Auto-Next: OFF";
    }
  };

  window.jarvisQuickSaveSong = async function() {
    const sel = document.getElementById("jarvis-add-pl-select");
    const tIn = document.getElementById("jarvis-add-song-title");
    const uIn = document.getElementById("jarvis-add-song-url");
    if (!tIn || !uIn) return;
    const playlist = sel ? sel.value : "Worship";
    const title = tIn.value.trim();
    const query = uIn.value.trim() || title;
    if (!title && !query) return;
    try {
      const r = await fetch("/api/playlists/add_song", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ playlist, title: title || query, query })
      });
      const d = await r.json();
      if (d && d.ok) {
        tIn.value = "";
        uIn.value = "";
        if (typeof loadPlaylists === "function") loadPlaylists();
        else location.reload();
      }
    } catch (e) {}
  };

  // Sync playlist dropdown options dynamically from #playlist-bar buttons
  setTimeout(function() {
    const sel = document.getElementById("jarvis-add-pl-select");
    const bar = document.getElementById("playlist-bar");
    if (sel && bar) {
      const names = Array.from(bar.querySelectorAll("button")).map(b => b.textContent.trim()).filter(Boolean);
      if (names.length > 0) {
        sel.innerHTML = names.map(n => `<option value="${n.replace(/"/g, '&quot;')}">${n}</option>`).join("");
      }
    }
  }, 1500);

  // Build & animate 28 glowing frequency bars
  const viz = document.getElementById("jarvis-web-visualizer");
  const bars = [];
  if (viz) {
    for (let i = 0; i < 28; i++) {
      const b = document.createElement("div");
      b.style.cssText = "flex:1; height:4px; border-radius:3px; background:linear-gradient(180deg, #38BDF8, #0284C7); box-shadow:0 0 6px rgba(56,189,248,0.45); transition:height 0.14s ease;";
      viz.appendChild(b);
      bars.push(b);
    }
  }

  setInterval(async function() {
    let active = false;
    let nearEnd = false;

    try {
      if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.getPlayerState === "function") {
        const st = window._jarvisYtPlayer.getPlayerState();
        if (st === 1) active = true;
        if (st === 0 && _wasPlaying) nearEnd = true;
      }
    } catch (e) {}

    try {
      const media = Array.from(document.querySelectorAll("audio, video")).find(a => a && a.src);
      if (media) {
        if (!media.paused && !media.ended) active = true;
        if (media.ended && _wasPlaying) nearEnd = true;
      }
    } catch (e) {}

    if (!active) {
      try {
        const r = await fetch("/api/transport/status");
        const d = await r.json();
        if (d && d.ok) {
          if (d.status === "playing") {
            active = true;
            window._jarvisVlcWasPlaying = true;
          } else if (d.status === "stopped" && window._jarvisVlcFallbackActive && window._jarvisVlcWasPlaying) {
            window._jarvisVlcWasPlaying = false;
            window._jarvisVlcFallbackActive = false;
            nearEnd = true;
          }
          if (d.duration_sec > 3 && d.position_sec >= d.duration_sec - 1.0 && _wasPlaying) {
            window._jarvisVlcWasPlaying = false;
            window._jarvisVlcFallbackActive = false;
            nearEnd = true;
          }
        }
      } catch (e) {}
    }

    if (active) _wasPlaying = true;

    // Repeat current track or auto-advance to next track when song finishes
    if (nearEnd && Date.now() > _autoAdvanceCooldown) {
      if (window._jarvisRepeatSong) {
        _wasPlaying = false;
        _autoAdvanceCooldown = Date.now() + 4000;
        try {
          if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.seekTo === "function") {
            window._jarvisYtPlayer.seekTo(0, true);
            window._jarvisYtPlayer.playVideo();
          } else {
            const media = Array.from(document.querySelectorAll("audio, video")).find(a => a && a.src);
            if (media) { media.currentTime = 0; media.play(); }
            else if (typeof playTrackAt === "function") { playTrackAt(typeof activeIdx === "number" && activeIdx >= 0 ? activeIdx : 0); }
          }
        } catch (e) {}
      } else if (window._jarvisAutoNext) {
        _wasPlaying = false;
        _autoAdvanceCooldown = Date.now() + 4000;
        if (typeof queueAction === "function") queueAction("next");
      }
    }

    // Animate visualizer bars
    if (bars.length > 0) {
      bars.forEach((b, idx) => {
        if (active) {
          const wave = Math.sin(Date.now() / 140 + idx * 0.55) * 0.5 + 0.5;
          const rand = Math.random() * 0.65 + 0.35;
          const h = Math.max(4, Math.round((wave * 12 + rand * 10)));
          b.style.height = h + "px";
          b.style.opacity = "0.95";
        } else {
          b.style.height = "3px";
          b.style.opacity = "0.28";
        }
      });
    }
  }, 180);
})();
</script>


</html>
"""


from fastapi import FastAPI
app = FastAPI()

# --- LEGAL NOTICE (TERMS OF SERVICE & PRIVACY POLICY) INJECTOR ---
@app.middleware("http")
async def _inject_legal_modals(request: Request, call_next):
    response = await call_next(request)
    content_type = response.headers.get("content-type", "")
    if "text/html" not in content_type.lower():
        return response

    body_bytes = b""
    async for chunk in response.body_iterator:
        body_bytes += chunk

    html = body_bytes.decode("utf-8", errors="replace")
    if "id=\"vc-legal-footer\"" in html or "" not in html.lower():
        from fastapi.responses import Response
        headers = dict(response.headers)
        headers.pop("content-length", None)
        return Response(content=body_bytes, status_code=response.status_code, headers=headers, media_type="text/html")

    legal_snippet = """
<style>
  #vc-legal-footer {
    position: fixed; bottom: 8px; right: 14px; z-index: 9998;
    font-family: system-ui, -apple-system, sans-serif; font-size: 11.5px;
    color: rgba(148, 163, 184, 0.78); background: rgba(5, 8, 17, 0.72);
    padding: 4px 10px; border-radius: 999px; border: 1px solid rgba(148, 163, 184, 0.18);
    backdrop-filter: blur(6px);
  }
  #vc-legal-footer a {
    color: #7dd3fc; text-decoration: none; cursor: pointer; margin: 0 4px;
  }
  #vc-legal-footer a:hover { text-decoration: underline; }
  .vc-legal-backdrop {
    display: none; position: fixed; inset: 0; z-index: 10000;
    background: rgba(2, 6, 23, 0.82); backdrop-filter: blur(6px);
    align-items: center; justify-content: center; padding: 16px;
  }
  .vc-legal-backdrop.open { display: flex; }
  .vc-legal-modal {
    width: 100%; max-width: 620px; max-height: 82vh; overflow-y: auto;
    background: #0b1120; color: #e2e8f0; border: 1px solid rgba(0, 243, 255, 0.3);
    border-radius: 14px; padding: 24px 26px; font-family: system-ui, -apple-system, sans-serif;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.65); line-height: 1.55; font-size: 0.9rem;
  }
  .vc-legal-modal h2 { margin: 0 0 12px; color: #00f3ff; font-size: 1.25rem; }
  .vc-legal-modal h3 { margin: 16px 0 6px; color: #f8fafc; font-size: 0.98rem; }
  .vc-legal-modal p, .vc-legal-modal li { color: #cbd5e1; margin: 0 0 10px; }
  .vc-legal-modal ul { padding-left: 20px; margin: 0 0 12px; }
  .vc-legal-close {
    margin-top: 14px; padding: 9px 18px; border: none; border-radius: 8px;
    background: linear-gradient(90deg, #00f3ff, #3b82f6); color: #020617;
    font-weight: 600; cursor: pointer;
  }
</style>

<div id="vc-legal-footer">
  <a onclick="document.getElementById('vc-tos-modal').classList.add('open')">Terms of Service</a> &middot;
  <a onclick="document.getElementById('vc-privacy-modal').classList.add('open')">Privacy Policy</a>
</div>

<div id="vc-tos-modal" class="vc-legal-backdrop" onclick="if(event.target===this)this.classList.remove('open')">
  <div class="vc-legal-modal">
    <h2>Terms of Service</h2>
    <p><strong>Effective Date:</strong> December 2026</p>
    <h3>1. Acceptance of Terms</h3>
    <p>By accessing or using Vision ("the Service"), you agree to these Terms of Service. Access codes are licensed strictly to authorized users and may be revoked for sharing, abuse, or unauthorized automated scraping.</p>
    <h3>2. AI Accuracy &amp; "As-Is" Disclaimer</h3>
    <p>Vision uses large language models to generate responses, code, and analysis. AI outputs may contain inaccuracies, omissions, or hallucinations. The Service is provided <strong>"AS IS"</strong> without warranties of any kind. You must independently verify all outputs before relying on them for financial, legal, medical, engineering, or business decisions.</p>
    <h3>3. Acceptable Use</h3>
    <ul>
      <li>You agree not to use the Service for unlawful purposes, malware generation, harassment, or infringement of third-party intellectual property rights.</li>
      <li>You remain responsible for your own API keys and usage quotas configured in the interface.</li>
    </ul>
    <h3>4. Limitation of Liability</h3>
    <p>To the maximum extent permitted by applicable law, the operator of Vision shall not be liable for any indirect, incidental, consequential, or data-loss damages arising from your use of the Service. Total cumulative liability is limited to the fees paid by you for the Service during the preceding three (3) months.</p>
    <button class="vc-legal-close" onclick="document.getElementById('vc-tos-modal').classList.remove('open')">Close</button>
  </div>
</div>

<div id="vc-privacy-modal" class="vc-legal-backdrop" onclick="if(event.target===this)this.classList.remove('open')">
  <div class="vc-legal-modal">
    <h2>Privacy Policy</h2>
    <p><strong>Effective Date:</strong> December 2026</p>
    <h3>1. Information Stored &amp; Processed</h3>
    <ul>
      <li><strong>Browser Storage:</strong> Your interface settings and optional bring-your-own API keys are stored locally in your browser (<code>localStorage</code>) unless explicitly submitted in a request.</li>
      <li><strong>Session Cookies:</strong> An essential <code>HttpOnly</code> authentication cookie (<code>vc_access_token</code>) is used solely to keep your authorized session unlocked.</li>
      <li><strong>Server Logs:</strong> Standard hosting infrastructure logs (IP address, request timestamps, error diagnostics) are processed to maintain uptime and security.</li>
    </ul>
    <h3>2. Third-Party AI Processing (Google Gemini API)</h3>
    <p>When you submit prompts, files, or queries, that content is transmitted to third-party AI model providers?specifically the <strong>Google Gemini API</strong>?to generate responses. Do not submit sensitive personal data, passwords, payment card details, or confidential medical/financial records into prompts.</p>
    <h3>3. Your Privacy Rights</h3>
    <p>You may clear your locally stored settings and API keys at any time by clearing your browser storage or logging out. California and international users may contact the site operator to request deletion of server-side access records.</p>
    <button class="vc-legal-close" onclick="document.getElementById('vc-privacy-modal').classList.remove('open')">Close</button>
  </div>
</div>
"""

    html = re.sub(r"", legal_snippet, html, count=1, flags=re.IGNORECASE)
    from fastapi.responses import Response
    headers = dict(response.headers)
    headers.pop("content-length", None)
    return Response(content=html.encode("utf-8"), status_code=response.status_code, headers=headers, media_type="text/html")


# --- BUYER ACCESS CODE GATE & CLOUD SAAS GUARD ---
@app.middleware("http")
async def _buyer_access_and_cloud_guard(request: Request, call_next):
    from fastapi.responses import HTMLResponse, JSONResponse

    # 1. Block disk-editing self-upgrade routes in hosted cloud mode
    if os.environ.get("CLOUD_MODE") == "1" and request.url.path in ("/upgrade", "/rollback", "/api/upgrade", "/api/rollback"):
        return JSONResponse({"ok": False, "error": "Self-modification routes are disabled in hosted cloud mode."}, status_code=403)

    # 2. Enforce BUYER_ACCESS_CODE gate when set in cloud environment
    required_code = os.environ.get("BUYER_ACCESS_CODE", "").strip()
    if not required_code:
        return await call_next(request)

    import hashlib, hmac
    expected_token = hashlib.sha256(f"vc_gate:{required_code}".encode("utf-8")).hexdigest()

    if request.url.path == "/api/unlock-access" and request.method == "POST":
        try:
            body = await request.json()
            submitted = str(body.get("code", "")).strip()
        except Exception:
            submitted = ""
        if submitted and hmac.compare_digest(submitted, required_code):
            resp = JSONResponse({"ok": True})
            resp.set_cookie(
                key="vc_access_token",
                value=expected_token,
                max_age=60 * 60 * 24 * 30,
                httponly=True,
                samesite="lax",
            )
            return resp
        return JSONResponse({"ok": False, "error": "Invalid buyer access code."}, status_code=401)

    cookie_val = request.cookies.get("vc_access_token", "")
    if cookie_val and hmac.compare_digest(cookie_val, expected_token):
        return await call_next(request)

    if request.url.path.startswith("/api/"):
        return JSONResponse({"ok": False, "error": "Buyer access code required."}, status_code=401)

    gate_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Jarvis ? Authorized Access</title>
<style>
  body { margin:0; min-height:100vh; display:flex; align-items:center; justify-content:center;
         background:#050811; color:#e2e8f0; font-family:system-ui,-apple-system,sans-serif; }
  .card { width:100%; max-width:380px; padding:32px; border-radius:16px;
          background:rgba(15,23,42,0.9); border:1px solid rgba(0,243,255,0.3);
          box-shadow:0 0 35px rgba(0,243,255,0.12); text-align:center; }
  h1 { margin:0 0 8px; font-size:1.5rem; letter-spacing:0.06em; color:#00f3ff; }
  p { margin:0 0 22px; font-size:0.9rem; color:#94a3b8; }
  input { width:100%; box-sizing:border-box; padding:12px 14px; border-radius:10px;
          border:1px solid #334155; background:#0b1120; color:#fff; font-size:1rem;
          outline:none; margin-bottom:14px; text-align:center; letter-spacing:0.12em; }
  input:focus { border-color:#00f3ff; }
  button { width:100%; padding:12px; border:none; border-radius:10px; font-weight:600;
           font-size:1rem; cursor:pointer; background:linear-gradient(90deg,#00f3ff,#3b82f6); color:#020617; }
  #err { margin-top:12px; color:#fb7185; font-size:0.85rem; min-height:1.2em; }
</style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="card">
    <h1>J.A.R.V.I.S.</h1>
    <p>Enter your buyer access code to unlock the platform.</p>
    <form id="gate-form">
      <input id="code-input" type="password" placeholder="ACCESS CODE" autocomplete="off" required />
      <button type="submit">Unlock Jarvis</button>
    </form>
    <div id="err"></div>
  </div>
  <script>
    document.getElementById("gate-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const err = document.getElementById("err");
      err.textContent = "";
      const code = document.getElementById("code-input").value;
      const res = await fetch("/api/unlock-access", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ code })
      });
      const data = await res.json();
      if (data.ok) { window.location.reload(); }
      else { err.textContent = data.error || "Invalid access code."; }
    });
  </script>

</html>"""
    return HTMLResponse(gate_html, status_code=401)



Jarvis_LOCATION_PATH = pathlib.Path(__file__).with_name("jarvis_location.json")
_DEFAULT_LOCATION = {
    "name": "Ramona, CA",
    "latitude": 33.0417,
    "longitude": -116.8681,
    "timezone": "America/Los_Angeles"
}

def _get_active_location() -> dict:
    if Jarvis_LOCATION_PATH.exists():
        try:
            data = json.loads(Jarvis_LOCATION_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "latitude" in data and "longitude" in data:
                return data
        except Exception:
            pass
    return dict(_DEFAULT_LOCATION)

# --- UNIFIED jarvis TOP NAVIGATION & MINI NOW-PLAYING BAR MIDDLEWARE ---
_Jarvis_SHARED_NAV_ROUTES = {"/", "/comms", "/music", "/studio", "/academy", "/tactical", "/holo", "/vault", "/workbench", "/weather", "/upgrade", "/builder", "/store", "/launcher", "/media", "/settings", "/hoops", "/focus", "/sketch", "/periodic", "/automations"}

_Jarvis_SHARED_NAV_SNIPPET = """
<style id="jarvis-global-nav-style">
  #jarvis-global-bar {
    position: sticky;
    top: 0;
    z-index: 99999;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 9px 18px;
    background: rgba(3, 9, 20, 0.96);
    border-bottom: 1px solid rgba(0, 243, 255, 0.35);
    box-shadow: 0 4px 22px rgba(0, 0, 0, 0.65);
    font-family: "Segoe UI", system-ui, sans-serif;
    backdrop-filter: blur(10px);
  }
  #jarvis-global-bar .sgb-brand {
    font-size: 0.92rem;
    font-weight: 800;
    letter-spacing: 2px;
    color: #00f3ff;
    text-shadow: 0 0 10px rgba(0, 243, 255, 0.45);
    white-space: nowrap;
  }
  #jarvis-global-bar .sgb-links {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  #jarvis-global-bar .sgb-link {
    text-decoration: none;
    color: #9ed8f5;
    background: rgba(0, 243, 255, 0.08);
    border: 1px solid rgba(0, 243, 255, 0.24);
    padding: 5px 10px;
    border-radius: 6px;
    font-size: 0.78rem;
    letter-spacing: 0.4px;
    transition: all 0.18s;
  }
  #jarvis-global-bar .sgb-link:hover {
    background: rgba(0, 243, 255, 0.22);
    color: #ffffff;
  }
  #jarvis-global-bar .sgb-link.active {
    background: #00f3ff;
    color: #03101f;
    font-weight: 700;
    border-color: #00f3ff;
  }
  #jarvis-global-bar .sgb-player {
    display: flex;
    align-items: center;
    gap: 7px;
    background: rgba(8, 20, 38, 0.92);
    border: 1px solid rgba(255, 174, 0, 0.35);
    border-radius: 999px;
    padding: 4px 10px;
    max-width: 340px;
  }
  #jarvis-global-bar .sgb-track {
    font-size: 0.76rem;
    color: #ffd479;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-width: 175px;
  }
  #jarvis-global-bar .sgb-pbtn {
    background: rgba(255, 174, 0, 0.14);
    border: 1px solid rgba(255, 174, 0, 0.45);
    color: #ffae00;
    border-radius: 999px;
    padding: 2px 8px;
    font-size: 0.72rem;
    cursor: pointer;
  }
  #jarvis-global-bar .sgb-pbtn:hover {
    background: rgba(255, 174, 0, 0.28);
  }
  #jarvis-global-bar .sgb-clock {
    font-size: 0.76rem;
    color: #7aa2c4;
    letter-spacing: 1px;
    white-space: nowrap;
  }
</style>
<nav id="jarvis-global-bar">
  <div class="sgb-brand">jarvis // OS</div>
  <div class="sgb-links">
    <a class="sgb-link" data-path="/" href="/">Main HUD</a>
    <a class="sgb-link" data-path="/launcher" href="/launcher">All Apps</a>
    <a class="sgb-link" data-path="/workbench" href="/workbench">Workbench</a>
    <a class="sgb-link" data-path="/builder" href="/builder">Forge</a>
    <a class="sgb-link" data-path="/store" href="/store">App Store</a>
    <span id="sgb-pinned-slot" style="display:inline-flex; flex-wrap:wrap; gap:6px; align-items:center;"></span>
    <span style="margin-left:auto; display:inline-flex; gap:10px; align-items:center;">
      <button type="button" id="sgb-loc-pill" onclick="window.promptjarvisLocation && window.promptjarvisLocation()" style="background:rgba(0,243,255,0.1); border:1px solid var(--border); color:var(--cyan); padding:3px 10px; border-radius:999px; font-size:0.74rem; font-weight:600; cursor:pointer;" title="Click to change active jarvis location">?? Ramona, CA</button>
      <span id="sgb-theme-controls" style="display:inline-flex; gap:5px; align-items:center;" title="jarvis Armor Theme Protocols">
      <button type="button" onclick="window.setjarvisTheme && window.setjarvisTheme('cyan')" style="width:14px; height:14px; border-radius:50%; border:1px solid rgba(255,255,255,0.55); background:#00f3ff; cursor:pointer; padding:0;" title="Standard Cyan (Mark VII)"></button>
      <button type="button" onclick="window.setJarvisTheme && window.setJarvisTheme('crimson')" style="width:14px; height:14px; border-radius:50%; border:1px solid rgba(255,255,255,0.55); background:#ff2a55; cursor:pointer; padding:0;" title="Stealth Crimson (Mark XLII)"></button>
      <button type="button" onclick="window.setJarvisTheme && window.setJarvisTheme('gold')" style="width:14px; height:14px; border-radius:50%; border:1px solid rgba(255,255,255,0.55); background:#ffae00; cursor:pointer; padding:0;" title="Overdrive Gold (Mark LXXXV)"></button>
    </span>
    <style id="jarvis-global-theme-style">
      html[data-jarvis-theme="crimson"] {
        --cyan: #ff3b6b !important;
        --blue: #e11d48 !important;
        --border: rgba(255, 59, 107, 0.34) !important;
        --bg: #120409 !important;
        --panel: rgba(34, 8, 18, 0.94) !important;
        --text: #ffeef2 !important;
        --muted: #c98a9b !important;
      }
      html[data-jarvis-theme="crimson"] body {
        background: radial-gradient(circle at 50% 10%, #2d0916 0%, #0d0307 72%) !important;
      }
      html[data-jarvis-theme="gold"] {
        --cyan: #ffbe2e !important;
        --blue: #d97706 !important;
        --border: rgba(255, 190, 46, 0.36) !important;
        --bg: #110c03 !important;
        --panel: rgba(34, 24, 7, 0.94) !important;
        --text: #fff8e7 !important;
        --muted: #cbb482 !important;
      }
      html[data-jarvis-theme="gold"] body {
        background: radial-gradient(circle at 50% 10%, #2e2007 0%, #0c0802 72%) !important;
      }
    </style>
    <script>
      (function(){
        const THEMES = {
          cyan: { label: "Standard Cyan (Mark VII)" },
          crimson: { label: "Stealth Crimson (Mark XLII)" },
          gold: { label: "Overdrive Gold (Mark LXXXV)" }
        };
        window.setJarvisTheme = function(mode) {
          const key = THEMES[mode] ? mode : "cyan";
          document.documentElement.setAttribute("data-jarvis-theme", key);
          try { localStorage.setItem("jarvis_hud_theme", key); } catch(e) {}
          return THEMES[key].label;
        };
        try {
          const saved = localStorage.getItem("jarvis_hud_theme") || "cyan";
          window.setjarvisTheme(saved);
        } catch(e) {}
        window.addEventListener("storage", function(ev) {
          if (ev.key === "jarvis_hud_theme" && ev.newValue) {
            window.setjarvisTheme(ev.newValue);
          }
        });

        async function refreshJarvisLocPill() {
          try {
            const r = await fetch("/api/location");
            const d = await r.json();
            const pill = document.getElementById("sgb-loc-pill");
            if (pill && d.ok && d.location) {
              pill.textContent = "?? " + d.location.name;
            }
          } catch(e) {}
        }

        window.promptjarvisLocation = async function() {
          const val = window.prompt("Enter a new city or location (or type RESET for Ramona, CA):");
          if (!val || !val.trim()) return;
          const isReset = val.trim().toUpperCase() === "RESET";
          const res = await fetch("/api/location", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(isReset ? { reset: true } : { query: val.trim() })
          });
          const d = await res.json();
          if (d.ok && d.location) {
            refreshjarvisLocPill();

        window.playQuickJarvisSfx = function(kind) {
          try {
            const AC = window.AudioContext || window.webkitAudioContext;
            const ac = new AC();
            const o = ac.createOscillator();
            const g = ac.createGain();
            o.connect(g); g.connect(ac.destination);
            const t = ac.currentTime;
            if (kind === "repulsor") {
              o.type = "sawtooth"; o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(1400, t + 0.5);
            } else if (kind === "lock") {
              o.type = "square"; o.frequency.setValueAtTime(880, t); o.frequency.setValueAtTime(1320, t + 0.08);
            } else if (kind === "alert") {
              o.type = "sawtooth"; o.frequency.setValueAtTime(520, t); o.frequency.linearRampToValueAtTime(860, t + 0.25);
            } else {
              o.type = "sine"; o.frequency.setValueAtTime(340, t); o.frequency.exponentialRampToValueAtTime(940, t + 0.32);
            }
            g.gain.setValueAtTime(0.25, t);
            g.gain.exponentialRampToValueAtTime(0.001, t + 0.55);
            o.start(t); o.stop(t + 0.56);
          } catch(e) {}
        };

        window.runJarvisAutomation = async function(macro) {
          if (!macro || !Array.isArray(macro.steps)) return;
          let targetUrl = null;
          for (const step of macro.steps) {
            if (step.type === "theme" && window.setJarvisTheme) {
              window.setJarvisTheme(step.value);
            } else if (step.type === "sfx") {
              window.playQuickjarvisSfx(step.value);
            } else if (step.type === "location" && step.value) {
              const isReset = /^(?:default|ramona|reset)$/i.test(step.value.trim());
              await fetch("/api/location", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(isReset ? { reset: true } : { query: step.value.trim() })
              });
              refreshJarvisLocPill();
            } else if (step.type === "speak" && step.value) {
              if (typeof speak === "function") speak(step.value);
              else if ("speechSynthesis" in window) {
                window.speechSynthesis.speak(new SpeechSynthesisUtterance(step.value));
              }
            } else if (step.type === "navigate" && step.value) {
              targetUrl = step.value;
            }
          }
          if (targetUrl) {
            setTimeout(() => { window.location.href = targetUrl; }, 1350);
          }
        };
            if (window.location.pathname === "/weather") window.location.reload();
          } else {
            alert(d.error || "Could not update location.");
          }
        };

        refreshJarvisLocPill();
      })();
    </script>
    </span>
    <script>
      (function(){
        try {
          const slot = document.getElementById("sgb-pinned-slot");
          const pins = JSON.parse(localStorage.getItem("jarvis_pinned_shortcuts") || "[]");
          if (slot && Array.isArray(pins) && pins.length) {
            const cur = window.location.pathname;
            slot.innerHTML = pins.map(item => {
              const active = cur === item.href ? " active" : "";
              const safeTitle = String(item.title || "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
              const safeHref = String(item.href || "/").replace(/"/g,"&quot;");
              return `<a class="sgb-link${active}" data-path="${safeHref}" href="${safeHref}">${safeTitle}</a>`;
            }).join("");
          }
        } catch(e) {}
      })();
    </script>
  </div>
  <div class="sgb-player">
    <span class="sgb-track" id="sgb-now-playing">Audio Idle</span>
    <button class="sgb-pbtn" id="sgb-toggle-btn" onclick="sgbMusicCmd('toggle')" title="Play / Pause">Play/Pause</button>
    <button class="sgb-pbtn" onclick="sgbMusicCmd('next')" title="Next Track">Next</button>
  </div>
  <div class="sgb-clock" id="sgb-clock">--:--</div>
</nav>
<script>
(function() {
  const path = window.location.pathname.replace(/\\/$/, "") || "/";
  document.querySelectorAll("#jarvis-global-bar .sgb-link").forEach(a => {
    if (a.getAttribute("data-path") === path) a.classList.add("active");
  });

  function updateSgbClock() {
    const el = document.getElementById("sgb-clock");
    if (el) el.textContent = new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });
  }
  updateSgbClock();
  setInterval(updateSgbClock, 1000);

  async function pollSgbMusic() {
    try {
      const res = await fetch("/music/state");
      if (!res.ok) return;
      const d = await res.json();
      const label = document.getElementById("sgb-now-playing");
      const btn = document.getElementById("sgb-toggle-btn");
      const track = d.now_playing || d.title || d.current_track || (d.current && d.current.title) || "";
      const playing = Boolean(d.is_playing || d.playing);
      if (label) label.textContent = track ? (playing ? "Playing: " : "Paused: ") + track : "Audio Idle";
      if (btn) btn.textContent = playing ? "Pause" : "Play";
    } catch (e) {}
  }

  window.sgbMusicCmd = async function(action) {
    try {
      await fetch("/music/control", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action })
      });
      setTimeout(pollSgbMusic, 300);
    } catch (e) {}
  };

  pollSgbMusic();
  setInterval(pollSgbMusic, 3000);
})();
</script>
"""

@app.middleware("http")
async def inject_jarvis_global_nav(request, call_next):
    import re
    from fastapi.responses import Response
    response = await call_next(request)
    path = request.url.path.rstrip("/") or "/"
    if path not in _Jarvis_SHARED_NAV_ROUTES:
        return response
    ctype = response.headers.get("content-type", "")
    if "text/html" not in ctype:
        return response

    body_chunks = [chunk async for chunk in response.body_iterator]
    html_text = b"".join(body_chunks).decode("utf-8", errors="replace")

    if 'id="jarvis-global-bar"' not in html_text:
        if path != "/":
            html_text = re.sub(r"<header\b[^>]*>.*?</header>", "", html_text, count=1, flags=re.IGNORECASE | re.DOTALL)
        html_text = re.sub(r"(<body\b[^>]*>)", r"\1" + _Jarvis_SHARED_NAV_SNIPPET, html_text, count=1, flags=re.IGNORECASE)

    headers = dict(response.headers)
    headers.pop("content-length", None)
    return Response(content=html_text, status_code=response.status_code, headers=headers, media_type="text/html")

@app.get("/", response_class=HTMLResponse)
def home():
    return WEBSITE_HTML


class ChatRequest(BaseModel):
    text: str

class UpgradeRequest(BaseModel):
    password: str
    instruction: str

@app.get("/telemetry")
def telemetry():
    return {"status": "online"}

JARVIS_SYNCED_COMMS = []

@app.get("/api/comms_sync")
async def jarvis_get_comms_sync(since: int = 0):
    items = [m for m in JARVIS_SYNCED_COMMS if m.get("id", 0) > since]
    return {"ok": True, "messages": items, "latest_id": JARVIS_SYNCED_COMMS[-1]["id"] if JARVIS_SYNCED_COMMS else 0}

@app.post("/api/comms_sync")
async def jarvis_post_comms_sync(request: Request):
    try:
        data = await request.json()
    except Exception:
        data = {}
    sender = str(data.get("sender", "Jarvis")).strip() or "Jarvis"
    message = str(data.get("message", "")).strip()
    source = str(data.get("source", "hud")).strip()
    if message:
        next_id = (JARVIS_SYNCED_COMMS[-1]["id"] + 1) if JARVIS_SYNCED_COMMS else 1
        JARVIS_SYNCED_COMMS.append({"id": next_id, "sender": sender, "message": message, "source": source})
        if len(JARVIS_SYNCED_COMMS) > 120:
            del JARVIS_SYNCED_COMMS[:-120]
        return {"ok": True, "id": next_id}
    return {"ok": False}

@app.get("/api/transport/status")
async def jarvis_transport_status():
    player = JARVIS_MUSIC_STATE.get("player")
    pos_sec, dur_sec = 0.0, 0.0
    if player:
        try:
            pos_sec = max(0.0, player.get_time() / 1000.0)
            dur_sec = max(0.0, player.get_length() / 1000.0)
        except Exception:
            pass
    return {
        "ok": True,
        "status": JARVIS_MUSIC_STATE.get("status", "stopped"),
        "title": JARVIS_MUSIC_STATE.get("title", ""),
        "position_sec": round(pos_sec, 1),
        "duration_sec": round(dur_sec, 1),
    }

@app.post("/api/playlists/add_song")
async def jarvis_add_song_to_playlist(request: Request):
    try:
        data = await request.json()
    except Exception:
        data = {}
    playlist_name = str(data.get("playlist", "Worship")).strip() or "Worship"
    title = str(data.get("title", "")).strip()
    url_or_query = str(data.get("query", "")).strip()
    if not url_or_query and not title:
        return {"ok": False, "error": "Missing song title or YouTube link"}
    entry_title = title or url_or_query
    entry_query = url_or_query or title
    if playlist_name not in JARVIS_PLAYLISTS:
        JARVIS_PLAYLISTS[playlist_name] = []
    JARVIS_PLAYLISTS[playlist_name].append({"title": entry_title, "query": entry_query})
    try:
        Jarvis_save_playlists(JARVIS_PLAYLISTS)
    except Exception:
        pass
    return {"ok": True, "playlist": playlist_name, "count": len(JARVIS_PLAYLISTS[playlist_name])}

@app.post("/api/transport")
async def jarvis_transport_endpoint(request: Request):
    try:
        data = await request.json()
    except Exception:
        data = {}
    act = str(data.get("action", "")).strip().lower()
    if act == "toggle_pause":
        st = JARVIS_MUSIC_STATE.get("status", "stopped")
        if st == "playing":
            Jarvis_vlc_pause()
            return {"ok": True, "status": "paused"}
        else:
            Jarvis_vlc_resume()
            return {"ok": True, "status": "playing"}
    elif act == "seek_back_15":
        pos = Jarvis_vlc_seek(-15)
        return {"ok": True, "position_sec": pos}
    elif act == "seek_fwd_15":
        pos = Jarvis_vlc_seek(15)
        return {"ok": True, "position_sec": pos}
    elif act == "seek_to":
        target = float(data.get("seconds", 0))
        player = JARVIS_MUSIC_STATE.get("player")
        if player:
            try:
                ms = max(0, int(target * 1000))
                player.set_time(ms)
                JARVIS_MUSIC_STATE["paused_time_ms"] = ms
                return {"ok": True, "position_sec": round(target, 1)}
            except Exception:
                pass
    return {"ok": False}

@app.post("/self-upgrade")
def self_upgrade(req: UpgradeRequest):
    expected = os.environ.get("jarvis_ADMIN_PASS", "jarvis2026!")
    if req.password != expected:
        return {"ok": False, "message": "Access denied: invalid authorization password."}
    try:
        target_file = pathlib.Path(__file__).resolve()
        backup_file = target_file.with_suffix(".py.bak")
        current_code = target_file.read_text(encoding="utf-8")
        backup_file.write_text(current_code, encoding="utf-8")
        prompt = (
            "You are modifying a Python FastAPI web application file (jarvis_website.py). "
            "Apply ONLY the requested upgrade cleanly without breaking existing routes or syntax. "
            "Return ONLY the complete valid Python file contents with no markdown fences.\n\n"
            f"UPGRADE INSTRUCTION: {req.instruction}\n\n"
            f"CURRENT CODE:\n{current_code}"
        )
        resp = jarvis.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
        new_code = resp.text.strip()
        if new_code.startswith("```"):
            new_code = "\n".join(new_code.splitlines()[1:])
            if new_code.endswith("```"):
                new_code = new_code[:-3].strip()
        compile(new_code, str(target_file), "exec")
        target_file.write_text(new_code, encoding="utf-8")
        threading.Timer(1.5, lambda: os.execv(sys.executable, [sys.executable] + sys.argv)).start()
        return {"ok": True, "message": "Upgrade compiled and verified. Reloading jarvis core..."}
    except Exception as e:
        return {"ok": False, "message": f"Upgrade aborted (rolled back): {e}"}

class UndoRequest(BaseModel):
    password: str

@app.post("/undo-upgrade")
def undo_upgrade(req: UndoRequest):
    expected = os.environ.get("jarvis_ADMIN_PASS", "jarvis2026!")
    if req.password != expected:
        return {"ok": False, "message": "Access denied: invalid authorization password."}
    try:
        target_file = pathlib.Path(__file__).resolve()
        backup_file = target_file.with_suffix(".py.bak")
        if not backup_file.exists():
            return {"ok": False, "message": "No backup file (jarvis_website.py.bak) found to restore."}
        backup_code = backup_file.read_text(encoding="utf-8")
        compile(backup_code, str(backup_file), "exec")
        target_file.write_text(backup_code, encoding="utf-8")
        threading.Timer(1.5, lambda: os.execv(sys.executable, [sys.executable] + sys.argv)).start()
        return {"ok": True, "message": "Previous backup verified and restored. Reloading jarvis core..."}
    except Exception as e:
        return {"ok": False, "message": f"Rollback failed: {e}"}




def Jarvis_press_media_key(vk_code: int, times: int = 1):
    try:
        for _ in range(max(1, times)):
            ctypes.windll.user32.keybd_event(vk_code, 0, 0, 0)
            ctypes.windll.user32.keybd_event(vk_code, 0, 2, 0)
            time.sleep(0.03)
    except Exception:
        pass

def Jarvis_set_volume(level: int) -> int:
    level = max(0, min(100, int(level)))
    try:
        from ctypes import cast, POINTER
        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        volume.SetMasterVolumeLevelScalar(level / 100.0, None)
        return level
    except Exception:
        # Fallback: reset to 0 via 50 steps of VK_VOLUME_DOWN (0xAE), then step up via VK_VOLUME_UP (0xAF)
        Jarvis_press_media_key(0xAE, times=50)
        steps = round(level / 2)
        if steps > 0:
            Jarvis_press_media_key(0xAF, times=steps)
        return steps * 2

def Jarvis_open_app(target: str) -> str:
    t = target.strip().lower()
    app_map = {
        "spotify": "spotify:",
        "chrome": "chrome",
        "google chrome": "chrome",
        "edge": "msedge",
        "vs code": "code",
        "vscode": "code",
        "discord": "discord:",
        "notepad": "notepad",
        "calculator": "calc",
        "terminal": "wt",
        "explorer": "explorer",
    }
    cmd = app_map.get(t, target.strip())
    try:
        os.startfile(cmd)
        return f"Opening {target}."
    except Exception:
        try:
            subprocess.Popen(cmd, shell=True)
            return f"Launching {target}."
        except Exception as e:
            return f"Unable to open {target}: {e}"

def jarvis_handle_system_command(raw_text: str):
    t = (raw_text or "").strip()
    # Strip optional wake word prefix ("jarvis, ...")
    t = re.sub(r"^(?:hey|ok|okay)?\s*vision(?:\s*core)?[\s,.:;?!-]+", "", t, flags=re.I).strip()
    tl = t.lower()

    if "volume" in tl and re.search(r"\d+", t):
        level = int(re.search(r"\d+", t).group())
        actual = Jarvis_set_volume(level)
        return {"reply": f"Volume set to {actual} percent."}

    elif "volume up" in tl or "turn it up" in tl:
        Jarvis_press_media_key(0xAF, times=5)
        return {"reply": "Turning the volume up."}

    elif "volume down" in tl or "turn it down" in tl:
        Jarvis_press_media_key(0xAE, times=5)
        return {"reply": "Turning the volume down."}

    elif "mute" in tl or "unmute" in tl:
        Jarvis_press_media_key(0xAD)
        return {"reply": "Audio toggled."}

    elif tl == "play music":
        Jarvis_press_media_key(0xB3)
        return {"reply": "Done."}

    elif "next song" in tl or "next track" in tl or tl == "skip" or "skip track" in tl or "skip song" in tl:
        Jarvis_press_media_key(0xB0)
        return {"reply": "Skipping to the next track."}

    elif "previous song" in tl or "previous track" in tl or "go back" in tl:
        Jarvis_press_media_key(0xB1)
        return {"reply": "Going back to the previous track."}

    elif tl.startswith("open ") or tl.startswith("launch "):
        target = re.split(r"(?:open|launch)", tl, maxsplit=1)[1].strip(" .!?")
        return {"reply": Jarvis_open_app(target)}

    elif "undo upgrade" in tl:
        target_file = pathlib.Path(__file__).resolve()
        backup_file = target_file.with_suffix(".py.bak")
        if not backup_file.exists():
            return {"reply": "No backup file found to restore."}
        backup_code = backup_file.read_text(encoding="utf-8")
        compile(backup_code, str(backup_file), "exec")
        target_file.write_text(backup_code, encoding="utf-8")
        def _restart():
            if "_lock" in globals():
                try:
                    _lock.close()
                except Exception:
                    pass
            os.execv(sys.executable, [sys.executable] + sys.argv)
        threading.Timer(2.5, _restart).start()
        return {"reply": "Backup restored. Restarting jarvis core now."}

    return None


JARVIS_LAST_PLAYING = {"title": "", "artist": "", "status": "stopped"}

async def Jarvis_get_windows_media():
    try:
        from winsdk.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as MediaManager
        sessions = await MediaManager.request_async()
        current = sessions.get_current_session()
        if current:
            info = await current.try_get_media_properties_async()
            playback = current.get_playback_info()
            is_playing = (playback.playback_status == 4) if playback else False
            title = (info.title or "").strip()
            artist = (info.artist or "").strip()
            if title:
                return {
                    "playing": is_playing,
                    "title": title,
                    "artist": artist,
                    "display": f"{title} ? {artist}" if artist else title
                }
    except Exception:
        pass
    if JARVIS_LAST_PLAYING["status"] == "playing" and JARVIS_LAST_PLAYING["title"]:
        return {
            "playing": True,
            "title": JARVIS_LAST_PLAYING["title"],
            "artist": "",
            "display": JARVIS_LAST_PLAYING["title"]
        }
    return {"playing": False, "title": "", "artist": "", "display": "Nothing playing"}



JARVIS_PLAYLISTS_FILE = pathlib.Path(__file__).resolve().parent / "playlists.json"

DEFAULT_JARVIS_PLAYLISTS = {
    "worship": [
        "Forrest Frank - OKAY! (Lyrics)",
        "Josiah Queen - Yesterday Is Dead",
        "Josiah Queen - a life worth dying",
        "Josiah Queen - Watch Your Mouth",
        "Forrest Frank - AMEN (Lyrics)",
        "Forrest Frank & Connor Price - UP!",
        "Seph Schlueter - Counting My Blessings",
        "Josiah Queen - The Prodigal",
        "Forrest Frank - Good Day",
        "Brandon Lake - Praise You Anywhere",
        "Anne Wilson - Sunday Sermons",
        "Josiah Queen & Brandon Lake - Can't Steal My Joy",
    ],
    "forrest frank": [
        "Forrest Frank - OKAY! (Lyrics)",
        "Forrest Frank - AMEN (Lyrics)",
        "Forrest Frank & Connor Price - UP!",
        "Forrest Frank - Good Day",
    ],
    "josiah queen": [
        "Josiah Queen - Yesterday Is Dead",
        "Josiah Queen - a life worth dying",
        "Josiah Queen - Watch Your Mouth",
        "Josiah Queen - The Prodigal",
        "Josiah Queen & Brandon Lake - Can't Steal My Joy",
    ],
    "dude perfect": [
        "The Cheese Weasels / Dude Perfect - Good News",
        "Pet Peeves - But Edited Dude Perfect Moments",
    ],
    "mix": [
        "Dropkick Murphys - I'm Shipping Up To Boston",
        "Dude Perfect - Pet Peeves",
        "Lewis Capaldi - Someone You Loved",
        "OneRepublic - Counting Stars",
        "Imagine Dragons - Believer",
        "The Score - Unstoppable",
    ],
    "all": [
        "Forrest Frank - OKAY! (Lyrics)",
        "Josiah Queen - Yesterday Is Dead",
        "Josiah Queen - a life worth dying",
        "Josiah Queen - Watch Your Mouth",
        "Forrest Frank - AMEN (Lyrics)",
        "Forrest Frank & Connor Price - UP!",
        "Seph Schlueter - Counting My Blessings",
        "Josiah Queen - The Prodigal",
        "Forrest Frank - Good Day",
        "Brandon Lake - Praise You Anywhere",
        "Anne Wilson - Sunday Sermons",
        "Josiah Queen & Brandon Lake - Can't Steal My Joy",
        "The Cheese Weasels / Dude Perfect - Good News",
        "Pet Peeves - But Edited Dude Perfect Moments",
        "Dropkick Murphys - I'm Shipping Up To Boston",
        "Dude Perfect - Pet Peeves",
        "Lewis Capaldi - Someone You Loved",
        "OneRepublic - Counting Stars",
        "Imagine Dragons - Believer",
        "The Score - Unstoppable",
    ],
}

def Jarvis_load_playlists() -> dict:
    if JARVIS_PLAYLISTS_FILE.exists():
        try:
            data = json.loads(JARVIS_PLAYLISTS_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and data:
                return {str(k).lower(): list(v) for k, v in data.items()}
        except Exception:
            pass
    Jarvis_save_playlists(DEFAULT_JARVIS_PLAYLISTS)
    return {k: list(v) for k, v in DEFAULT_JARVIS_PLAYLISTS.items()}

def Jarvis_save_playlists(playlists: dict):
    try:
        JARVIS_PLAYLISTS_FILE.write_text(json.dumps(playlists, indent=2), encoding="utf-8")
    except Exception:
        pass

JARVIS_USER_PLAYLISTS_FILE = pathlib.Path(__file__).resolve().parent / "user_playlists.json"

def Jarvis_load_user_playlists() -> dict:
    if JARVIS_USER_PLAYLISTS_FILE.exists():
        try:
            data = json.loads(JARVIS_USER_PLAYLISTS_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return {
                    str(u).strip().lower(): {str(k).lower(): list(v) for k, v in pls.items()}
                    for u, pls in data.items() if isinstance(pls, dict)
                }
        except Exception:
            pass
    return {}

def Jarvis_save_user_playlists(all_user_pls: dict):
    try:
        JARVIS_USER_PLAYLISTS_FILE.write_text(json.dumps(all_user_pls, indent=2), encoding="utf-8")
    except Exception:
        pass

def Jarvis_get_effective_playlists(user: str = "") -> tuple[dict, set]:
    base = Jarvis_load_playlists()
    merged = {k: list(v) for k, v in base.items()}
    owned_keys = set()
    clean_u = (user or "").strip().lower()
    if clean_u:
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        for k, tracks in u_pls.items():
            merged[k] = list(tracks)
            owned_keys.add(k)
    return merged, owned_keys

    # A) Create playlist
    m_create = re.match(
        r"^(?:create|make|new)\s+(?:a\s+)?(?:new\s+)?playlist\s+(?:called\s+|named\s+)?(.+)$",
        text,
        re.IGNORECASE,
    )
    if m_create:
        pl_name = m_create.group(1).strip(" \"'").lower()
        if not clean_u:
            return "Please set your callsign in Comms or the Playlists drawer first so your personal playlist stays separate from the master lists."
        if not pl_name:
            return "Specify a name for your new personal playlist."
        base = Jarvis_load_playlists()
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.setdefault(clean_u, {})
        if pl_name in base or pl_name in u_pls:
            return f"A playlist named '{pl_name}' already exists."
        u_pls[pl_name] = []
        Jarvis_save_user_playlists(all_u)
        return f"Created your personal playlist '{pl_name}', {user}."

    # B) Delete playlist
    m_del = re.match(
        r"^(?:delete|remove)\s+(?:my\s+)?playlist\s+(?:called\s+|named\s+)?(.+)$",
        text,
        re.IGNORECASE,
    )
    if m_del:
        pl_name = m_del.group(1).strip(" \"'").lower()
        if not clean_u:
            return "Set your callsign first to manage your personal playlists."
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        if pl_name in u_pls:
            del u_pls[pl_name]
            Jarvis_save_user_playlists(all_u)
            return f"Deleted your personal playlist '{pl_name}'."
        base = Jarvis_load_playlists()
        if pl_name in base:
            return f"'{pl_name}' is a protected master playlist and cannot be deleted."
        return f"I couldn't find a personal playlist named '{pl_name}' under your callsign."

    # C) Add song to playlist
    m_add = re.match(
        r"^add\s+(.+?)\s+to\s+(?:my\s+|the\s+)?(.+?)(?:\s+playlist)?$",
        text,
        re.IGNORECASE,
    )
    if m_add:
        song = m_add.group(1).strip(" \"'")
        pl_name = m_add.group(2).strip(" \"'").lower()
        if not clean_u:
            return "Please set your callsign first so you can add songs to your own personal playlist without altering the master playlists."
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        if pl_name not in u_pls:
            base = Jarvis_load_playlists()
            if pl_name in base:
                return f"'{pl_name}' is a protected master playlist. Create your own personal playlist first (e.g., 'create playlist {pl_name} mix') to add songs."
            return f"You don't have a personal playlist named '{pl_name}'. Say 'create playlist {pl_name}' first."
        u_pls[pl_name].append(song)
        Jarvis_save_user_playlists(all_u)
        if JARVIS_QUEUE_STATE.get("playlist_name") == pl_name and JARVIS_QUEUE_STATE.get("playlist_owner") == clean_u:
            JARVIS_QUEUE_STATE["tracks"].append(song)
        return f"Added '{song}' to your personal '{pl_name}' playlist."

    # D) Remove song from playlist
    m_rm = re.match(
        r"^(?:remove|delete)\s+(.+?)\s+from\s+(?:my\s+|the\s+)?(.+?)(?:\s+playlist)?$",
        text,
        re.IGNORECASE,
    )
    if m_rm:
        song_q = m_rm.group(1).strip(" \"'").lower()
        pl_name = m_rm.group(2).strip(" \"'").lower()
        if not clean_u:
            return "Set your callsign first to edit your personal playlists."
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        if pl_name not in u_pls:
            return "You can only remove songs from your own personal playlists."
        tracks = u_pls[pl_name]
        for idx, t in enumerate(tracks):
            if song_q in t.lower():
                removed = tracks.pop(idx)
                Jarvis_save_user_playlists(all_u)
                return f"Removed '{removed}' from your personal '{pl_name}' playlist."
        return f"Couldn't find '{song_q}' in your '{pl_name}' playlist."

    # E) Play or Shuffle playlist
    m_play = re.match(
        r"^(?:(shuffle|play)\s+)(?:my\s+|the\s+)?(.+?)\s+playlist$",
        text,
        re.IGNORECASE,
    )
    if not m_play:
        m_play = re.match(
            r"^(shuffle)\s+(?:my\s+|the\s+)?(.+)$",
            text,
            re.IGNORECASE,
        )
    if m_play:
        mode = m_play.group(1).lower()
        pl_name = m_play.group(2).strip(" \"'").lower()
        res = Jarvis_play_playlist(pl_name, 0, shuffle=(mode == "shuffle"), user=user)
        if res:
            matched_k, title, pos, total = res
            verb = "Shuffling" if mode == "shuffle" else "Playing"
            return f"{verb} '{matched_k}' ({pos}/{total}): {title}"
        return f"I couldn't find a playlist matching '{pl_name}'."

    return None
def jarvis_handle_user_playlist_command(raw_text: str, user: str = ""):
    text = (raw_text or "").strip()
    low = text.lower()
    clean_u = (user or "").strip().lower()

    is_pl_cmd = any(kw in low for kw in [
        "playlist", "shuffle ", "play ", "add ", "remove ", "delete "
    ])
    if not is_pl_cmd:
        return None

    # A) Create playlist
    m_create = re.match(
        r"^(?:create|make|new)\s+(?:a\s+)?(?:new\s+)?playlist\s+(?:called\s+|named\s+)?(.+)$",
        text,
        re.IGNORECASE,
    )
    if m_create:
        pl_name = m_create.group(1).strip(" \"'").lower()
        if not clean_u:
            return "Please set your callsign in Comms or the Playlists drawer first so your personal playlist stays separate from the master lists."
        if not pl_name:
            return "Specify a name for your new personal playlist."
        base = Jarvis_load_playlists()
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.setdefault(clean_u, {})
        if pl_name in base or pl_name in u_pls:
            return f"A playlist named '{pl_name}' already exists."
        u_pls[pl_name] = []
        Jarvis_save_user_playlists(all_u)
        return f"Created your personal playlist '{pl_name}', {user}."

    # B) Delete playlist
    m_del = re.match(
        r"^(?:delete|remove)\s+(?:my\s+)?playlist\s+(?:called\s+|named\s+)?(.+)$",
        text,
        re.IGNORECASE,
    )
    if m_del:
        pl_name = m_del.group(1).strip(" \"'").lower()
        if not clean_u:
            return "Set your callsign first to manage your personal playlists."
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        if pl_name in u_pls:
            del u_pls[pl_name]
            Jarvis_save_user_playlists(all_u)
            return f"Deleted your personal playlist '{pl_name}'."
        base = Jarvis_load_playlists()
        if pl_name in base:
            return f"'{pl_name}' is a protected master playlist and cannot be deleted."
        return f"I couldn't find a personal playlist named '{pl_name}' under your callsign."

    # C) Add song to playlist
    m_add = re.match(
        r"^add\s+(.+?)\s+to\s+(?:my\s+|the\s+)?(.+?)(?:\s+playlist)?$",
        text,
        re.IGNORECASE,
    )
    if m_add:
        song = m_add.group(1).strip(" \"'")
        pl_name = m_add.group(2).strip(" \"'").lower()
        if not clean_u:
            return "Please set your callsign first so you can add songs to your own personal playlist without altering the master playlists."
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        if pl_name not in u_pls:
            base = Jarvis_load_playlists()
            if pl_name in base:
                return f"'{pl_name}' is a protected master playlist. Create your own personal playlist first (e.g., 'create playlist {pl_name} mix') to add songs."
            return f"You don't have a personal playlist named '{pl_name}'. Say 'create playlist {pl_name}' first."
        u_pls[pl_name].append(song)
        Jarvis_save_user_playlists(all_u)
        if JARVIS_QUEUE_STATE.get("playlist_name") == pl_name and JARVIS_QUEUE_STATE.get("playlist_owner") == clean_u:
            JARVIS_QUEUE_STATE["tracks"].append(song)
        return f"Added '{song}' to your personal '{pl_name}' playlist."

    # D) Remove song from playlist
    m_rm = re.match(
        r"^(?:remove|delete)\s+(.+?)\s+from\s+(?:my\s+|the\s+)?(.+?)(?:\s+playlist)?$",
        text,
        re.IGNORECASE,
    )
    if m_rm:
        song_q = m_rm.group(1).strip(" \"'").lower()
        pl_name = m_rm.group(2).strip(" \"'").lower()
        if not clean_u:
            return "Set your callsign first to edit your personal playlists."
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        if pl_name not in u_pls:
            return "You can only remove songs from your own personal playlists."
        tracks = u_pls[pl_name]
        for idx, t in enumerate(tracks):
            if song_q in t.lower():
                removed = tracks.pop(idx)
                Jarvis_save_user_playlists(all_u)
                return f"Removed '{removed}' from your personal '{pl_name}' playlist."
        return f"Couldn't find '{song_q}' in your '{pl_name}' playlist."

    # E) Play or Shuffle playlist
    m_play = re.match(
        r"^(?:(shuffle|play)\s+)(?:my\s+|the\s+)?(.+?)\s+playlist$",
        text,
        re.IGNORECASE,
    )
    if not m_play:
        m_play = re.match(
            r"^(shuffle)\s+(?:my\s+|the\s+)?(.+)$",
            text,
            re.IGNORECASE,
        )
    if m_play:
        mode = m_play.group(1).lower()
        pl_name = m_play.group(2).strip(" \"'").lower()
        res = Jarvis_play_playlist(pl_name, 0, shuffle=(mode == "shuffle"), user=user)
        if res:
            matched_k, title, pos, total = res
            verb = "Shuffling" if mode == "shuffle" else "Playing"
            return f"{verb} '{matched_k}' ({pos}/{total}): {title}"
        return f"I couldn't find a playlist matching '{pl_name}'."

    return None

JARVIS_NOTES_FILE = pathlib.Path(__file__).resolve().parent / "notes.json"

def Jarvis_load_notes() -> dict:
    if JARVIS_NOTES_FILE.exists():
        try:
            data = json.loads(JARVIS_NOTES_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return {str(k).strip().lower(): list(v) for k, v in data.items() if isinstance(v, list)}
        except Exception:
            pass
    return {}

def Jarvis_save_notes(all_notes: dict):
    try:
        JARVIS_NOTES_FILE.write_text(json.dumps(all_notes, indent=2), encoding="utf-8")
    except Exception:
        pass

def jarvis_handle_notes_command(raw_text: str, user: str = ""):
    text = (raw_text or "").strip()
    low = text.lower()
    owner = (user or "master").strip().lower() or "master"

    # Match "note to self: ...", "add note ...", "jot down ...", "remember to ..."
    m_add = re.match(
        r"^(?:note\s+to\s+self|add\s+(?:a\s+)?note|jot\s+down|quick\s+note)\s*[:\-]?\s*(.+)$",
        text,
        re.IGNORECASE,
    )
    if m_add:
        body = m_add.group(1).strip()
        if not body:
            return "What would you like me to write down?"
        all_n = Jarvis_load_notes()
        user_list = all_n.setdefault(owner, [])
        import time as _t
        user_list.insert(0, {"id": int(_t.time() * 1000), "text": body, "done": False})
        Jarvis_save_notes(all_n)
        return f"Saved to your scratchpad: '{body}'."

    if low in ("clear notes", "clear my notes", "delete all notes", "wipe notes"):
        all_n = Jarvis_load_notes()
        all_n[owner] = []
        Jarvis_save_notes(all_n)
        return "Cleared all notes from your scratchpad."

    if low in ("show notes", "read notes", "my notes", "list notes"):
        all_n = Jarvis_load_notes()
        items = all_n.get(owner, [])
        if not items:
            return "Your scratchpad is currently empty."
        lines = [f"{i+1}. {'[x] ' if it.get('done') else ''}{it.get('text','')}" for i, it in enumerate(items[:10])]
        return "Your Quick-Notes:\n" + "\n".join(lines)

    return None

@app.get("/notes")
async def get_Jarvis_notes(user: str = ""):
    owner = (user or "master").strip().lower() or "master"
    all_n = Jarvis_load_notes()
    return {"notes": all_n.get(owner, []), "owner": owner}

@app.post("/notes")
async def post_Jarvis_notes(payload: dict):
    action = str(payload.get("action", "add")).lower()
    owner = str(payload.get("user", "") or "master").strip().lower() or "master"
    all_n = Jarvis_load_notes()
    items = all_n.setdefault(owner, [])

    if action == "add":
        txt = str(payload.get("text", "")).strip()
        if not txt:
            return {"ok": False}
        import time as _t
        items.insert(0, {"id": int(_t.time() * 1000), "text": txt, "done": False})
        Jarvis_save_notes(all_n)
        return {"ok": True}

    if action == "toggle":
        nid = payload.get("id")
        for it in items:
            if it.get("id") == nid:
                it["done"] = not bool(it.get("done"))
                Jarvis_save_notes(all_n)
                return {"ok": True}
        return {"ok": False}

    if action == "delete":
        nid = payload.get("id")
        all_n[owner] = [it for it in items if it.get("id") != nid]
        Jarvis_save_notes(all_n)
        return {"ok": True}

    if action == "clear":
        all_n[owner] = []
        Jarvis_save_notes(all_n)
        return {"ok": True}

    return {"ok": False}

jarvis_MISSION_CLOCKS_FILE = pathlib.Path(__file__).resolve().parent / "mission_clocks.json"

def Jarvis_load_mission_clocks() -> list:
    if jarvis_MISSION_CLOCKS_FILE.exists():
        try:
            data = json.loads(jarvis_MISSION_CLOCKS_FILE.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return data
        except Exception:
            pass
    return []

def Jarvis_save_mission_clocks(clocks: list):
    try:
        jarvis_MISSION_CLOCKS_FILE.write_text(json.dumps(clocks, indent=2), encoding="utf-8")
    except Exception:
        pass

def jarvis_handle_mission_clock_command(raw_text: str):
    text = (raw_text or "").strip()
    low = text.lower()

    # Match "add countdown <Title> on YYYY-MM-DD[ HH:MM]" or "countdown to <Title> on YYYY-MM-DD"
    m_add = re.match(
        r"^(?:add\s+countdown|countdown\s+to|new\s+countdown|set\s+countdown)\s+(.+?)\s+(?:on|for|at)\s+(\d{4}-\d{2}-\d{2}(?:[T\s]\d{2}:\d{2})?)$",
        text,
        re.IGNORECASE,
    )
    if m_add:
        title = m_add.group(1).strip(" \"'")
        dt_str = m_add.group(2).strip().replace(" ", "T")
        if len(dt_str) == 10:
            dt_str += "T00:00:00"
        elif len(dt_str) == 16:
            dt_str += ":00"
        clocks = Jarvis_load_mission_clocks()
        import time as _t
        clocks.append({"id": int(_t.time() * 1000), "title": title, "target": dt_str})
        Jarvis_save_mission_clocks(clocks)
        return f"Added Mission Clock '{title}' targeting {dt_str.replace('T', ' ')}."

    # Match "remove countdown <Title>" or "delete countdown <Title>"
    m_del = re.match(
        r"^(?:remove|delete)\s+countdown\s+(.+)$",
        text,
        re.IGNORECASE,
    )
    if m_del:
        q = m_del.group(1).strip(" \"'").lower()
        clocks = Jarvis_load_mission_clocks()
        kept = [c for c in clocks if q not in str(c.get("title", "")).lower()]
        if len(kept) < len(clocks):
            Jarvis_save_mission_clocks(kept)
            return f"Removed Mission Clock matching '{q}'."
        return f"No Mission Clock found matching '{q}'."

    if low in ("list countdowns", "show countdowns", "mission clocks"):
        clocks = Jarvis_load_mission_clocks()
        if not clocks:
            return "No active Mission Clocks set."
        lines = [f"- {c.get('title')}: {str(c.get('target','')).replace('T', ' ')}" for c in clocks]
        return "Active Mission Clocks:\n" + "\n".join(lines)

    return None

@app.get("/mission-clocks")
async def get_mission_clocks():
    return {"clocks": Jarvis_load_mission_clocks()}

@app.post("/mission-clocks")
async def post_mission_clocks(payload: dict):
    action = str(payload.get("action", "add")).lower()
    clocks = Jarvis_load_mission_clocks()
    if action == "add":
        title = str(payload.get("title", "")).strip()
        target = str(payload.get("target", "")).strip()
        if not title or not target:
            return {"ok": False}
        if len(target) == 16:
            target += ":00"
        elif len(target) == 10:
            target += "T00:00:00"
        import time as _t
        clocks.append({"id": int(_t.time() * 1000), "title": title, "target": target})
        Jarvis_save_mission_clocks(clocks)
        return {"ok": True}
    if action == "delete":
        cid = payload.get("id")
        clocks = [c for c in clocks if c.get("id") != cid]
        Jarvis_save_mission_clocks(clocks)
        return {"ok": True}
    return {"ok": False}

import threading as _j_threading

JARVIS_SLEEP_TIMER_STATE = {
    "active": False,
    "end_ts": 0.0,
    "initial_vol": 80,
}

def _Jarvis_set_vlc_volume_safe(vol: int):
    v = max(0, min(100, int(vol)))
    JARVIS_MUSIC_STATE["volume"] = v
    try:
        if "Jarvis_vlc_set_volume" in globals():
            Jarvis_vlc_set_volume(v)
        elif "Jarvis_vlc_volume" in globals():
            jarvis_vlc_volume(v)
        else:
            # Direct VLC HTTP RC volume command fallback (0-256 scale)
            import urllib.request as _ur, base64 as _b64
            vlc_val = int(round((v / 100.0) * 256))
            req = _ur.Request(f"http://127.0.0.1:8080/requests/status.json?command=volume&val={vlc_val}")
            token = _b64.b64encode(b":jarvis").decode("ascii")
            req.add_header("Authorization", f"Basic {token}")
            _ur.urlopen(req, timeout=1.0).read()
    except Exception:
        pass

def _Jarvis_sleep_timer_loop():
    import time as _t
    while True:
        _t.sleep(1.0)
        if not JARVIS_SLEEP_TIMER_STATE.get("active"):
            continue
        rem = JARVIS_SLEEP_TIMER_STATE["end_ts"] - _t.time()
        if rem <= 0:
            JARVIS_SLEEP_TIMER_STATE["active"] = False
            JARVIS_SLEEP_TIMER_STATE["end_ts"] = 0.0
            try:
                Jarvis_vlc_stop()
            except Exception:
                pass
            # Restore original volume so next playback starts cleanly
            orig = JARVIS_SLEEP_TIMER_STATE.get("initial_vol", 80)
            _Jarvis_set_vlc_volume_safe(orig)
        elif rem <= 60.0:
            # Smoothly fade volume from initial_vol down to 5% over the last 60 seconds
            orig = max(10, int(JARVIS_SLEEP_TIMER_STATE.get("initial_vol", 80)))
            ratio = max(0.0, rem / 60.0)
            target_vol = max(5, int(round(orig * ratio)))
            _Jarvis_set_vlc_volume_safe(target_vol)

_j_threading.Thread(target=_Jarvis_sleep_timer_loop, daemon=True).start()

def Jarvis_start_sleep_timer(minutes: float):
    import time as _t
    mins = max(0.5, min(480.0, float(minutes)))
    if not JARVIS_SLEEP_TIMER_STATE.get("active"):
        JARVIS_SLEEP_TIMER_STATE["initial_vol"] = int(JARVIS_MUSIC_STATE.get("volume", 80) or 80)
    JARVIS_SLEEP_TIMER_STATE["end_ts"] = _t.time() + (mins * 60.0)
    JARVIS_SLEEP_TIMER_STATE["active"] = True
    return int(round(mins))

def Jarvis_cancel_sleep_timer():
    was_active = JARVIS_SLEEP_TIMER_STATE.get("active", False)
    JARVIS_SLEEP_TIMER_STATE["active"] = False
    JARVIS_SLEEP_TIMER_STATE["end_ts"] = 0.0
    if was_active:
        _Jarvis_set_vlc_volume_safe(JARVIS_SLEEP_TIMER_STATE.get("initial_vol", 80))
    return was_active

def jarvis_handle_sleep_timer_command(raw_text: str):
    text = (raw_text or "").strip()
    low = text.lower()

    if any(p in low for p in ["cancel sleep timer", "stop sleep timer", "turn off sleep timer", "sleep timer off"]):
        if Jarvis_cancel_sleep_timer():
            return "Sleep timer cancelled and playback volume restored."
        return "No sleep timer is currently active."

    m_sleep = re.search(
        r"(?:set\s+)?sleep\s+timer\s+(?:for\s+)?(\d+(?:\.\d+)?)\s*(?:min|mins|minute|minutes|hr|hrs|hour|hours)?",
        text,
        re.IGNORECASE,
    )
    if m_sleep:
        val = float(m_sleep.group(1))
        if any(u in low for u in ["hr", "hour"]):
            val *= 60.0
        mins = Jarvis_start_sleep_timer(val)
        return f"Sleep timer set for {mins} minute{'s' if mins != 1 else ''}. Volume will gently fade out during the final 60 seconds."

    if "sleep timer" in low and ("status" in low or "how long" in low or "remaining" in low):
        if JARVIS_SLEEP_TIMER_STATE.get("active"):
            import time as _t
            rem_s = max(0, int(JARVIS_SLEEP_TIMER_STATE["end_ts"] - _t.time()))
            return f"Sleep timer active: {rem_s // 60}m {rem_s % 60:02d}s remaining."
        return "No sleep timer is currently active."

    return None


JARVIS_PLAYLISTS = Jarvis_load_playlists()

JARVIS_QUEUE_STATE = {
    "playlist_name": "",
    "tracks": [],
    "index": -1,
    "repeat": True,
}

def Jarvis_match_playlist_key(name: str, user: str = ""):
    merged, _ = Jarvis_get_effective_playlists(user)
    key = name.strip().lower()
    for k in merged:
        if k == key:
            return k
    for k in merged:
        if key in k or k in key:
            return k
    return None

def Jarvis_play_playlist(name: str, start_index: int = 0, shuffle: bool = False, user: str = ""):
    merged, _ = Jarvis_get_effective_playlists(user)
    matched_key = Jarvis_match_playlist_key(name, user=user)
    if not matched_key:
        return None
    tracks = list(merged[matched_key])
    if not tracks:
        return None
    if shuffle:
        random.shuffle(tracks)
    idx = start_index % len(tracks)
    JARVIS_QUEUE_STATE["playlist_name"] = matched_key
    JARVIS_QUEUE_STATE["playlist_owner"] = (user or "").strip().lower()
    JARVIS_QUEUE_STATE["tracks"] = tracks
    JARVIS_QUEUE_STATE["index"] = idx
    title = Jarvis_vlc_play(tracks[idx])
    return matched_key, title, idx + 1, len(tracks)

def Jarvis_queue_step(delta: int):
    tracks = JARVIS_QUEUE_STATE.get("tracks") or []
    if not tracks:
        return None
    idx = (JARVIS_QUEUE_STATE["index"] + delta) % len(tracks)
    JARVIS_QUEUE_STATE["index"] = idx
    title = Jarvis_vlc_play(tracks[idx])
    return JARVIS_QUEUE_STATE["playlist_name"], title, idx + 1, len(tracks)


JARVIS_TIMERS_ALARMS = {
    "timer_end": None,       # float epoch timestamp or None
    "timer_label": "",
    "alarms": [],            # list of {"time_str": "06:30 AM", "hour": 6, "minute": 30, "label": ""}
}

def _Jarvis_play_alert_chime(repeats: int = 3):
    def _beep():
        try:
            # Temporarily lower music volume during alert if playing
            prev_vol = JARVIS_MUSIC_STATE.get("volume", 80)
            player = JARVIS_MUSIC_STATE.get("player")
            if player and JARVIS_MUSIC_STATE.get("status") == "playing":
                player.audio_set_volume(min(25, prev_vol))
            for _ in range(repeats):
                winsound.Beep(880, 220)
                time.sleep(0.08)
                winsound.Beep(1175, 320)
                time.sleep(0.35)
            if player and JARVIS_MUSIC_STATE.get("status") == "playing":
                player.audio_set_volume(prev_vol)
        except Exception:
            pass
    threading.Thread(target=_beep, daemon=True).start()

def _Jarvis_timer_alarm_loop():
    last_triggered_minute = ""
    while True:
        time.sleep(1.0)
        try:
            now_ts = time.time()
            t_end = JARVIS_TIMERS_ALARMS.get("timer_end")
            if t_end and now_ts >= t_end:
                JARVIS_TIMERS_ALARMS["timer_end"] = None
                JARVIS_TIMERS_ALARMS["timer_label"] = ""
                _Jarvis_play_alert_chime(repeats=4)

            now_dt = datetime.now()
            minute_key = now_dt.strftime("%Y-%m-%d %H:%M")
            if minute_key != last_triggered_minute and JARVIS_TIMERS_ALARMS["alarms"]:
                remaining = []
                fired = False
                for al in JARVIS_TIMERS_ALARMS["alarms"]:
                    if al["hour"] == now_dt.hour and al["minute"] == now_dt.minute:
                        fired = True
                    else:
                        remaining.append(al)
                if fired:
                    last_triggered_minute = minute_key
                    JARVIS_TIMERS_ALARMS["alarms"] = remaining
                    _Jarvis_play_alert_chime(repeats=5)
        except Exception:
            pass

threading.Thread(target=_Jarvis_timer_alarm_loop, daemon=True).start()

def Jarvis_format_timer_status() -> str:
    t_end = JARVIS_TIMERS_ALARMS.get("timer_end")
    if not t_end:
        return "None"
    rem = max(0, int(round(t_end - time.time())))
    hrs, rem_s = divmod(rem, 3600)
    mins, secs = divmod(rem_s, 60)
    clock = f"{hrs}:{mins:02d}:{secs:02d}" if hrs > 0 else f"{mins:02d}:{secs:02d}"
    lbl = JARVIS_TIMERS_ALARMS.get("timer_label")
    return f"{clock} ({lbl})" if lbl else clock

def Jarvis_format_alarms_status() -> str:
    alarms = JARVIS_TIMERS_ALARMS.get("alarms") or []
    if not alarms:
        return "None"
    return ", ".join(a["time_str"] for a in alarms)

def jarvis_handle_timer_alarm(raw_text: str):
    t = (raw_text or "").strip()
    t = re.sub(r"^(?:hey|ok|okay)?\s*vision(?:\s*core)?[\s,.:;?!-]+", "", t, flags=re.I).strip()
    cmd = t.lower()

    # Cancel timer
    if any(k in cmd for k in ("cancel timer", "stop timer", "clear timer", "delete timer")):
        JARVIS_TIMERS_ALARMS["timer_end"] = None
        JARVIS_TIMERS_ALARMS["timer_label"] = ""
        return {"reply": "Timer cancelled."}

    # Set timer (e.g., "set a timer for 10 minutes", "timer 45 seconds", "set a 1 hour 30 minute timer")
    if "timer" in cmd and any(w in cmd for w in ("set", "start", "for", "minute", "second", "hour")):
        hrs = sum(int(x) for x in re.findall(r"(\d+)\s*(?:hour|hours|hr|hrs)\b", cmd))
        mins = sum(int(x) for x in re.findall(r"(\d+)\s*(?:minute|minutes|min|mins)\b", cmd))
        secs = sum(int(x) for x in re.findall(r"(\d+)\s*(?:second|seconds|sec|secs)\b", cmd))
        total_seconds = hrs * 3600 + mins * 60 + secs
        if total_seconds > 0:
            JARVIS_TIMERS_ALARMS["timer_end"] = time.time() + total_seconds
            parts = []
            if hrs: parts.append(f"{hrs} hour{'s' if hrs != 1 else ''}")
            if mins: parts.append(f"{mins} minute{'s' if mins != 1 else ''}")
            if secs: parts.append(f"{secs} second{'s' if secs != 1 else ''}")
            desc = ", ".join(parts)
            JARVIS_TIMERS_ALARMS["timer_label"] = desc
            return {"reply": f"Timer set for {desc}."}

    # Clear alarms
    if any(k in cmd for k in ("clear alarms", "cancel alarms", "delete all alarms", "remove alarms")):
        JARVIS_TIMERS_ALARMS["alarms"] = []
        return {"reply": "All alarms cleared."}

    # Set alarm (e.g., "set an alarm for 6:30 AM", "set alarm for 7 pm", "wake me up at 6:45 am")
    if ("alarm" in cmd or "wake me" in cmd) and re.search(r"\b\d{1,2}(?::\d{2})?\s*(?:a\.?m\.?|p\.?m\.?)?\b", cmd):
        m = re.search(r"\b(\d{1,2})(?::(\d{2}))?\s*(a\.?m\.?|p\.?m\.?)?\b", cmd)
        if m:
            hr = int(m.group(1))
            mn = int(m.group(2) or 0)
            mer = (m.group(3) or "").replace(".", "").lower()
            if 1 <= hr <= 12 and 0 <= mn <= 59:
                if mer == "pm" and hr != 12:
                    hr += 12
                elif mer == "am" and hr == 12:
                    hr = 0
                elif not mer:
                    # Default to next upcoming occurrence if AM/PM omitted
                    now_dt = datetime.now()
                    if hr < now_dt.hour or (hr == now_dt.hour and mn <= now_dt.minute):
                        if hr + 12 < 24:
                            hr += 12
                disp = datetime(2000, 1, 1, hr, mn).strftime("%I:%M %p").lstrip("0")
                if not any(a["hour"] == hr and a["minute"] == mn for a in JARVIS_TIMERS_ALARMS["alarms"]):
                    JARVIS_TIMERS_ALARMS["alarms"].append({"time_str": disp, "hour": hr, "minute": mn, "label": ""})
                return {"reply": f"Alarm set for {disp}."}

    return None

JARVIS_MUSIC_STATE = {
    "player": None,
    "volume": 80,
    "title": "",
    "status": "stopped",  # "playing" | "paused" | "stopped"
}

def Jarvis_vlc_stop():
    player = JARVIS_MUSIC_STATE.get("player")
    if player:
        try:
            player.stop()
        except Exception:
            pass
        JARVIS_MUSIC_STATE["player"] = None
    JARVIS_MUSIC_STATE["title"] = ""
    JARVIS_MUSIC_STATE["status"] = "stopped"
    JARVIS_QUEUE_STATE["tracks"] = []
    JARVIS_QUEUE_STATE["index"] = -1

def Jarvis_vlc_play(query: str) -> str:
    Jarvis_vlc_stop()
    ydl_opts = {
        "format": "bestaudio/best",
        "quiet": True,
        "noplaylist": True,
        "default_search": "ytsearch1",
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(query, download=False)
        entry = info["entries"][0] if "entries" in info else info
        stream_url = entry["url"]
        title = entry.get("title", query)

    player = vlc.MediaPlayer(stream_url)
    player.play()
    player.audio_set_volume(JARVIS_MUSIC_STATE["volume"])
    JARVIS_MUSIC_STATE["player"] = player
    JARVIS_MUSIC_STATE["title"] = title
    JARVIS_MUSIC_STATE["status"] = "playing"
    return title

def Jarvis_vlc_set_volume(level: int) -> int:
    level = max(0, min(100, int(level)))
    JARVIS_MUSIC_STATE["volume"] = level
    player = JARVIS_MUSIC_STATE.get("player")
    if player:
        try:
            player.audio_set_volume(level)
        except Exception:
            pass
    return level

def Jarvis_vlc_pause() -> bool:
    player = JARVIS_MUSIC_STATE.get("player")
    if player and player.is_playing():
        try:
            JARVIS_MUSIC_STATE["paused_time_ms"] = max(0, int(player.get_time()))
        except Exception:
            JARVIS_MUSIC_STATE["paused_time_ms"] = 0
        player.pause()
        JARVIS_MUSIC_STATE["status"] = "paused"
        return True
    return False

def Jarvis_vlc_resume() -> bool:
    player = JARVIS_MUSIC_STATE.get("player")
    if player and not player.is_playing():
        player.play()
        saved_ms = JARVIS_MUSIC_STATE.get("paused_time_ms", 0)
        if saved_ms and saved_ms > 0:
            try:
                import time
                time.sleep(0.15)
                if player.get_time() < 500 and saved_ms > 1000:
                    player.set_time(int(saved_ms))
            except Exception:
                pass
        JARVIS_MUSIC_STATE["status"] = "playing"
        return True
    return False

def Jarvis_vlc_seek(delta_seconds: float):
    player = JARVIS_MUSIC_STATE.get("player")
    if not player:
        return None
    try:
        cur_ms = max(0, int(player.get_time()))
        length_ms = int(player.get_length())
        target_ms = max(0, cur_ms + int(delta_seconds * 1000))
        if length_ms > 0:
            target_ms = min(target_ms, max(0, length_ms - 500))
        player.set_time(target_ms)
        JARVIS_MUSIC_STATE["paused_time_ms"] = target_ms
        return round(target_ms / 1000.0, 1)
    except Exception:
        return None


def jarvis_handle_music_vlc(raw_text: str):
    t = (raw_text or "").strip()
    t = re.sub(r"^(?:hey|ok|okay)?\s*vision(?:\s*core)?[\s,.:;?!-]+", "", t, flags=re.I).strip()
    cmd = t.lower()

    if cmd.startswith("play ") and cmd not in ("play music", "play"):
        song = t[5:].strip(" .!?")
        if song:
            try:
                title = Jarvis_vlc_play(song)
                vol = JARVIS_MUSIC_STATE["volume"]
                return {"reply": f"Now playing {title} at {vol} percent."}
            except Exception as e:
                Jarvis_vlc_stop()
                return {"reply": f"I couldn't load that track, Sir ({e})."}

    if "music volume" in cmd or "song volume" in cmd:
        match = re.search(r"\b(\d{1,3})\b", cmd)
        if match:
            vol = Jarvis_vlc_set_volume(int(match.group(1)))
            return {"reply": f"Music volume set to {vol} percent."}

    if any(p in cmd for p in ["skip forward 15", "forward 15", "fast forward 15", "ahead 15"]):
        pos = Jarvis_vlc_seek(15)
        if pos is not None:
            return {"reply": f"Skipped forward 15s ({int(pos // 60)}:{int(pos % 60):02d})."}
        return {"reply": "No active track to skip."}
    if any(p in cmd for p in ["skip back 15", "skip backward 15", "backward 15", "rewind 15", "back 15"]):
        pos = Jarvis_vlc_seek(-15)
        if pos is not None:
            return {"reply": f"Skipped back 15s ({int(pos // 60)}:{int(pos % 60):02d})."}
        return {"reply": "No active track to rewind."}
    if "pause music" in cmd or cmd == "pause":
        if Jarvis_vlc_pause():
            return {"reply": "Music paused."}
        return {"reply": "No active track to pause."}

    if "resume music" in cmd or "unpause" in cmd or cmd == "resume":
        if Jarvis_vlc_resume():
            return {"reply": "Resuming music."}
        return {"reply": "Nothing is currently paused."}

    if "stop music" in cmd or "stop playing" in cmd:
        Jarvis_vlc_stop()
        return {"reply": "Music stopped."}

    return None


@app.get("/api/system_status")
async def jarvis_system_status():
    import urllib.request
    ngrok_ok = False
    ngrok_url = ""
    try:
        raw = urllib.request.urlopen("http://127.0.0.1:4040/api/tunnels", timeout=0.6).read().decode("utf-8", errors="replace")
        tdata = json.loads(raw)
        tunnels = tdata.get("tunnels", [])
        if tunnels:
            ngrok_ok = True
            ngrok_url = tunnels[0].get("public_url", "")
    except Exception:
        pass

    cpu_pct, ram_pct, bat_pct, bat_plugged = 0.0, 0.0, None, None
    try:
        import psutil
        cpu_pct = round(psutil.cpu_percent(interval=None), 1)
        ram_pct = round(psutil.virtual_memory().percent, 1)
        bat = psutil.sensors_battery()
        if bat is not None:
            bat_pct = round(bat.percent)
            bat_plugged = bool(bat.power_plugged)
    except Exception:
        pass

    return {
        "ok": True,
        "port": 8090,
        "ngrok_active": ngrok_ok,
        "ngrok_url": ngrok_url,
        "cpu_pct": cpu_pct,
        "ram_pct": ram_pct,
        "battery_pct": bat_pct,
        "battery_plugged": bat_plugged,
        "active_playlist": JARVIS_QUEUE_STATE.get("playlist_name", ""),
        "queue_index": JARVIS_QUEUE_STATE.get("index", -1),
        "queue_total": len(JARVIS_QUEUE_STATE.get("tracks", []))
    }

@app.post("/api/playlists/restore")
async def restore_all_playlists(payload: dict):
    shared = payload.get("shared_playlists")
    user_pls = payload.get("user_playlists")
    if not isinstance(shared, dict) and not isinstance(user_pls, dict):
        return {"ok": False, "error": "Invalid backup JSON format."}
    if isinstance(shared, dict):
        Jarvis_save_playlists(shared)
    if isinstance(user_pls, dict):
        Jarvis_save_user_playlists(user_pls)
    return {"ok": True}

@app.post("/api/playlists/import_yt")
async def import_yt_playlist(payload: dict):
    import subprocess, sys
    yt_url = str(payload.get("url", "")).strip()
    pl_name = str(payload.get("playlist", "")).strip().lower()
    user = str(payload.get("user", "")).strip().lower()
    if not yt_url or not pl_name:
        return {"ok": False, "error": "Provide both a YouTube playlist URL and a target playlist name."}
    try:
        cmd = [sys.executable, "-m", "yt_dlp", "--flat-playlist", "--dump-single-json", "--no-warnings", yt_url]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=35)
        if proc.returncode != 0 or not proc.stdout.strip():
            return {"ok": False, "error": "Could not extract tracks from that YouTube URL."}
        data = json.loads(proc.stdout)
        entries = data.get("entries") or []
        titles = []
        for e in entries[:100]:
            t = (e.get("title") or "").strip()
            if t and t.lower() not in ("[deleted video]", "[private video]"):
                titles.append(t)
        if not titles:
            return {"ok": False, "error": "No public video titles found in that playlist."}

        if user:
            all_u = Jarvis_load_user_playlists()
            u_pls = all_u.setdefault(user, {})
            existing = u_pls.setdefault(pl_name, [])
            added = [t for t in titles if t not in existing]
            existing.extend(added)
            Jarvis_save_user_playlists(all_u)
        else:
            base = Jarvis_load_playlists()
            existing = base.setdefault(pl_name, [])
            added = [t for t in titles if t not in existing]
            existing.extend(added)
            Jarvis_save_playlists(base)

        return {"ok": True, "added_count": len(added), "playlist": pl_name}
    except Exception as ex:
        return {"ok": False, "error": str(ex)}

MR_CONFIG_PATH = pathlib.Path(r"C:\Users\jimco\.vscode\AI\morning_routine_config.json")

def Jarvis_load_mr_config() -> dict:
    default_cfg = {
        "apps": [
            {"label": "VS Code", "path": os.path.expandvars(r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe")},
            {"label": "Chrome", "path": r"C:\Program Files\Google\Chrome\Application\chrome.exe"},
        ],
        "urls": [],
        "default_playlist": "worship"
    }
    try:
        if MR_CONFIG_PATH.exists():
            data = json.loads(MR_CONFIG_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                default_cfg.update(data)
    except Exception:
        pass
    return default_cfg

def Jarvis_save_mr_config(cfg: dict):
    MR_CONFIG_PATH.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

def Jarvis_run_morning_routine(playlist_name: str = "", user: str = "") -> dict:
    import subprocess, os, webbrowser
    cfg = Jarvis_load_mr_config()
    launched = []
    for item in cfg.get("apps", []):
        label = item.get("label", "App")
        exe = item.get("path", "")
        if exe and os.path.exists(exe):
            try:
                subprocess.Popen([exe], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                launched.append(label)
            except Exception:
                pass
    for u in cfg.get("urls", []):
        if u:
            try:
                webbrowser.open(u)
                launched.append(u)
            except Exception:
                pass

    chosen_pl = (playlist_name or cfg.get("default_playlist") or "worship").strip().lower()
    res = Jarvis_play_playlist(chosen_pl, start_index=0, shuffle=False, user=user)
    if not res and chosen_pl != "mix":
        chosen_pl = "mix"
        res = Jarvis_play_playlist(chosen_pl, start_index=0, shuffle=False, user=user)

    song = (res or {}).get("song", "")
    apps_str = ", ".join(launched) if launched else "your workspace"
    msg = f"Good morning. Launched {apps_str} and queued '{chosen_pl}'" + (f" starting with {song}." if song else ".")
    return {
        "ok": True,
        "reply": msg,
        "response": msg,
        "launched": launched,
        "playlist": chosen_pl,
        "song": song,
        "video_id": (res or {}).get("video_id", ""),
        "url": (res or {}).get("url", ""),
    }

@app.get("/api/morning_routine/config")
async def get_mr_config():
    return {"ok": True, "config": Jarvis_load_mr_config()}

@app.post("/api/morning_routine/config")
async def update_mr_config(payload: dict):
    cfg = Jarvis_load_mr_config()
    action = str(payload.get("action", "")).lower()
    val = str(payload.get("value", "")).strip()
    label = str(payload.get("label", "")).strip()
    if action == "add_url" and val:
        if not val.startswith(("http://", "https://")):
            val = "https://" + val
        if val not in cfg["urls"]:
            cfg["urls"].append(val)
    elif action == "add_app" and val:
        cfg["apps"].append({"label": label or pathlib.Path(val).stem, "path": val})
    elif action == "remove" and val:
        cfg["urls"] = [u for u in cfg["urls"] if val.lower() not in u.lower()]
        cfg["apps"] = [a for a in cfg["apps"] if val.lower() not in a.get("label", "").lower() and val.lower() not in a.get("path", "").lower()]
    elif action == "set_playlist" and val:
        cfg["default_playlist"] = val.lower()
    Jarvis_save_mr_config(cfg)
    return {"ok": True, "config": cfg}

@app.post("/api/morning_routine")
async def api_morning_routine(payload: dict = None):
    payload = payload or {}
    pl = str(payload.get("playlist", "")).strip().lower()
    user = str(payload.get("user", "")).strip()
    return Jarvis_run_morning_routine(playlist_name=pl, user=user)

@app.get("/api/playlists/backup")
async def backup_all_playlists():
    from fastapi.responses import JSONResponse
    import datetime
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    bundle = {
        "exported_at": stamp,
        "shared_playlists": Jarvis_load_playlists(),
        "user_playlists": Jarvis_load_user_playlists(),
    }
    return JSONResponse(
        content=bundle,
        headers={"Content-Disposition": f'attachment; filename="jarvis_playlists_backup_{stamp}.json"'}
    )

NOTES_PATH = pathlib.Path(r"C:\Users\jimco\.vscode\AI\jarvis_notes.json")
_WX_CACHE = {"ts": 0.0, "data": None}

def Jarvis_load_notes() -> list:
    try:
        if NOTES_PATH.exists():
            data = json.loads(NOTES_PATH.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return data
    except Exception:
        pass
    return []

def Jarvis_save_notes(notes: list):
    NOTES_PATH.write_text(json.dumps(notes, indent=2), encoding="utf-8")

def Jarvis_add_note(text: str) -> dict:
    import datetime
    clean = (text or "").strip()
    if not clean:
        return {}
    entry = {
        "id": datetime.datetime.now().strftime("%Y%m%d%H%M%S%f")[:18],
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p"),
        "text": clean
    }
    notes = Jarvis_load_notes()
    notes.insert(0, entry)
    Jarvis_save_notes(notes[:200])
    return entry

def Jarvis_fetch_ramona_weather() -> dict:
    import time, urllib.request
    now = time.time()
    if _WX_CACHE["data"] and (now - _WX_CACHE["ts"]) < 600:
        return _WX_CACHE["data"]
    wmo_map = {
        0: "Clear Sky", 1: "Mainly Clear", 2: "Partly Cloudy", 3: "Overcast",
        45: "Fog", 48: "Rime Fog", 51: "Light Drizzle", 53: "Drizzle",
        61: "Light Rain", 63: "Rain", 65: "Heavy Rain", 71: "Light Snow",
        80: "Rain Showers", 95: "Thunderstorm"
    }
    url = (
        "https://api.open-meteo.com/v1/forecast?"
        "latitude=33.0417&longitude=-116.8681"
        "&current=temperature_2m,weather_code,wind_speed_10m"
        "&temperature_unit=fahrenheit&wind_speed_unit=mph&timezone=America%2FLos_Angeles"
    )
    try:
        raw = urllib.request.urlopen(url, timeout=4).read().decode("utf-8", errors="replace")
        cur = json.loads(raw).get("current", {})
        temp = round(float(cur.get("temperature_2m", 0)))
        wind = round(float(cur.get("wind_speed_10m", 0)))
        code = int(cur.get("weather_code", 0))
        cond = wmo_map.get(code, "Fair")
        res = {
            "ok": True,
            "location": "Ramona, CA",
            "temp_f": temp,
            "wind_mph": wind,
            "condition": cond,
            "summary": f"{temp}?F ? {cond} (Wind {wind} mph)"
        }
        _WX_CACHE["ts"] = now
        _WX_CACHE["data"] = res
        return res
    except Exception as ex:
        return {"ok": False, "location": "Ramona, CA", "summary": "Unavailable", "error": str(ex)}

@app.get("/api/weather")
async def api_local_weather():
    return Jarvis_fetch_ramona_weather()

@app.get("/api/notes")
async def api_get_notes():
    return {"ok": True, "notes": Jarvis_load_notes()}

@app.post("/api/notes")
async def api_post_notes(payload: dict):
    action = str(payload.get("action", "add")).lower()
    if action == "delete":
        nid = str(payload.get("id", "")).strip()
        notes = [n for n in Jarvis_load_notes() if n.get("id") != nid]
        Jarvis_save_notes(notes)
        return {"ok": True, "notes": notes}
    entry = Jarvis_add_note(str(payload.get("text", "")))
    return {"ok": bool(entry), "entry": entry, "notes": Jarvis_load_notes()}

@app.get("/playlists")
async def get_playlists_state(user: str = ""):
    merged, owned = Jarvis_get_effective_playlists(user)
    return {
        "playlists": merged,
        "owned": sorted(list(owned)),
        "active_playlist": JARVIS_QUEUE_STATE.get("playlist_name", ""),
        "active_owner": JARVIS_QUEUE_STATE.get("playlist_owner", ""),
        "active_tracks": JARVIS_QUEUE_STATE.get("tracks", []),
        "active_index": JARVIS_QUEUE_STATE.get("index", -1),
        "repeat": JARVIS_QUEUE_STATE.get("repeat", True),
        "status": JARVIS_MUSIC_STATE.get("status", "stopped"),
        "now_playing": JARVIS_MUSIC_STATE.get("title", ""),
        "volume": JARVIS_MUSIC_STATE.get("volume", 80),
        "sleep_remaining_sec": max(0, int(JARVIS_SLEEP_TIMER_STATE["end_ts"] - __import__("time").time())) if JARVIS_SLEEP_TIMER_STATE.get("active") else 0,
    }


def _resolve_embeddable_yt_id(song_query: str) -> str:
    import urllib.request, urllib.parse, re as _re
    for suffix in ("", " lyrics", " audio"):
        q = urllib.parse.quote_plus(f"{song_query}{suffix}".strip())
        url = f"https://www.youtube.com/results?search_query={q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=6) as resp:
                html = resp.read().decode("utf-8", errors="ignore")
            ids = _re.findall(r'"videoId":"([a-zA-Z0-9_-]{11})"', html)
            if ids:
                return ids[0]
        except Exception:
            pass
    return ""

@app.post("/playlists/play")
async def play_playlist_track(payload: dict):
    action = str(payload.get("action", "play")).lower()
    pl_name = str(payload.get("playlist", "")).strip().lower()
    user = str(payload.get("user", "")).strip()
    clean_u = user.lower()
    idx = int(payload.get("index", 0))

    if action == "create_playlist":
        if not clean_u:
            return {"ok": False, "error": "Enter your name first to create a personal playlist."}
        if not pl_name:
            return {"ok": False, "error": "Playlist name cannot be empty."}
        base = Jarvis_load_playlists()
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.setdefault(clean_u, {})
        if pl_name in base or pl_name in u_pls:
            return {"ok": False, "error": "A playlist with that name already exists."}
        u_pls[pl_name] = []
        Jarvis_save_user_playlists(all_u)
        return {"ok": True, "playlist": pl_name}

    if action == "delete_playlist":
        if not clean_u or not pl_name:
            return {"ok": False}
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        if pl_name in u_pls:
            del u_pls[pl_name]
            Jarvis_save_user_playlists(all_u)
            return {"ok": True}
        return {"ok": False, "error": "You can only delete your own playlists."}

    if action == "add_song":
        song = str(payload.get("song", "")).strip()
        if not clean_u or not pl_name or not song:
            return {"ok": False}
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {})
        if pl_name not in u_pls:
            return {"ok": False, "error": "You can only add songs to your own playlists."}
        u_pls[pl_name].append(song)
        Jarvis_save_user_playlists(all_u)
        if JARVIS_QUEUE_STATE.get("playlist_name") == pl_name and JARVIS_QUEUE_STATE.get("playlist_owner") == clean_u:
            JARVIS_QUEUE_STATE["tracks"].append(song)
        return {"ok": True}

    if action == "remove_song":
        if not pl_name or pl_name == "all":
            return {"ok": False, "error": "Cannot delete from the combined 'all' view."}
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {}) if clean_u else {}
        if pl_name in u_pls and 0 <= idx < len(u_pls[pl_name]):
            u_pls[pl_name].pop(idx)
            Jarvis_save_user_playlists(all_u)
            if JARVIS_QUEUE_STATE.get("playlist_name") == pl_name and JARVIS_QUEUE_STATE.get("playlist_owner") == clean_u:
                JARVIS_QUEUE_STATE["tracks"] = list(u_pls[pl_name])
            return {"ok": True}
        base = Jarvis_load_playlists()
        if pl_name in base and 0 <= idx < len(base[pl_name]):
            base[pl_name].pop(idx)
            Jarvis_save_playlists(base)
            if JARVIS_QUEUE_STATE.get("playlist_name") == pl_name and not JARVIS_QUEUE_STATE.get("playlist_owner"):
                JARVIS_QUEUE_STATE["tracks"] = list(base[pl_name])
            return {"ok": True}
        return {"ok": False}

    if action == "reorder_songs":
        from_idx = int(payload.get("from_index", -1))
        to_idx = int(payload.get("to_index", -1))
        if not pl_name or pl_name == "all" or from_idx == to_idx:
            return {"ok": False}
        all_u = Jarvis_load_user_playlists()
        u_pls = all_u.get(clean_u, {}) if clean_u else {}
        if pl_name in u_pls:
            arr = u_pls[pl_name]
            if 0 <= from_idx < len(arr) and 0 <= to_idx < len(arr):
                item = arr.pop(from_idx)
                arr.insert(to_idx, item)
                Jarvis_save_user_playlists(all_u)
                if JARVIS_QUEUE_STATE.get("playlist_name") == pl_name and JARVIS_QUEUE_STATE.get("playlist_owner") == clean_u:
                    JARVIS_QUEUE_STATE["tracks"] = list(arr)
                return {"ok": True, "tracks": arr}
        base = Jarvis_load_playlists()
        if pl_name in base:
            arr = base[pl_name]
            if 0 <= from_idx < len(arr) and 0 <= to_idx < len(arr):
                item = arr.pop(from_idx)
                arr.insert(to_idx, item)
                Jarvis_save_playlists(base)
                if JARVIS_QUEUE_STATE.get("playlist_name") == pl_name and not JARVIS_QUEUE_STATE.get("playlist_owner"):
                    JARVIS_QUEUE_STATE["tracks"] = list(arr)
                return {"ok": True, "tracks": arr}
        return {"ok": False}

    if action == "seek_back_15":
        pos = Jarvis_vlc_seek(-15)
        return {"ok": True, "position_sec": pos}
    if action == "seek_fwd_15":
        pos = Jarvis_vlc_seek(15)
        return {"ok": True, "position_sec": pos}
    if action == "toggle_pause":
        if JARVIS_MUSIC_STATE.get("status") == "playing":
            Jarvis_vlc_pause()
            return {"ok": True, "status": "paused"}
        elif JARVIS_MUSIC_STATE.get("status") == "paused":
            Jarvis_vlc_resume()
            return {"ok": True, "status": "playing"}
        return {"ok": False}

    if action == "stop":
        Jarvis_vlc_stop()
        return {"ok": True, "status": "stopped"}

    if action == "next":
        res = Jarvis_queue_step(1)
        return {"ok": bool(res)}

    if action == "prev":
        res = Jarvis_queue_step(-1)
        return {"ok": bool(res)}

    if action == "sleep_timer":
        mins = float(payload.get("minutes", 0))
        if mins <= 0:
            Jarvis_cancel_sleep_timer()
            return {"ok": True, "sleep_remaining_sec": 0}
        Jarvis_start_sleep_timer(mins)
        return {"ok": True, "sleep_remaining_sec": int(mins * 60)}

    if action == "toggle_repeat":
        JARVIS_QUEUE_STATE["repeat"] = not JARVIS_QUEUE_STATE.get("repeat", True)
        return {"ok": True, "repeat": JARVIS_QUEUE_STATE["repeat"]}

    if action == "fallback_vlc":
        song_q = str(payload.get("song", "")).strip()
        if not song_q and pl_name:
            base = Jarvis_load_playlists()
            all_u = Jarvis_load_user_playlists()
            u_pls = all_u.get(clean_u, {}) if clean_u else {}
            arr = u_pls.get(pl_name) or base.get(pl_name) or []
            if 0 <= idx < len(arr):
                song_q = arr[idx]
        if song_q:
            JARVIS_QUEUE_STATE["playlist_name"] = pl_name
            JARVIS_QUEUE_STATE["playlist_owner"] = clean_u
            JARVIS_QUEUE_STATE["index"] = idx
            JARVIS_QUEUE_STATE["browser_yt_active"] = False
            threading.Thread(target=Jarvis_vlc_play, args=(song_q,), daemon=True).start()
            return {"ok": True, "mode": "vlc", "song": song_q, "index": idx}
        return {"ok": False}

    browser_yt = bool(payload.get("browser_yt", False))

    if action == "shuffle" and pl_name:
        if browser_yt:
            Jarvis_vlc_stop()
            JARVIS_QUEUE_STATE["playlist_name"] = pl_name
            JARVIS_QUEUE_STATE["playlist_owner"] = clean_u
            JARVIS_QUEUE_STATE["index"] = 0
            JARVIS_QUEUE_STATE["browser_yt_active"] = True
            return {"ok": True, "mode": "youtube", "index": 0}
        res = Jarvis_play_playlist(pl_name, 0, shuffle=True, user=user)
        return {"ok": bool(res)}

    if pl_name:
        if browser_yt:
            Jarvis_vlc_stop()
            JARVIS_QUEUE_STATE["playlist_name"] = pl_name
            JARVIS_QUEUE_STATE["playlist_owner"] = clean_u
            JARVIS_QUEUE_STATE["index"] = idx
            JARVIS_QUEUE_STATE["browser_yt_active"] = True
            return {"ok": True, "mode": "youtube", "index": idx}
        res = Jarvis_play_playlist(pl_name, idx, shuffle=False, user=user)
        return {"ok": bool(res)}

    return {"ok": False}

    if action == "stop":
        Jarvis_vlc_stop()
        return {"ok": True, "status": "stopped"}

    if action == "next":
        res = Jarvis_queue_step(1)
        return {"ok": bool(res)}

    if action == "prev":
        res = Jarvis_queue_step(-1)
        return {"ok": bool(res)}

    if action == "toggle_repeat":
        JARVIS_QUEUE_STATE["repeat"] = not JARVIS_QUEUE_STATE.get("repeat", True)
        return {"ok": True, "repeat": JARVIS_QUEUE_STATE["repeat"]}

    if action == "shuffle" and pl_name:
        res = Jarvis_play_playlist(pl_name, 0, shuffle=True)
        return {"ok": bool(res)}

    if pl_name:
        res = Jarvis_play_playlist(pl_name, idx, shuffle=False)
        return {"ok": bool(res)}

    return {"ok": False}


JARVIS_COMMS_FILE = pathlib.Path(__file__).resolve().parent / "comms_messages.json"
JARVIS_COMMS_ONLINE = {}  # {username: last_seen_epoch}

def _Jarvis_dm_thread_id(user_a: str, user_b: str) -> str:
    pair = sorted([user_a.strip(), user_b.strip()], key=lambda x: x.lower())
    return f"dm:{pair[0]}|{pair[1]}"

def _Jarvis_group_thread_id(slug: str) -> str:
    clean = re.sub(r"[^a-z0-9_-]+", "-", slug.strip().lower()).strip("-") or "general"
    return "general" if clean == "general" else f"grp:{clean}"

def Jarvis_load_comms_store() -> dict:
    if JARVIS_COMMS_FILE.exists():
        try:
            data = json.loads(JARVIS_COMMS_FILE.read_text(encoding="utf-8"))
            if isinstance(data, list):
                store = {"threads": {"general": data[-200:]}, "users": [], "groups": {"general": "General"}}
                Jarvis_save_comms_store(store)
                return store
            if isinstance(data, dict):
                data.setdefault("threads", {"general": []})
                data.setdefault("users", [])
                data.setdefault("groups", {"general": "General"})
                if "general" not in data["groups"]:
                    data["groups"]["general"] = "General"
                return data
        except Exception:
            pass
    return {"threads": {"general": []}, "users": [], "groups": {"general": "General"}}

def Jarvis_save_comms_store(store: dict):
    try:
        for tid, msgs in list(store.get("threads", {}).items()):
            store["threads"][tid] = msgs[-200:]
        JARVIS_COMMS_FILE.write_text(json.dumps(store, indent=2), encoding="utf-8")
    except Exception:
        pass

JARVIS_COMMS_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // Comms & Group Channels</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: #070B14;
      color: #E2E8F0;
      font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
      height: 100vh;
      display: flex;
      flex-direction: column;
    }
    header {
      background: #0D1424;
      border-bottom: 1px solid rgba(56, 189, 248, 0.3);
      padding: 12px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }
    .brand {
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 2px;
      color: #38BDF8;
      text-transform: uppercase;
    }
    .btn-link {
      text-decoration: none;
      background: rgba(56, 189, 248, 0.14);
      border: 1px solid rgba(56, 189, 248, 0.45);
      color: #38BDF8;
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
    }
    .btn-link:hover { background: rgba(56, 189, 248, 0.25); }
    .main-wrap {
      flex: 1;
      display: grid;
      grid-template-columns: 270px 1fr;
      overflow: hidden;
    }
    @media (max-width: 720px) {
      .main-wrap { grid-template-columns: 1fr; grid-template-rows: auto 1fr; }
    }
    aside {
      background: #0B1120;
      border-right: 1px solid rgba(148, 163, 184, 0.15);
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      overflow-y: auto;
    }
    .side-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .side-title {
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 1.4px;
      color: #94A3B8;
      text-transform: uppercase;
    }
    .mini-btn {
      background: rgba(56, 189, 248, 0.16);
      border: 1px solid rgba(56, 189, 248, 0.45);
      color: #38BDF8;
      font-size: 11px;
      font-weight: 700;
      padding: 2px 8px;
      border-radius: 6px;
      cursor: pointer;
    }
    .mini-btn:hover { background: rgba(56, 189, 248, 0.28); }
    .name-box input {
      width: 100%;
      background: #131C31;
      border: 1px solid rgba(56, 189, 248, 0.35);
      color: #F8FAFC;
      padding: 7px 9px;
      border-radius: 6px;
      font-size: 12px;
    }
    .thread-list {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .thread-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-size: 13px;
      color: #CBD5E1;
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid transparent;
      padding: 8px 10px;
      border-radius: 8px;
      cursor: pointer;
      text-align: left;
    }
    .thread-item:hover { background: rgba(56, 189, 248, 0.1); }
    .thread-item.active {
      background: rgba(56, 189, 248, 0.18);
      border-color: rgba(56, 189, 248, 0.5);
      color: #38BDF8;
      font-weight: 600;
    }
    .user-left {
      display: flex;
      align-items: center;
      gap: 8px;
      overflow: hidden;
    }
    .user-left span:last-child {
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      flex-shrink: 0;
      background: #475569;
    }
    .dot.online {
      background: #22C55E;
      box-shadow: 0 0 8px #22C55E;
    }
    .dot.group {
      background: #38BDF8;
      box-shadow: 0 0 8px rgba(56, 189, 248, 0.7);
    }
    .unread-badge {
      background: #FB7185;
      color: #070B14;
      font-size: 10px;
      font-weight: 800;
      padding: 1px 6px;
      border-radius: 999px;
    }
    .chat-panel {
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }
    .chat-subheader {
      background: #0B1120;
      border-bottom: 1px solid rgba(148, 163, 184, 0.14);
      padding: 10px 18px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 13px;
      color: #94A3B8;
    }
    .chat-subheader strong { color: #F8FAFC; }
    #messages {
      flex: 1;
      padding: 18px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .empty-hint {
      margin: auto;
      color: #64748B;
      font-size: 13px;
      text-align: center;
    }
    .msg {
      max-width: 72%;
      padding: 10px 14px;
      border-radius: 12px;
      background: #0D1424;
      border: 1px solid rgba(148, 163, 184, 0.2);
      align-self: flex-start;
    }
    .msg.mine {
      align-self: flex-end;
      background: rgba(56, 189, 248, 0.16);
      border-color: rgba(56, 189, 248, 0.45);
    }
    .msg-meta {
      font-size: 11px;
      color: #94A3B8;
      margin-bottom: 4px;
      display: flex;
      justify-content: space-between;
      gap: 12px;
    }
    .msg.mine .msg-meta { color: #7DD3FC; }
    .msg-text {
      font-size: 14px;
      line-height: 1.4;
      word-break: break-word;
    }
    .composer {
      background: #0D1424;
      border-top: 1px solid rgba(56, 189, 248, 0.25);
      padding: 12px 16px;
      display: flex;
      gap: 10px;
    }
    #msg-input {
      flex: 1;
      background: #131C31;
      border: 1px solid rgba(56, 189, 248, 0.35);
      color: #F8FAFC;
      padding: 10px 14px;
      border-radius: 8px;
      font-size: 14px;
      outline: none;
    }
    #msg-input:focus { border-color: #38BDF8; }
    #send-btn {
      background: #38BDF8;
      color: #070B14;
      border: none;
      font-weight: 700;
      padding: 0 18px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 13px;
    }
    #send-btn:hover { background: #7DD3FC; }
    /* Modal overlays */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(4, 7, 15, 0.85);
      backdrop-filter: blur(4px);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 9999;
      padding: 16px;
    }
    .modal-card {
      width: 100%;
      max-width: 380px;
      background: #0D1424;
      border: 1px solid rgba(56, 189, 248, 0.5);
      border-radius: 14px;
      padding: 20px;
      box-shadow: 0 14px 40px rgba(0, 0, 0, 0.65);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .modal-title {
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 1.2px;
      color: #38BDF8;
      text-transform: uppercase;
    }
    .modal-sub {
      font-size: 13px;
      color: #94A3B8;
      line-height: 1.4;
    }
    .modal-input {
      background: #131C31;
      border: 1px solid rgba(56, 189, 248, 0.45);
      color: #F8FAFC;
      padding: 10px 12px;
      border-radius: 8px;
      font-size: 14px;
      outline: none;
    }
    .modal-actions {
      display: flex;
      justify-content: flex-end;
      gap: 8px;
      margin-top: 4px;
    }
    .btn-primary {
      background: #38BDF8;
      color: #070B14;
      border: none;
      font-weight: 700;
      padding: 8px 16px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 13px;
    }
    .btn-secondary {
      background: #162036;
      color: #CBD5E1;
      border: 1px solid rgba(148, 163, 184, 0.3);
      padding: 8px 14px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 13px;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <header>
    <div class="brand">jarvis // Comms & Group Channels</div>
    <div style="display:flex; gap:8px; align-items:center;">
      <button type="button" id="btn-jarvis-voice" class="btn-link" style="cursor:pointer;">Voice: ON</button>
      <button type="button" id="btn-open-name-modal" class="btn-link" style="cursor:pointer;">Set Callsign</button>
      <a href="/" class="btn-link">Back to Main HUD</a>
    </div>
  </header>

  <div class="main-wrap">
    <aside>
      <div class="side-title">Your Callsign</div>
      <div class="name-box" style="display:flex; gap:6px;">
        <input id="username-input" type="text" maxlength="24" placeholder="Enter your name..." style="flex:1;" />
        <button type="button" id="btn-save-username" class="mini-btn" style="padding:0 10px;">Save</button>
      </div>

      <div class="side-row" style="margin-top:4px;">
        <span class="side-title">Group Chats</span>
        <button type="button" id="btn-open-new-group" class="mini-btn">+ New Group</button>
      </div>
      <div class="thread-list" id="channel-list"></div>

      <div class="side-title" style="margin-top:4px;">Direct Messages</div>
      <div class="thread-list" id="dm-list"></div>
    </aside>

    <section class="chat-panel">
      <div class="chat-subheader">
        <div>Active Thread: <strong id="active-thread-title"># General</strong></div>
        <div id="active-thread-status">Group Channel</div>
      </div>
            <div id="call-controls" style="display:none; padding:8px 18px; background:#0D1424; border-bottom:1px solid rgba(56,189,248,0.25); gap:10px; align-items:center; justify-content:space-between;">
        <span id="call-peer-label" style="font-size:12px; color:#7DD3FC; font-weight:600;">Direct Comms Ready</span>
        <div style="display:flex; gap:8px;">
          <button type="button" id="btn-voice-call" class="mini-btn" style="padding:5px 10px;">Voice Call</button>
          <button type="button" id="btn-video-call" class="mini-btn" style="padding:5px 10px;">Video Call</button>
        </div>
      </div>
      <div id="incoming-call-bar" style="display:none; padding:12px 18px; background:rgba(34,197,94,0.16); border-bottom:1px solid #22C55E; align-items:center; justify-content:space-between; gap:10px;">
        <span id="incoming-call-text" style="font-size:13px; font-weight:700; color:#86EFAC;">Incoming call...</span>
        <div style="display:flex; gap:8px;">
          <button type="button" id="btn-accept-call" style="background:#22C55E; color:#052E16; border:none; padding:6px 14px; border-radius:6px; font-weight:700; cursor:pointer;">Accept</button>
          <button type="button" id="btn-decline-call" style="background:#EF4444; color:#FFF; border:none; padding:6px 14px; border-radius:6px; font-weight:700; cursor:pointer;">Decline</button>
        </div>
      </div>
      <div id="active-call-panel" style="display:none; flex-direction:column; gap:10px; padding:14px 18px; background:#090F1D; border-bottom:1px solid rgba(56,189,248,0.4);">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span id="active-call-status" style="font-size:13px; font-weight:700; color:#38BDF8;">Connecting...</span>
          <div style="display:flex; gap:8px;">
            <button type="button" id="btn-toggle-mute" class="mini-btn">Mute</button>
            <button type="button" id="btn-toggle-cam" class="mini-btn">Camera Off</button>
            <button type="button" id="btn-share-screen" class="mini-btn">Share Screen</button>
            <button type="button" id="btn-hangup-call" style="background:#EF4444; color:#FFF; border:none; padding:4px 12px; border-radius:6px; font-weight:700; font-size:12px; cursor:pointer;">Hang Up</button>
          </div>
        </div>
        <div id="video-stage" style="display:none; grid-template-columns:1fr 180px; gap:10px; max-height:240px;">
          <video id="remote-video" autoplay playsinline style="width:100%; height:220px; background:#000; border-radius:8px; object-fit:cover;"></video>
          <video id="local-video" autoplay playsinline muted style="width:100%; height:220px; background:#000; border-radius:8px; object-fit:cover;"></video>
        </div>
        <audio id="remote-audio" autoplay></audio>
      </div>
      <div id="messages"></div>
      <form id="chat-form" class="composer">
        <input id="msg-input" type="text" autocomplete="off" placeholder="Message # General..." />
        <button id="send-btn" type="submit">Send</button>
      </form>
    </section>
  </div>

  <!-- Callsign Entry Modal -->
  <div id="name-modal" class="modal-backdrop">
    <form id="name-modal-form" class="modal-card">
      <div class="modal-title">Identify Callsign</div>
      <div class="modal-sub">Enter the name you want others to see in group chats and direct messages.</div>
      <input id="modal-name-input" class="modal-input" type="text" maxlength="24" placeholder="e.g., James, Alex, Sarah..." required />
      <div class="modal-actions">
        <button type="submit" class="btn-primary">Join Comms</button>
      </div>
    </form>
  </div>

  <!-- New Group Chat Modal -->
  <div id="group-modal" class="modal-backdrop">
    <form id="group-modal-form" class="modal-card">
      <div class="modal-title">Create Group Chat</div>
      <div class="modal-sub">Start a shared channel that anyone on Comms can join and message.</div>
      <input id="modal-group-input" class="modal-input" type="text" maxlength="32" placeholder="e.g., Family, Cross Country, Squad..." required />
      <div class="modal-actions">
        <button type="button" id="btn-cancel-group" class="btn-secondary">Cancel</button>
        <button type="submit" class="btn-primary">Create Group</button>
      </div>
    </form>
  </div>

  <script>
    const userInput = document.getElementById("username-input");
    const channelListEl = document.getElementById("channel-list");
    const dmListEl = document.getElementById("dm-list");
    const activeTitleEl = document.getElementById("active-thread-title");
    const activeStatusEl = document.getElementById("active-thread-status");
    const messagesEl = document.getElementById("messages");
    const chatForm = document.getElementById("chat-form");
    const msgInput = document.getElementById("msg-input");

    const nameModal = document.getElementById("name-modal");
    const nameModalForm = document.getElementById("name-modal-form");
    const modalNameInput = document.getElementById("modal-name-input");

    const groupModal = document.getElementById("group-modal");
    const groupModalForm = document.getElementById("group-modal-form");
    const modalGroupInput = document.getElementById("modal-group-input");
    let activeTarget = "general";
    let lastRenderedSig = "";

    let myName = (localStorage.getItem("jarvis_comms_name") || "").trim();
    if (myName === "Commander") {
      localStorage.removeItem("jarvis_comms_name");
      myName = "";
    }
    if (!myName) {
      nameModal.style.display = "flex";
      setTimeout(() => modalNameInput.focus(), 50);
    } else {
      userInput.value = myName;
    }

    function applyCallsign(rawName, closeModal) {
      const cleaned = (rawName || "").trim().slice(0, 24);
      if (!cleaned) return;
      myName = cleaned;
      localStorage.setItem("Jarvis_comms_name", myName);
      userInput.value = myName;
      if (closeModal && nameModal) nameModal.style.display = "none";
      lastRenderedSig = "";
      pollFeed();
    }

    nameModalForm.addEventListener("submit", (e) => {
      e.preventDefault();
      applyCallsign(modalNameInput.value, true);
    });

    userInput.addEventListener("keydown", (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        applyCallsign(userInput.value, false);
        userInput.blur();
      }
    });
    userInput.addEventListener("change", () => applyCallsign(userInput.value, false));

    const saveNameBtn = document.getElementById("btn-save-username");
    if (saveNameBtn) {
      saveNameBtn.onclick = () => applyCallsign(userInput.value, false);
    }
    const openNameModalBtn = document.getElementById("btn-open-name-modal");
    if (openNameModalBtn) {
      openNameModalBtn.onclick = () => {
        modalNameInput.value = myName || "";
        nameModal.style.display = "flex";
        setTimeout(() => modalNameInput.focus(), 50);
      };
    }

    document.getElementById("btn-open-new-group").onclick = () => {
      modalGroupInput.value = "";
      groupModal.style.display = "flex";
      setTimeout(() => modalGroupInput.focus(), 50);
    };
    document.getElementById("btn-cancel-group").onclick = () => {
      groupModal.style.display = "none";
    };

    groupModalForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const gName = modalGroupInput.value.trim().slice(0, 32);
      if (!gName) return;
      try {
        const res = await fetch("/comms/group/create", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ name: gName, creator: myName || "Guest" })
        });
        const data = await res.json();
        groupModal.style.display = "none";
        if (data.ok && data.target) {
          selectTarget(data.target, data.label || gName, true, true);
        }
      } catch (err) {}
    });

    // activeTarget is "general", "grp:<slug>", or "<username>" for a 1-on-1 DM
    let activeIsGroup = true;
    let seenCounts = JSON.parse(localStorage.getItem("Jarvis_comms_seen") || "{}");

    function escapeHtml(str) {
      return String(str).replace(/[&<>"']/g, c => ({
        "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
      }[c]));
    }

    function selectTarget(target, displayLabel, isGroup, isOnline) {
      activeTarget = target;
      activeIsGroup = isGroup;
      lastRenderedSig = "";
      if (isGroup) {
        activeTitleEl.textContent = "# " + displayLabel;
        activeStatusEl.textContent = "Group Channel";
        msgInput.placeholder = "Message # " + displayLabel + "...";
      } else {
        activeTitleEl.textContent = "@ " + displayLabel;
        activeStatusEl.textContent = isOnline ? "Online" : "Offline (history saved)";
        msgInput.placeholder = "Direct message " + displayLabel + "...";
      }
      pollFeed();
    }

    async function pollFeed() {
      if (!myName) return;
      try {
        const url = "/comms/feed?user=" + encodeURIComponent(myName) + "&target=" + encodeURIComponent(activeTarget);
        const res = await fetch(url);
        const data = await res.json();

        const onlineSet = new Set(data.online || []);
        const allUsers = (data.users || []).filter(u => u && u !== myName);
        const groups = data.groups || { general: "General" };
        const counts = data.counts || {};

        seenCounts[activeTarget] = counts[activeTarget] || 0;
        localStorage.setItem("Jarvis_comms_seen", JSON.stringify(seenCounts));

        // Render Group Chats (# General + custom groups)
        const groupEntries = Object.entries(groups);
        channelListEl.innerHTML = groupEntries.map(([gKey, gLabel]) => {
          const isAct = activeTarget === gKey;
          const unread = isAct ? 0 : Math.max(0, (counts[gKey] || 0) - (seenCounts[gKey] || 0));
          return `
            <button type="button" class="thread-item ${isAct ? "active" : ""}" data-gkey="${escapeHtml(gKey)}" data-glabel="${escapeHtml(gLabel)}">
              <div class="user-left">
                <span class="dot group"></span>
                <span># ${escapeHtml(gLabel)}</span>
              </div>
              ${unread > 0 ? `<span class="unread-badge">${unread}</span>` : ""}
            </button>
          `;
        }).join("");

        channelListEl.querySelectorAll(".thread-item").forEach(btn => {
          btn.onclick = () => selectTarget(btn.dataset.gkey, btn.dataset.glabel, true, true);
        });

        // Render 1-on-1 Direct Messages
        if (allUsers.length === 0) {
          dmListEl.innerHTML = `<div style="font-size:12px; color:#64748B; padding:4px 2px;">No other users yet. Share your link to start a DM.</div>`;
        } else {
          dmListEl.innerHTML = allUsers.map(u => {
            const isOnline = onlineSet.has(u);
            const isAct = activeTarget === u;
            const unread = isAct ? 0 : Math.max(0, (counts[u] || 0) - (seenCounts[u] || 0));
            return `
              <button type="button" class="thread-item ${isAct ? "active" : ""}" data-user="${escapeHtml(u)}" data-online="${isOnline ? "1" : "0"}">
                <div class="user-left">
                  <span class="dot ${isOnline ? "online" : ""}"></span>
                  <span>${escapeHtml(u)}</span>
                </div>
                ${unread > 0 ? `<span class="unread-badge">${unread}</span>` : ""}
              </button>
            `;
          }).join("");

          dmListEl.querySelectorAll(".thread-item").forEach(btn => {
            btn.onclick = () => selectTarget(btn.dataset.user, btn.dataset.user, false, btn.dataset.online === "1");
          });
        }

        if (!activeIsGroup) {
          activeStatusEl.textContent = onlineSet.has(activeTarget) ? "Online" : "Offline (history saved)";
        }

        // Render active thread messages
        const msgs = data.messages || [];
        const sig = activeTarget + ":" + msgs.length + ":" + (msgs.length ? msgs[msgs.length - 1].time + msgs[msgs.length - 1].text : "");
        if (sig !== lastRenderedSig) {
          const wasAtBottom = messagesEl.scrollHeight - messagesEl.scrollTop - messagesEl.clientHeight < 60;
          if (msgs.length === 0) {
            messagesEl.innerHTML = `<div class="empty-hint">No messages in this thread yet. Say hello to start the conversation!</div>`;
          } else {
            messagesEl.innerHTML = msgs.map(m => {
              const mine = m.sender === myName;
              return `
                <div class="msg ${mine ? "mine" : ""}">
                  <div class="msg-meta">
                    <strong>${escapeHtml(m.sender)}</strong>
                    <span>${escapeHtml(m.time)}</span>
                  </div>
                  <div class="msg-text">${escapeHtml(m.text)}</div>
                </div>
              `;
            }).join("");
          }
          if (wasAtBottom || lastRenderedSig === "") {
            messagesEl.scrollTop = messagesEl.scrollHeight;
          }
          lastRenderedSig = sig;
        }
      } catch (e) {}
    }

    async function sendCommsMessage(e) {
      if (e) e.preventDefault();
      let activeSender = (typeof myName !== "undefined" && myName) ? myName : (localStorage.getItem("jarvis_comms_name") || "").trim();
      if (!activeSender) {
        activeSender = "Commander";
        localStorage.setItem("jarvis_comms_name", activeSender);
        if (typeof myName !== "undefined") myName = activeSender;
      }
      const text = msgInput.value.trim();
      if (!text) return;
      msgInput.value = "";
      try {
        const res = await fetch("/comms/send", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ sender: activeSender, target: activeTarget || "general", text })
        });
        if (!res.ok) {
          console.error("Comms send HTTP error:", res.status);
          return;
        }
        lastRenderedSig = "";
        await pollFeed();
        messagesEl.scrollTop = messagesEl.scrollHeight;
      } catch (err) {
        console.error("Comms send failed:", err);
      }
    }

    chatForm.addEventListener("submit", sendCommsMessage);
    const sendBtnEl = document.getElementById("send-btn");
    if (sendBtnEl) {
      sendBtnEl.addEventListener("click", (e) => {
        e.preventDefault();
        sendCommsMessage(e);
      });
    }

    pollFeed();
    setInterval(pollFeed, 2000);

    // --- jarvis WebRTC Voice & Video Calls ---
    let pc = null;
    let localStream = null;
    let callPeer = null;
    let callMode = "audio";
    let pendingOffer = null;
    let isMuted = false;
    let isCamOff = false;
    let ringtoneTimer = null;
    let titleFlashTimer = null;
    const basePageTitle = document.title;

    function playRingBurst() {
      try {
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return;
        const ctx = new AudioCtx();
        const now = ctx.currentTime;
        [523.25, 659.25].forEach((freq, i) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now + i * 0.22);
          gain.gain.setValueAtTime(0.001, now + i * 0.22);
          gain.gain.exponentialRampToValueAtTime(0.18, now + i * 0.22 + 0.04);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + i * 0.22 + 0.20);
          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start(now + i * 0.22);
          osc.stop(now + i * 0.22 + 0.21);
        });
        setTimeout(() => { try { ctx.close(); } catch (e) {} }, 700);
      } catch (e) {}
    }

    // jarvis British Voice Synthesizer
    let _jarvisAudio = null;
    function jarvisSpeak(text, force) {
      try {
        const enabled = localStorage.getItem("jarvis_voice_enabled") !== "false";
        if (!enabled && !force) return;
        if (_jarvisAudio) {
          try { _JarvisAudio.pause(); } catch (e) {}
        }
        const audio = new Audio("/tts/jarvis?text=" + encodeURIComponent(text));
        _jarvisAudio = audio;
        audio.play().catch(() => {
          if ("speechSynthesis" in window) {
            const u = new SpeechSynthesisUtterance(text);
            u.pitch = 0.92; u.rate = 1.02;
            window.speechSynthesis.speak(u);
          }
        });
      } catch (e) {}
    }
    if ("speechSynthesis" in window) {
      window.speechSynthesis.onvoiceschanged = () => window.speechSynthesis.getVoices();
    }
    const voiceToggleBtn = document.getElementById("btn-jarvis-voice");
    if (voiceToggleBtn) {
      const syncVoiceLabel = () => {
        const on = localStorage.getItem("jarvis_voice_enabled") !== "false";
        voiceToggleBtn.textContent = on ? "Voice: ON" : "Voice: OFF";
      };
      syncVoiceLabel();
      voiceToggleBtn.onclick = () => {
        const currentlyOn = localStorage.getItem("jarvis_voice_enabled") !== "false";
        localStorage.setItem("jarvis_voice_enabled", currentlyOn ? "false" : "true");
        syncVoiceLabel();
        if (!currentlyOn) jarvisSpeak("jarvis vocal interface online.", true);
      };
    }

    function startIncomingAlert(caller, mode) {
      stopIncomingAlert();
      playRingBurst();
      JarvisSpeak(`Incoming ${(mode || "audio")} call from ${caller}.`);
      ringtoneTimer = setInterval(playRingBurst, 1800);
      let flip = false;
      titleFlashTimer = setInterval(() => {
        flip = !flip;
        document.title = flip ? `INCOMING ${(mode || "AUDIO").toUpperCase()} CALL ? ${caller}` : basePageTitle;
      }, 900);
      if ("Notification" in window && Notification.permission === "granted") {
        try {
          new Notification("Jarvis Incoming Call", {
            body: `${caller} is starting a ${(mode || "audio")} call`
          });
        } catch (e) {}
      }
    }

    function stopIncomingAlert() {
      if (ringtoneTimer) { clearInterval(ringtoneTimer); ringtoneTimer = null; }
      if (titleFlashTimer) { clearInterval(titleFlashTimer); titleFlashTimer = null; }
      document.title = basePageTitle;
    }

    if ("Notification" in window && Notification.permission === "default") {
      document.addEventListener("click", () => {
        if (Notification.permission === "default") {
          Notification.requestPermission().catch(() => {});
        }
      }, { once: true });
    }

    const callControlsEl = document.getElementById("call-controls");
    const callPeerLabelEl = document.getElementById("call-peer-label");
    const incomingBarEl = document.getElementById("incoming-call-bar");
    const incomingTextEl = document.getElementById("incoming-call-text");
    const activePanelEl = document.getElementById("active-call-panel");
    const callActiveStatusEl = document.getElementById("active-call-status");
    const videoStageEl = document.getElementById("video-stage");
    const remoteVideoEl = document.getElementById("remote-video");
    const localVideoEl = document.getElementById("local-video");
    const remoteAudioEl = document.getElementById("remote-audio");

    function updateCallBarVisibility() {
      const t = (typeof activeTarget !== "undefined" ? activeTarget : "general") || "general";
      const isDM = t !== "general" && !t.startsWith("grp:");
      if (callControlsEl) {
        callControlsEl.style.display = isDM ? "flex" : "none";
        if (isDM && callPeerLabelEl) callPeerLabelEl.textContent = "Direct Line: " + t;
      }
    }
    setInterval(updateCallBarVisibility, 600);

    async function sendSignal(to, type, data, mode) {
      const me = (typeof myName !== "undefined" && myName) ? myName : (localStorage.getItem("jarvis_comms_name") || "Commander");
      await fetch("/comms/call/signal", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ from: me, to, type, data, mode: mode || callMode })
      });
    }

    function cleanupCall(notifyPeer) {
      stopIncomingAlert();
      if (notifyPeer && callPeer) {
        sendSignal(callPeer, "hangup", null, callMode).catch(() => {});
      }
      if (pc) { try { pc.close(); } catch (e) {} pc = null; }
      if (localStream) { localStream.getTracks().forEach(t => t.stop()); localStream = null; }
      pendingOffer = null;
      callPeer = null;
      isMuted = false;
      isCamOff = false;
      if (incomingBarEl) incomingBarEl.style.display = "none";
      if (activePanelEl) activePanelEl.style.display = "none";
      if (videoStageEl) videoStageEl.style.display = "none";
    }

    async function createPeerConnection(peer) {
      const conn = new RTCPeerConnection({
        iceServers: [{ urls: "stun:stun.l.google.com:19302" }, { urls: "stun:stun1.l.google.com:19302" }]
      });
      conn.onicecandidate = (ev) => {
        if (ev.candidate) sendSignal(peer, "ice", ev.candidate, callMode);
      };
      conn.ontrack = (ev) => {
        const stream = ev.streams[0];
        if (callMode === "video") {
          remoteVideoEl.srcObject = stream;
        } else {
          remoteAudioEl.srcObject = stream;
        }
        callActiveStatusEl.textContent = "Connected with " + peer + " (" + callMode.toUpperCase() + ")";
      };
      conn.onconnectionstatechange = () => {
        if (["disconnected", "failed", "closed"].includes(conn.connectionState)) {
          cleanupCall(false);
        }
      };
      localStream = await navigator.mediaDevices.getUserMedia({ audio: true, video: callMode === "video" });
      localStream.getTracks().forEach(track => conn.addTrack(track, localStream));
      if (callMode === "video") {
        videoStageEl.style.display = "grid";
        localVideoEl.srcObject = localStream;
      } else {
        videoStageEl.style.display = "none";
      }
      return conn;
    }

    async function startCall(mode) {
      const targetUser = (typeof activeTarget !== "undefined" ? activeTarget : "");
      if (!targetUser || targetUser === "general" || targetUser.startsWith("grp:")) return;
      cleanupCall(false);
      callMode = mode;
      callPeer = targetUser;
      activePanelEl.style.display = "flex";
      callActiveStatusEl.textContent = "Calling " + callPeer + "...";
      try {
        pc = await createPeerConnection(callPeer);
        const offer = await pc.createOffer();
        await pc.setLocalDescription(offer);
        await sendSignal(callPeer, "offer", offer, callMode);
      } catch (err) {
        alert("Microphone/Camera access failed: " + err.message);
        cleanupCall(false);
      }
    }

    document.getElementById("btn-voice-call").onclick = () => startCall("audio");
    document.getElementById("btn-video-call").onclick = () => startCall("video");
    document.getElementById("btn-hangup-call").onclick = () => cleanupCall(true);

    document.getElementById("btn-toggle-mute").onclick = (e) => {
      if (!localStream) return;
      isMuted = !isMuted;
      localStream.getAudioTracks().forEach(t => t.enabled = !isMuted);
      e.target.textContent = isMuted ? "Unmute" : "Mute";
    };

    document.getElementById("btn-toggle-cam").onclick = (e) => {
      if (!localStream) return;
      isCamOff = !isCamOff;
      localStream.getVideoTracks().forEach(t => t.enabled = !isCamOff);
      e.target.textContent = isCamOff ? "Camera On" : "Camera Off";
    };

    document.getElementById("btn-accept-call").onclick = async () => {
      if (!pendingOffer) return;
      const { from, data, mode } = pendingOffer;
      pendingOffer = null;
      stopIncomingAlert();
      incomingBarEl.style.display = "none";
      callPeer = from;
      callMode = mode || "audio";
      activePanelEl.style.display = "flex";
      callActiveStatusEl.textContent = "Connecting to " + callPeer + "...";
      try {
        pc = await createPeerConnection(callPeer);
        await pc.setRemoteDescription(new RTCSessionDescription(data));
        const answer = await pc.createAnswer();
        await pc.setLocalDescription(answer);
        await sendSignal(callPeer, "answer", answer, callMode);
      } catch (err) {
        alert("Could not answer call: " + err.message);
        cleanupCall(true);
      }
    };

    document.getElementById("btn-decline-call").onclick = () => {
      if (pendingOffer) {
        sendSignal(pendingOffer.from, "hangup", null, pendingOffer.mode).catch(() => {});
      }
      cleanupCall(false);
    };

    async function pollCallSignals() {
      const me = (typeof myName !== "undefined" && myName) ? myName : (localStorage.getItem("Jarvis_comms_name") || "").trim();
      if (!me) return;
      try {
        const res = await fetch("/comms/call/poll?user=" + encodeURIComponent(me));
        const payload = await res.json();
        for (const sig of (payload.signals || [])) {
          if (sig.type === "offer") {
            if (pc) {
              await sendSignal(sig.from, "hangup", null, sig.mode);
              continue;
            }
            pendingOffer = sig;
            incomingTextEl.textContent = "Incoming " + (sig.mode || "audio").toUpperCase() + " call from " + sig.from;
            incomingBarEl.style.display = "flex";
            startIncomingAlert(sig.from, sig.mode);
          } else if (sig.type === "answer" && pc && sig.from === callPeer) {
            await pc.setRemoteDescription(new RTCSessionDescription(sig.data));
          } else if (sig.type === "ice" && pc && sig.from === callPeer && sig.data) {
            await pc.addIceCandidate(new RTCIceCandidate(sig.data));
          } else if (sig.type === "hangup" && (sig.from === callPeer || (pendingOffer && sig.from === pendingOffer.from))) {
            cleanupCall(false);
          }
        }
      } catch (e) {}
    }
    // Auto-dial contact triggered via Main HUD voice command
    (function checkAutoCall() {
      try {
        const raw = sessionStorage.getItem("Jarvis_auto_call");
        if (!raw) return;
        sessionStorage.removeItem("Jarvis_auto_call");
        const req = JSON.parse(raw);
        if (!req || !req.target) return;
        const wanted = req.target.trim().toLowerCase();
        let attempts = 0;
        const timer = setInterval(() => {
          attempts++;
          const btns = Array.from(document.querySelectorAll(".thread-item[data-user]"));
          const exact = btns.find(b => (b.dataset.user || "").toLowerCase() === wanted);
          const partial = exact || btns.find(b => (b.dataset.user || "").toLowerCase().includes(wanted));
          if (partial) {
            clearInterval(timer);
            const uName = partial.dataset.user;
            const isOnline = partial.dataset.online === "1";
            selectTarget(uName, uName, false, isOnline);
            setTimeout(() => startCall(req.mode === "video" ? "video" : "audio"), 250);
          } else if (attempts >= 12) {
            clearInterval(timer);
            selectTarget(req.target.trim(), req.target.trim(), false, false);
            setTimeout(() => startCall(req.mode === "video" ? "video" : "audio"), 250);
          }
        }, 250);
      } catch (e) {}
    })();

    setInterval(pollCallSignals, 1000);

  </script>

</html>"""

@app.get("/tts/jarvis")
async def tts_Jarvis(text: str = "Jarvis vocal interface online."):
    import io
    import edge_tts
    from fastapi.responses import StreamingResponse
    import re
    clean_text = re.sub(r"[*#`>_~]+", " ", (text or "")).strip()[:2500] or "At your service."
    communicate = edge_tts.Communicate(clean_text, voice="en-GB-RyanNeural", rate="+2%", pitch="-3Hz")
    buf = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            buf.write(chunk["data"])
    buf.seek(0)
    return StreamingResponse(buf, media_type="audio/mpeg")

STUDIO_SAVES_PATH = pathlib.Path(__file__).with_name("studio_creations.json")

def _load_studio_creations():
    if not STUDIO_SAVES_PATH.exists():
        return []
    try:
        data = json.loads(STUDIO_SAVES_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []

def _save_studio_creations(items):
    tmp = STUDIO_SAVES_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(items, indent=2), encoding="utf-8")
    tmp.replace(STUDIO_SAVES_PATH)

@app.get("/studio/creations")
async def list_studio_creations():
    items = _load_studio_creations()
    return {
        "ok": True,
        "creations": [
            {
                "id": it.get("id", ""),
                "title": it.get("title", "Untitled"),
                "mode": it.get("mode", "app"),
                "prompt": it.get("prompt", ""),
                "created_at": it.get("created_at", "")
            }
            for it in items
        ]
    }

@app.get("/studio/creations/{item_id}")
async def get_studio_creation(item_id: str):
    for it in _load_studio_creations():
        if it.get("id") == item_id:
            return {"ok": True, "creation": it}
    return {"ok": False, "error": "Creation not found."}

@app.get("/studio/launch/{item_id}")
async def launch_studio_creation(item_id: str):
    from fastapi.responses import HTMLResponse
    for it in _load_studio_creations():
        if it.get("id") == item_id:
            return HTMLResponse(it.get("html", "<h1>Empty creation</h1>"))
    return HTMLResponse("<h1>Creation not found</h1>", status_code=404)

@app.post("/studio/creations")
async def save_studio_creation(payload: dict):
    import uuid, datetime
    title = str(payload.get("title", "")).strip() or "Untitled Creation"
    mode = str(payload.get("mode", "app")).strip().lower()
    prompt = str(payload.get("prompt", "")).strip()
    html_code = str(payload.get("html", "")).strip()
    if not html_code:
        return {"ok": False, "error": "Nothing generated to save yet."}
    items = _load_studio_creations()
    item_id = uuid.uuid4().hex[:10]
    items.insert(0, {
        "id": item_id,
        "title": title,
        "mode": mode,
        "prompt": prompt,
        "html": html_code,
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    _save_studio_creations(items)
    return {"ok": True, "id": item_id}

@app.delete("/studio/creations/{item_id}")
async def delete_studio_creation(item_id: str):
    items = _load_studio_creations()
    filtered = [it for it in items if it.get("id") != item_id]
    if len(filtered) == len(items):
        return {"ok": False, "error": "Creation not found."}
    _save_studio_creations(filtered)
    return {"ok": True}


@app.post("/vision/scan")
async def vision_scan(payload: dict):
    import base64
    image_data = str(payload.get("image", "")).strip()
    prompt = str(payload.get("prompt", "")).strip() or (
        "You are Vision, the AI assistant for Jarvis, Tony jarvis's AI assistant. Briefly and clearly describe what you see in this image, "
        "highlight any key details or text, and offer concise helpful assistance if relevant. Keep it under 4 sentences."
    )
    if not image_data:
        return {"ok": False, "error": "No image snapshot provided."}

    try:
        mime_type = "image/jpeg"
        b64_part = image_data
        if image_data.startswith("data:") and "," in image_data:
            header, b64_part = image_data.split(",", 1)
            if ";" in header:
                mime_type = header[5:].split(";", 1)[0] or "image/jpeg"

        raw_bytes = base64.b64decode(b64_part)
        resp = jarvis.ai.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                types.Part.from_bytes(data=raw_bytes, mime_type=mime_type),
                prompt
            ]
        )
        reply = (resp.text or "").strip() or "Visual scan complete, Sir, though no clear details stood out."
        return {"ok": True, "reply": reply}
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@app.post("/studio/generate")
async def studio_generate(payload: dict):
    import re
    mode = str(payload.get("mode", "app")).strip().lower()
    prompt = str(payload.get("prompt", "")).strip()
    existing_html = str(payload.get("existing_html", "")).strip()
    if not prompt:
        return {"ok": False, "error": "Please enter a description first."}

    if mode == "video":
        sys_prompt = (
            "You are Vision, the AI assistant for Jarvis, an expert creative graphics and motion engineer. "
            "Generate a complete, self-contained single-file HTML5 document with a full-window <canvas> "
            "that renders a rich, smooth, 60fps animated cinematic motion scene matching the user's description. "
            "Include procedural lighting, particles, smooth motion, atmospheric color gradients, and subtle sound-free visual polish. "
            "Expose window.togglePause = () => { paused = !paused; return paused; } and window.restartScene = () => { ... } on window. "
            "Output ONLY raw valid HTML starting with <!DOCTYPE html> and ending with </html>. Do NOT include markdown fences or explanations."
        )
    else:
        sys_prompt = (
            "You are Vision, the AI assistant for Jarvis, an expert full-stack software engineer. "
            "Generate a complete, self-contained, polished single-file HTML/CSS/JS web application matching the user's description. "
            "Make it responsive, interactive, visually sleek, and completely self-contained with zero external dependencies that might fail. "
            "Output ONLY raw valid HTML starting with <!DOCTYPE html> and ending with </html>. Do NOT include markdown fences or explanations."
        )

    try:
        if existing_html:
            full_prompt = (
                f"{sys_prompt}\n\n"
                f"TASK: Modify and improve the EXISTING HTML document below according to the user's refinement request. "
                f"Preserve all working features, layout, and structure unless the user explicitly asks to change them.\n\n"
                f"REFINEMENT REQUEST: {prompt}\n\n"
                f"EXISTING HTML:\n{existing_html}"
            )
        else:
            full_prompt = f"{sys_prompt}\n\nUSER DESCRIPTION: {prompt}"

        resp = jarvis.ai.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=full_prompt
        )
        code = (resp.text or "").strip()
        code = re.sub(r"^```(?:html)?\s*", "", code, flags=re.IGNORECASE)
        code = re.sub(r"\s*```$", "", code).strip()
        if "<html" not in code.lower():
            code = f"<!DOCTYPE html><html><body>{code}</html>"
        return {"ok": True, "html": code, "mode": mode}
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


MISSION_LOG_PATH = pathlib.Path(__file__).with_name("mission_log.json")
VAULT_NOTES_PATH = pathlib.Path(__file__).with_name("vault_notes.json")

def _load_json_list(path_obj):
    if not path_obj.exists():
        return []
    try:
        data = json.loads(path_obj.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []

def _save_json_list(path_obj, items):
    tmp = path_obj.with_suffix(".tmp")
    tmp.write_text(json.dumps(items, indent=2), encoding="utf-8")
    tmp.replace(path_obj)

@app.get("/tactical/telemetry")
async def tactical_telemetry():
    import platform, shutil
    cpu_pct = 0.0
    ram_pct = 0.0
    ram_used_gb = 0.0
    ram_total_gb = 0.0
    battery_pct = None
    battery_plugged = None
    try:
        import psutil
        cpu_pct = psutil.cpu_percent(interval=0.1)
        vm = psutil.virtual_memory()
        ram_pct = vm.percent
        ram_used_gb = round(vm.used / (1024 ** 3), 1)
        ram_total_gb = round(vm.total / (1024 ** 3), 1)
        bat = psutil.sensors_battery()
        if bat:
            battery_pct = round(bat.percent)
            battery_plugged = bool(bat.power_plugged)
    except Exception:
        pass

    du = shutil.disk_usage(pathlib.Path(__file__).anchor)
    disk_pct = round((du.used / du.total) * 100, 1) if du.total else 0.0
    return {
        "ok": True,
        "cpu": cpu_pct,
        "ram_pct": ram_pct,
        "ram_used_gb": ram_used_gb,
        "ram_total_gb": ram_total_gb,
        "disk_pct": disk_pct,
        "battery_pct": battery_pct,
        "battery_plugged": battery_plugged,
        "os": f"{platform.system()} {platform.release()}"
    }

@app.get("/tactical/missions")
async def get_missions():
    return {"ok": True, "items": _load_json_list(MISSION_LOG_PATH)}

@app.post("/tactical/missions")
async def add_mission(payload: dict):
    import uuid, datetime
    text = str(payload.get("text", "")).strip()
    if not text:
        return {"ok": False, "error": "Empty mission entry."}
    items = _load_json_list(MISSION_LOG_PATH)
    items.insert(0, {
        "id": uuid.uuid4().hex[:8],
        "text": text,
        "done": False,
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    _save_json_list(MISSION_LOG_PATH, items)
    return {"ok": True}

@app.post("/tactical/missions/{item_id}/toggle")
async def toggle_mission(item_id: str):
    items = _load_json_list(MISSION_LOG_PATH)
    for it in items:
        if it.get("id") == item_id:
            it["done"] = not bool(it.get("done"))
    _save_json_list(MISSION_LOG_PATH, items)
    return {"ok": True}

@app.delete("/tactical/missions/{item_id}")
async def delete_mission(item_id: str):
    items = [it for it in _load_json_list(MISSION_LOG_PATH) if it.get("id") != item_id]
    _save_json_list(MISSION_LOG_PATH, items)
    return {"ok": True}

@app.get("/tactical")
async def tactical_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // TACTICAL COMMAND</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.92);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --green: #22c55e;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: radial-gradient(circle at 50% 10%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 14px 24px;
      border-bottom: 1px solid var(--border);
      background: rgba(4, 10, 22, 0.94);
    }
    .brand { font-size: 1.05rem; font-weight: 700; letter-spacing: 2px; color: var(--cyan); }
    .nav-links { display: flex; flex-wrap: wrap; gap: 8px; }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid var(--border);
      color: var(--cyan);
      padding: 7px 13px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.82rem;
      text-decoration: none;
      transition: all 0.2s;
    }
    .btn:hover { background: rgba(0, 243, 255, 0.24); }
    .btn-amber { border-color: rgba(255, 174, 0, 0.45); color: var(--amber); background: rgba(255, 174, 0, 0.1); }
    main {
      flex: 1;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
      gap: 18px;
      padding: 20px 24px;
      max-width: 1460px;
      width: 100%;
      margin: 0 auto;
    }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      box-shadow: 0 8px 30px rgba(0,0,0,0.45);
    }
    h2 { font-size: 0.82rem; text-transform: uppercase; letter-spacing: 1.6px; color: var(--muted); }
    .gauge-row { display: flex; flex-direction: column; gap: 6px; }
    .gauge-top { display: flex; justify-content: space-between; font-size: 0.88rem; }
    .bar-bg { height: 10px; background: rgba(255,255,255,0.08); border-radius: 999px; overflow: hidden; }
    .bar-fill { height: 100%; background: linear-gradient(90deg, var(--cyan), #38bdf8); width: 0%; transition: width 0.5s; }
    .timer-display { font-size: 2.6rem; font-weight: 700; letter-spacing: 3px; text-align: center; color: var(--cyan); padding: 12px 0; }
    .mission-item {
      display: flex; align-items: center; gap: 10px; padding: 9px 11px;
      background: rgba(255,255,255,0.04); border: 1px solid rgba(0,243,255,0.18); border-radius: 8px;
    }
    .mission-item.done span { text-decoration: line-through; opacity: 0.55; }
    input[type="text"] {
      flex: 1; background: rgba(3, 10, 22, 0.88); border: 1px solid var(--border);
      border-radius: 6px; padding: 8px 11px; color: var(--text); outline: none;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <header>
    <div class="brand">jarvis // TACTICAL COMMAND</div>
    <div class="nav-links">
      <a class="btn" href="/">Main HUD</a>
      <a class="btn" href="/comms">Comms</a>
      <a class="btn" href="/music">Music</a>
      <a class="btn" href="/studio">Studio</a>
      <a class="btn" href="/academy">Academy</a>
      <a class="btn" href="/holo">3D Holo</a>
      <a class="btn" href="/vault">Vault</a>
    </div>
  </header>

  <main>
    <section class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h2>Live System Telemetry</h2>
        <button class="btn" onclick="speakDiagnostics()">Speak Status</button>
      </div>
      <div class="gauge-row">
        <div class="gauge-top"><span>CPU Load</span><strong id="cpu-val">--%</strong></div>
        <div class="bar-bg"><div class="bar-fill" id="cpu-bar"></div></div>
      </div>
      <div class="gauge-row">
        <div class="gauge-top"><span>Memory (RAM)</span><strong id="ram-val">--%</strong></div>
        <div class="bar-bg"><div class="bar-fill" id="ram-bar"></div></div>
      </div>
      <div class="gauge-row">
        <div class="gauge-top"><span>Storage Drive</span><strong id="disk-val">--%</strong></div>
        <div class="bar-bg"><div class="bar-fill" id="disk-bar"></div></div>
      </div>
      <div class="gauge-row">
        <div class="gauge-top"><span>Power / Battery</span><strong id="bat-val">--</strong></div>
        <div class="bar-bg"><div class="bar-fill" id="bat-bar" style="background:linear-gradient(90deg, var(--green), var(--cyan));"></div></div>
      </div>
      <div id="os-info" style="font-size:0.8rem; color:var(--muted);">Scanning host architecture...</div>
    </section>

    <section class="card">
      <h2>Tactical Countdown & Protocol Macros</h2>
      <div class="timer-display" id="timer-readout">25:00</div>
      <div style="display:flex; flex-wrap:wrap; gap:8px; justify-content:center;">
        <button class="btn" onclick="setTimerMinutes(5)">5m</button>
        <button class="btn" onclick="setTimerMinutes(15)">15m</button>
        <button class="btn" onclick="setTimerMinutes(25)">25m Focus</button>
        <button class="btn" onclick="setTimerMinutes(45)">45m Deep</button>
      </div>
      <div style="display:flex; gap:8px; justify-content:center;">
        <button class="btn" style="font-weight:700;" onclick="startTimer()">Start</button>
        <button class="btn btn-amber" onclick="pauseTimer()">Pause</button>
        <button class="btn" onclick="resetTimer()">Reset</button>
      </div>
      <h2 style="margin-top:8px;">Quick Protocols</h2>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
        <button class="btn" onclick="runProtocol('study')">Engage Study Protocol</button>
        <button class="btn btn-amber" onclick="runProtocol('builder')">Engage Builder Protocol</button>
        <button class="btn" onclick="runProtocol('holo')">Launch 3D Holo Deck</button>
        <button class="btn" onclick="runProtocol('vault')">Open Knowledge Vault</button>
      </div>
    </section>

    <section class="card">
      <h2>Persistent Mission Log</h2>
      <div style="display:flex; gap:8px;">
        <input type="text" id="mission-input" placeholder="Log objective or task..." onkeydown="if(event.key==='Enter') addMission()" />
        <button class="btn" onclick="addMission()">Add</button>
        <button class="btn btn-amber" onclick="dictateMission()">Dictate</button>
      </div>
      <div id="mission-list" style="display:flex; flex-direction:column; gap:8px; max-height:360px; overflow-y:auto;"></div>
    </section>
  </main>

  <script>
    let lastTelemetry = null;
    let timerTotalSec = 25 * 60;
    let timerRemainingSec = 25 * 60;
    let timerInterval = null;

    async function pollTelemetry() {
      try {
        const res = await fetch("/tactical/telemetry");
        const d = await res.json();
        if (!d.ok) return;
        lastTelemetry = d;
        document.getElementById("cpu-val").textContent = d.cpu + "%";
        document.getElementById("cpu-bar").style.width = Math.min(100, d.cpu) + "%";
        document.getElementById("ram-val").textContent = `${d.ram_pct}% (${d.ram_used_gb}/${d.ram_total_gb} GB)`;
        document.getElementById("ram-bar").style.width = Math.min(100, d.ram_pct) + "%";
        document.getElementById("disk-val").textContent = d.disk_pct + "%";
        document.getElementById("disk-bar").style.width = Math.min(100, d.disk_pct) + "%";
        if (d.battery_pct !== null) {
          document.getElementById("bat-val").textContent = d.battery_pct + "% " + (d.battery_plugged ? "(AC Power)" : "(Battery)");
          document.getElementById("bat-bar").style.width = Math.min(100, d.battery_pct) + "%";
        } else {
          document.getElementById("bat-val").textContent = "AC Desktop Power";
          document.getElementById("bat-bar").style.width = "100%";
        }
        document.getElementById("os-info").textContent = "Host OS: " + d.os;
      } catch (e) {}
    }

    function speakDiagnostics() {
      if (!lastTelemetry) return;
      const batMsg = lastTelemetry.battery_pct !== null ? `, and battery is at ${lastTelemetry.battery_pct} percent` : "";
      const text = `All systems nominal. CPU load is at ${lastTelemetry.cpu} percent, memory usage is ${lastTelemetry.ram_pct} percent${batMsg}.`;
      new Audio("/tts/jarvis?text=" + encodeURIComponent(text)).play().catch(() => {});
    }

    function updateTimerReadout() {
      const m = String(Math.floor(timerRemainingSec / 60)).padStart(2, "0");
      const s = String(timerRemainingSec % 60).padStart(2, "0");
      document.getElementById("timer-readout").textContent = `${m}:${s}`;
    }
    function setTimerMinutes(mins) {
      pauseTimer();
      timerTotalSec = mins * 60;
      timerRemainingSec = timerTotalSec;
      updateTimerReadout();
    }
    function startTimer() {
      if (timerInterval) return;
      timerInterval = setInterval(() => {
        if (timerRemainingSec > 0) {
          timerRemainingSec--;
          updateTimerReadout();
        } else {
          pauseTimer();
          new Audio("/tts/jarvis?text=" + encodeURIComponent("Timer complete.")).play().catch(() => {});
        }
      }, 1000);
    }
    function pauseTimer() { clearInterval(timerInterval); timerInterval = null; }
    function resetTimer() { pauseTimer(); timerRemainingSec = timerTotalSec; updateTimerReadout(); }

    function runProtocol(name) {
      if (name === "study") {
        setTimerMinutes(25); startTimer();
        new Audio("/tts/jarvis?text=" + encodeURIComponent("Study protocol engaged. 25 minute focus timer active.")).play().catch(() => {});
        setTimeout(() => { window.location.href = "/academy"; }, 1400);
      } else if (name === "builder") {
        window.location.href = "/studio";
      } else if (name === "holo") {
        window.location.href = "/holo";
      } else if (name === "vault") {
        window.location.href = "/vault";
      }
    }

    async function loadMissions() {
      const res = await fetch("/tactical/missions");
      const data = await res.json();
      const box = document.getElementById("mission-list");
      const items = data.items || [];
      if (!items.length) {
        box.innerHTML = `<div style="font-size:0.82rem; color:var(--muted);">No active objectives logged.</div>`;
        return;
      }
      box.innerHTML = items.map(it => `
        <div class="mission-item ${it.done ? "done" : ""}">
          <input type="checkbox" ${it.done ? "checked" : ""} onchange="toggleMission('${it.id}')" />
          <span style="flex:1; font-size:0.88rem;">${String(it.text).replace(/</g, "&lt;")}</span>
          <button class="btn btn-amber" style="padding:2px 7px; font-size:0.72rem;" onclick="deleteMission('${it.id}')">X</button>
        </div>
      `).join("");
    }

    async function addMission() {
      const inp = document.getElementById("mission-input");
      const text = inp.value.trim();
      if (!text) return;
      await fetch("/tactical/missions", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text })
      });
      inp.value = "";
      loadMissions();
    }

    async function toggleMission(id) {
      await fetch("/tactical/missions/" + encodeURIComponent(id) + "/toggle", { method: "POST" });
      loadMissions();
    }

    async function deleteMission(id) {
      await fetch("/tactical/missions/" + encodeURIComponent(id), { method: "DELETE" });
      loadMissions();
    }

    function dictateMission() {
      const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (!SpeechRec) return;
      const rec = new SpeechRec();
      rec.lang = "en-US";
      rec.onresult = e => {
        document.getElementById("mission-input").value = e.results[0][0].transcript;
        addMission();
      };
      rec.start();
    }

    pollTelemetry();
    setInterval(pollTelemetry, 3000);
    loadMissions();
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/holo")
async def holo_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // 3D HOLOGRAM DECK</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: #02060f;
      color: #e2f1ff;
      overflow: hidden;
      height: 100vh;
      display: flex;
      flex-direction: column;
    }
    header {
      position: relative;
      z-index: 10;
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 14px 24px;
      border-bottom: 1px solid rgba(0, 243, 255, 0.28);
      background: rgba(4, 10, 22, 0.88);
    }
    .brand { font-size: 1.05rem; font-weight: 700; letter-spacing: 2px; color: #00f3ff; }
    .nav-links { display: flex; flex-wrap: wrap; gap: 8px; }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid rgba(0, 243, 255, 0.35);
      color: #00f3ff;
      padding: 7px 13px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.82rem;
      text-decoration: none;
    }
    .btn.active { background: #00f3ff; color: #03101f; font-weight: 700; }
    #holo-canvas { flex: 1; display: block; width: 100%; height: 100%; }
    .hud-controls {
      position: fixed;
      bottom: 22px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 10;
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      background: rgba(6, 16, 32, 0.88);
      border: 1px solid rgba(0, 243, 255, 0.35);
      padding: 12px 18px;
      border-radius: 999px;
      box-shadow: 0 0 28px rgba(0, 243, 255, 0.2);
    }
    .telemetry-overlay {
      position: fixed;
      top: 74px;
      left: 24px;
      z-index: 10;
      font-size: 0.8rem;
      color: #7aa2c4;
      line-height: 1.6;
      pointer-events: none;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <header>
    <div class="brand">jarvis // 3D HOLOGRAM DECK</div>
    <div class="nav-links">
      <a class="btn" href="/">Main HUD</a>
      <a class="btn" href="/comms">Comms</a>
      <a class="btn" href="/music">Music</a>
      <a class="btn" href="/studio">Studio</a>
      <a class="btn" href="/academy">Academy</a>
      <a class="btn" href="/tactical">Tactical</a>
      <a class="btn" href="/vault">Vault</a>
    </div>
  </header>

  <div class="telemetry-overlay">
    <div>PROJECTION MATRIX: <strong style="color:#00f3ff;" id="proj-label">MARK LXXXV Quantum Core</strong></div>
    <div>INTERACTION: Drag to orbit | Scroll to zoom</div>
    <div id="world-clocks"></div>
  </div>

  <canvas id="holo-canvas"></canvas>

  <div class="hud-controls">
    <button class="btn active" id="btn-reactor" onclick="setHoloMode('reactor')">Quantum Core Core</button>
    <button class="btn" id="btn-earth" onclick="setHoloMode('earth')">Global Wireframe</button>
    <button class="btn" id="btn-sphere" onclick="setHoloMode('sphere')">Audio Frequency Sphere</button>
    <button class="btn" id="btn-mic" onclick="enableMicReact()">Mic Reactive</button>
  </div>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script>
    const canvas = document.getElementById("holo-canvas");
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
    renderer.setPixelRatio(window.devicePixelRatio);
    renderer.setSize(window.innerWidth, window.innerHeight - 56);

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(50, window.innerWidth / (window.innerHeight - 56), 0.1, 1000);
    camera.position.z = 6.2;

    const group = new THREE.Group();
    scene.add(group);

    let holoMode = "reactor";
    let analyser = null;
    let freqData = null;
    let isDragging = false;
    let prevX = 0, prevY = 0;

    function buildModel(mode) {
      while (group.children.length) group.remove(group.children[0]);
      const cyanMat = new THREE.MeshBasicMaterial({ color: 0x00f3ff, wireframe: true, transparent: true, opacity: 0.72 });
      const amberMat = new THREE.MeshBasicMaterial({ color: 0xffae00, wireframe: true, transparent: true, opacity: 0.55 });

      if (mode === "reactor") {
        const outer = new THREE.Mesh(new THREE.TorusGeometry(2.0, 0.16, 16, 48), cyanMat);
        const mid = new THREE.Mesh(new THREE.TorusGeometry(1.35, 0.12, 12, 36), amberMat);
        const core = new THREE.Mesh(new THREE.IcosahedronGeometry(0.78, 2), cyanMat);
        group.add(outer, mid, core);
        document.getElementById("proj-label").textContent = "MARK LXXXV Quantum Core";
      } else if (mode === "earth") {
        const globe = new THREE.Mesh(new THREE.SphereGeometry(2.1, 28, 20), cyanMat);
        const ring = new THREE.Mesh(new THREE.RingGeometry(2.45, 2.52, 64), amberMat);
        ring.rotation.x = Math.PI / 2.4;
        group.add(globe, ring);
        document.getElementById("proj-label").textContent = "GLOBAL TELEMETRY SPHERE";
      } else {
        const sphere = new THREE.Mesh(new THREE.IcosahedronGeometry(2.0, 3), cyanMat);
        group.add(sphere);
        document.getElementById("proj-label").textContent = "HARMONIC FREQUENCY MATRIX";
      }
    }

    function setHoloMode(mode) {
      holoMode = mode;
      ["reactor", "earth", "sphere"].forEach(m => {
        document.getElementById("btn-" + m).classList.toggle("active", m === mode);
      });
      buildModel(mode);
    }

    async function enableMicReact() {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        const ctx = new (window.AudioContext || window.webkitAudioContext)();
        const src = ctx.createMediaStreamSource(stream);
        analyser = ctx.createAnalyser();
        analyser.fftSize = 64;
        src.connect(analyser);
        freqData = new Uint8Array(analyser.frequencyBinCount);
        document.getElementById("btn-mic").classList.add("active");
      } catch (e) {}
    }

    canvas.addEventListener("mousedown", e => { isDragging = true; prevX = e.clientX; prevY = e.clientY; });
    window.addEventListener("mouseup", () => { isDragging = false; });
    window.addEventListener("mousemove", e => {
      if (!isDragging) return;
      group.rotation.y += (e.clientX - prevX) * 0.008;
      group.rotation.x += (e.clientY - prevY) * 0.008;
      prevX = e.clientX; prevY = e.clientY;
    });
    canvas.addEventListener("wheel", e => {
      camera.position.z = Math.max(3, Math.min(12, camera.position.z + e.deltaY * 0.005));
    });

    function animate() {
      requestAnimationFrame(animate);
      if (!isDragging) {
        group.rotation.y += 0.005;
        if (holoMode === "reactor" && group.children[1]) {
          group.children[1].rotation.z -= 0.015;
          group.children[2].rotation.x += 0.012;
        }
      }
      if (analyser && freqData) {
        analyser.getByteFrequencyData(freqData);
        const avg = freqData.reduce((a, b) => a + b, 0) / freqData.length;
        const scale = 1 + (avg / 255) * 0.45;
        group.scale.set(scale, scale, scale);
      }
      renderer.render(scene, camera);
    }

    function updateWorldClocks() {
      const now = new Date();
      const la = now.toLocaleTimeString("en-US", { timeZone: "America/Los_Angeles", hour: "2-digit", minute: "2-digit" });
      const ny = now.toLocaleTimeString("en-US", { timeZone: "America/New_York", hour: "2-digit", minute: "2-digit" });
      const lon = now.toLocaleTimeString("en-GB", { timeZone: "Europe/London", hour: "2-digit", minute: "2-digit" });
      document.getElementById("world-clocks").textContent = `MALIBU/LA: ${la} | NEW YORK: ${ny} | LONDON: ${lon}`;
    }

    window.addEventListener("resize", () => {
      camera.aspect = window.innerWidth / (window.innerHeight - 56);
      camera.updateProjectionMatrix();
      renderer.setSize(window.innerWidth, window.innerHeight - 56);
    });

    buildModel("reactor");
    animate();
    updateWorldClocks();
    setInterval(updateWorldClocks, 15000);
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/vault/notes")
async def list_vault_notes():
    return {"ok": True, "notes": _load_json_list(VAULT_NOTES_PATH)}

@app.post("/vault/notes")
async def create_vault_note(payload: dict):
    import uuid, datetime
    title = str(payload.get("title", "")).strip() or "Untitled Dossier"
    body = str(payload.get("body", "")).strip()
    tag = str(payload.get("tag", "NOTE")).strip().upper()
    image_data = str(payload.get("image_data", "")).strip()
    if not body:
        return {"ok": False, "error": "Note content cannot be empty."}
    notes = _load_json_list(VAULT_NOTES_PATH)
    note_id = uuid.uuid4().hex[:10]
    entry = {
        "id": note_id,
        "title": title,
        "tag": tag,
        "body": body,
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    if image_data.startswith("data:image/"):
        entry["image_data"] = image_data
    notes.insert(0, entry)
    _save_json_list(VAULT_NOTES_PATH, notes)
    return {"ok": True, "id": note_id}

@app.post("/vault/research")
async def vault_research(payload: dict):
    import datetime, uuid
    topic = str(payload.get("topic", "")).strip()
    if not topic:
        return {"ok": False, "error": "Please provide a research topic."}
    try:
        prompt = (
            "You are Vision, the AI assistant for Jarvis, compiling a crisp, high-signal intelligence dossier for Tony Jarvis. "
            "Write a structured research summary on the topic below with: Executive Overview, Key Facts, and Practical Takeaways.\n\n"
            f"TOPIC: {topic}"
        )
        resp = jarvis.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
        summary = (resp.text or "").strip()
        notes = _load_json_list(VAULT_NOTES_PATH)
        note_id = uuid.uuid4().hex[:10]
        notes.insert(0, {
            "id": note_id,
            "title": topic[:60],
            "tag": "DOSSIER",
            "body": summary,
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        _save_json_list(VAULT_NOTES_PATH, notes)
        return {"ok": True, "id": note_id, "summary": summary}
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

@app.delete("/vault/notes/{note_id}")
async def delete_vault_note(note_id: str):
    notes = [n for n in _load_json_list(VAULT_NOTES_PATH) if n.get("id") != note_id]
    _save_json_list(VAULT_NOTES_PATH, notes)
    return {"ok": True}

@app.post("/workbench/run-python")
async def workbench_run_python(payload: dict):
    import subprocess, sys, tempfile, time
    code = str(payload.get("code", ""))
    if not code.strip():
        return {"ok": False, "stdout": "", "stderr": "No Python code provided.", "exit_code": 1}

    tmp_path = None
    start_t = time.perf_counter()
    try:
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as tf:
            tf.write(code)
            tmp_path = pathlib.Path(tf.name)

        proc = subprocess.run(
            [sys.executable, "-I", str(tmp_path)],
            capture_output=True,
            text=True,
            timeout=6
        )
        elapsed_ms = round((time.perf_counter() - start_t) * 1000, 1)
        return {
            "ok": proc.returncode == 0,
            "stdout": (proc.stdout or "")[:12000],
            "stderr": (proc.stderr or "")[:12000],
            "exit_code": proc.returncode,
            "elapsed_ms": elapsed_ms
        }
    except subprocess.TimeoutExpired:
        return {"ok": False, "stdout": "", "stderr": "Execution timed out after 6.0 seconds (check for infinite loops).", "exit_code": -1}
    except Exception as exc:
        return {"ok": False, "stdout": "", "stderr": f"{type(exc).__name__}: {exc}", "exit_code": -1}
    finally:
        if tmp_path and tmp_path.exists():
            try:
                tmp_path.unlink()
            except Exception:
                pass


@app.post("/workbench/ai-assist")
async def workbench_ai_assist(payload: dict):
    import re
    action = str(payload.get("action", "debug")).strip().lower()
    lang = str(payload.get("lang", "python")).strip().lower()
    code = str(payload.get("code", "")).strip()
    output_log = str(payload.get("output", "")).strip()
    question = str(payload.get("question", "")).strip()

    if not code:
        return {"ok": False, "error": "Enter some code in the editor first."}

    goal_map = {
        "debug": "Find any syntax errors, runtime exceptions, or logic bugs in this code, explain what went wrong clearly, and provide the complete corrected code.",
        "optimize": "Refactor and optimize this code for clarity, speed, and best practices, explain your improvements, and provide the complete updated code.",
        "explain": "Walk through how this code works step-by-step in clear, concise language, and provide an annotated or clean version of the code."
    }
    directive = goal_map.get(action, goal_map["debug"])

    prompt = (
        f"You are Vision, the AI assistant for Jarvis, Tony jarvis's senior software engineering assistant. Language: {lang.upper()}.\n"
        f"TASK: {directive}\n"
        + (f"USER NOTE / QUESTION: {question}\n" if question else "")
        + (f"RECENT CONSOLE / ERROR OUTPUT:\n{output_log[:3000]}\n" if output_log else "")
        + "Return ONLY valid JSON with no markdown fences around the JSON object, using this exact schema: "
        '{"explanation": "Concise bullet-point explanation", "fixed_code": "Complete runnable code string"}\n\n'
        f"SOURCE CODE:\n{code}"
    )

    try:
        resp = jarvis.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", (resp.text or "").strip(), flags=re.IGNORECASE)
        parsed = json.loads(raw)
        return {
            "ok": True,
            "explanation": str(parsed.get("explanation", "")).strip(),
            "fixed_code": str(parsed.get("fixed_code", "")).strip()
        }
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


_WMO_WEATHER_LABELS = {
    0: "Clear Sky", 1: "Mainly Clear", 2: "Partly Cloudy", 3: "Overcast",
    45: "Fog", 48: "Depositing Rime Fog",
    51: "Light Drizzle", 53: "Moderate Drizzle", 55: "Dense Drizzle",
    61: "Slight Rain", 63: "Moderate Rain", 65: "Heavy Rain",
    71: "Slight Snow", 73: "Moderate Snow", 75: "Heavy Snow",
    80: "Rain Showers", 81: "Moderate Showers", 82: "Violent Showers",
    95: "Thunderstorm", 96: "Thunderstorm with Hail", 99: "Severe Thunderstorm"
}

@app.get("/weather/forecast")
async def weather_forecast(city: str = "", lat: float = None, lon: float = None):
    if not city:
        city = _get_active_location()["name"]
    import urllib.request, urllib.parse
    resolved_name = city.strip() or _get_active_location()["name"]
    try:
        if lat is None or lon is None:
            if resolved_name.lower() in {"ramona", "ramona, ca", "ramona, california"}:
                resolved_name = _get_active_location()["name"]
                lat, lon = 33.0417, -116.8681
            else:
                geo_url = (
                    "https://geocoding-api.open-meteo.com/v1/search?name="
                    + urllib.parse.quote(resolved_name)
                    + "&count=1&language=en&format=json"
                )
                with urllib.request.urlopen(geo_url, timeout=6) as gresp:
                    gdata = json.loads(gresp.read().decode("utf-8"))
                results = gdata.get("results") or []
                if not results:
                    return {"ok": False, "error": f"Location '{resolved_name}' not found."}
                top = results[0]
                lat = float(top["latitude"])
                lon = float(top["longitude"])
                admin = top.get("admin1") or top.get("country") or ""
                resolved_name = f"{top['name']}, {admin}".strip(", ")

        wx_url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            "&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,surface_pressure"
            "&hourly=temperature_2m,precipitation_probability,weather_code"
            "&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max"
            "&temperature_unit=fahrenheit&wind_speed_unit=mph&timezone=auto&forecast_days=7"
        )
        with urllib.request.urlopen(wx_url, timeout=8) as wresp:
            wdata = json.loads(wresp.read().decode("utf-8"))

        cur = wdata.get("current") or {}
        hourly = wdata.get("hourly") or {}
        daily = wdata.get("daily") or {}
        wcode = int(cur.get("weather_code", 0))

        # Slice next 18 hours starting near current timestamp
        cur_time = str(cur.get("time", ""))[:13]
        h_times = hourly.get("time") or []
        start_idx = 0
        for idx, t_str in enumerate(h_times):
            if t_str[:13] >= cur_time:
                start_idx = idx
                break

        hourly_slice = []
        for idx in range(start_idx, min(start_idx + 18, len(h_times))):
            hourly_slice.append({
                "time": h_times[idx][-5:],
                "temp": round(float((hourly.get("temperature_2m") or [0])[idx])),
                "precip": int((hourly.get("precipitation_probability") or [0])[idx] or 0),
                "condition": _WMO_WEATHER_LABELS.get(int((hourly.get("weather_code") or [0])[idx] or 0), "Clear")
            })

        daily_list = []
        d_times = daily.get("time") or []
        for idx in range(len(d_times)):
            d_code = int((daily.get("weather_code") or [0])[idx] or 0)
            daily_list.append({
                "date": d_times[idx],
                "high": round(float((daily.get("temperature_2m_max") or [0])[idx])),
                "low": round(float((daily.get("temperature_2m_min") or [0])[idx])),
                "precip": int((daily.get("precipitation_probability_max") or [0])[idx] or 0),
                "condition": _WMO_WEATHER_LABELS.get(d_code, "Clear")
            })

        return {
            "ok": True,
            "location": resolved_name,
            "lat": round(lat, 3),
            "lon": round(lon, 3),
            "current": {
                "temp": round(float(cur.get("temperature_2m", 0))),
                "feels_like": round(float(cur.get("apparent_temperature", 0))),
                "humidity": int(cur.get("relative_humidity_2m", 0)),
                "wind_mph": round(float(cur.get("wind_speed_10m", 0)), 1),
                "pressure_hpa": round(float(cur.get("surface_pressure", 0))),
                "condition": _WMO_WEATHER_LABELS.get(wcode, "Clear Sky")
            },
            "hourly": hourly_slice,
            "daily": daily_list
        }
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


UPGRADE_HISTORY_PATH = pathlib.Path(__file__).with_name("upgrade_history.json")
UPGRADE_AUTH_PATH = pathlib.Path(__file__).with_name("upgrade_auth.json")
_DEFAULT_UPGRADE_PASS = "password"

def _hash_upgrade_pass(raw_pass: str) -> str:
    import hashlib
    return hashlib.sha256(("Jarvis_salt::" + raw_pass.strip()).encode("utf-8")).hexdigest()

def _get_stored_upgrade_hash() -> str:
    if UPGRADE_AUTH_PATH.exists():
        try:
            data = json.loads(UPGRADE_AUTH_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict) and data.get("hash"):
                return str(data["hash"])
        except Exception:
            pass
    default_hash = _hash_upgrade_pass(_DEFAULT_UPGRADE_PASS)
    UPGRADE_AUTH_PATH.write_text(json.dumps({"hash": default_hash}, indent=2), encoding="utf-8")
    return default_hash

def _verify_upgrade_request(request) -> bool:
    import hmac
    supplied = str(request.headers.get("X-Upgrade-Pin", "")).strip()
    if not supplied:
        return False
    return hmac.compare_digest(_hash_upgrade_pass(supplied), _get_stored_upgrade_hash())

@app.post("/upgrade/auth")
async def upgrade_auth(payload: dict):
    import hmac
    pin = str(payload.get("password", "")).strip()
    if not pin:
        return {"ok": False, "error": "Password required."}
    if hmac.compare_digest(_hash_upgrade_pass(pin), _get_stored_upgrade_hash()):
        return {"ok": True}
    return {"ok": False, "error": "Access denied: invalid security clearance."}

@app.post("/upgrade/change-password")
async def upgrade_change_password(request, payload: dict):
    if not _verify_upgrade_request(request):
        return {"ok": False, "error": "Unauthorized."}
    new_pin = str(payload.get("new_password", "")).strip()
    if len(new_pin) < 4:
        return {"ok": False, "error": "New password must be at least 4 characters."}
    UPGRADE_AUTH_PATH.write_text(json.dumps({"hash": _hash_upgrade_pass(new_pin)}, indent=2), encoding="utf-8")
    return {"ok": True}

@app.get("/upgrade/status")
async def upgrade_status(request):
    if not _verify_upgrade_request(request):
        return {"ok": False, "locked": True, "error": "Clearance required."}
    target = pathlib.Path(__file__)
    backup = target.with_suffix(".py.bak")
    lines = target.read_text(encoding="utf-8", errors="replace").splitlines()
    history = _load_json_list(UPGRADE_HISTORY_PATH)
    return {
        "ok": True,
        "file_name": target.name,
        "line_count": len(lines),
        "size_kb": round(target.stat().st_size / 1024, 1),
        "has_backup": backup.exists(),
        "history": history[:15]
    }

@app.post("/upgrade/propose")
async def upgrade_propose(request, payload: dict):
    if not _verify_upgrade_request(request):
        return {"ok": False, "error": "Unauthorized."}
    import re
    request_text = str(payload.get("request", "")).strip()
    if not request_text:
        return {"ok": False, "error": "Describe the upgrade you want jarvis to architect."}

    target = pathlib.Path(__file__)
    source_code = target.read_text(encoding="utf-8", errors="replace")

    # Provide architecture context (routes, middleware, and tail of file) so Gemini generates clean, exact anchors
    route_lines = [
        f"L{idx+1}: {line.strip()}"
        for idx, line in enumerate(source_code.splitlines())
        if line.strip().startswith(("@app.", "def ", "async def ", "_jarvis_SHARED_NAV_ROUTES"))
    ]
    tail_snippet = "\n".join(source_code.splitlines()[-120:])

    prompt = (
        "You are Vision, the AI assistant for Jarvis, self-architecting an upgrade to your own FastAPI application (jarvis_website.py).\n"
        f"UPGRADE REQUEST: {request_text}\n\n"
        "ARCHITECTURE OUTLINE (Line numbers & endpoints):\n"
        + "\n".join(route_lines[:90])
        + "\n\nTAIL OF Jarvis_website.py (last 120 lines):\n"
        + tail_snippet
        + "\n\nReturn ONLY valid JSON with no markdown fences around the JSON object, using this exact schema:\n"
        '{"title": "Short upgrade title", "summary": "2-3 sentence explanation of what will change", '
        '"target_snippet": "EXACT verbatim multi-line snippet currently in Jarvis_website.py to replace (must be unique)", '
        '"replacement_snippet": "Complete valid Python replacement code including the original anchor if appending"}\n'
        "CRITICAL RULES: target_snippet MUST match verbatim characters in Jarvis_website.py. Keep changes modular, self-contained, and syntactically valid Python."
    )

    try:
        resp = jarvis.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", (resp.text or "").strip(), flags=re.IGNORECASE)
        proposal = json.loads(raw)
        target_snip = str(proposal.get("target_snippet", ""))
        repl_snip = str(proposal.get("replacement_snippet", ""))
        anchor_found = bool(target_snip) and (target_snip in source_code)
        return {
            "ok": True,
            "title": str(proposal.get("title", "System Upgrade")).strip(),
            "summary": str(proposal.get("summary", "")).strip(),
            "target_snippet": target_snip,
            "replacement_snippet": repl_snip,
            "anchor_found": anchor_found
        }
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

@app.post("/upgrade/apply")
async def upgrade_apply(request, payload: dict):
    if not _verify_upgrade_request(request):
        return {"ok": False, "error": "Unauthorized."}
    import py_compile, tempfile, datetime, uuid
    title = str(payload.get("title", "System Upgrade")).strip()
    summary = str(payload.get("summary", "")).strip()
    target_snip = str(payload.get("target_snippet", ""))
    repl_snip = str(payload.get("replacement_snippet", ""))

    target = pathlib.Path(__file__)
    backup = target.with_suffix(".py.bak")
    source_code = target.read_text(encoding="utf-8", errors="replace")

    if not target_snip or target_snip not in source_code:
        return {"ok": False, "error": "Anchor snippet not found verbatim in jarvis_website.py. Regenerate or refine the patch."}

    patched_code = source_code.replace(target_snip, repl_snip, 1)

    # Validate syntax in a temp file BEFORE touching jarvis_website.py
    tmp_check = None
    try:
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as tf:
            tf.write(patched_code)
            tmp_check = pathlib.Path(tf.name)
        py_compile.compile(str(tmp_check), doraise=True)
    except Exception as exc:
        return {"ok": False, "error": f"Syntax validation failed (aborted safely): {exc}"}
    finally:
        if tmp_check and tmp_check.exists():
            try:
                tmp_check.unlink()
            except Exception:
                pass

    # Save backup and atomically write upgraded file
    backup.write_text(source_code, encoding="utf-8")
    tmp_target = target.with_suffix(".py.tmp")
    tmp_target.write_text(patched_code, encoding="utf-8")
    tmp_target.replace(target)

    history = _load_json_list(UPGRADE_HISTORY_PATH)
    history.insert(0, {
        "id": uuid.uuid4().hex[:8],
        "title": title,
        "summary": summary,
        "applied_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    _save_json_list(UPGRADE_HISTORY_PATH, history)
    return {"ok": True}

@app.post("/upgrade/rollback")
async def upgrade_rollback(request):
    if not _verify_upgrade_request(request):
        return {"ok": False, "error": "Unauthorized."}
    import py_compile
    target = pathlib.Path(__file__)
    backup = target.with_suffix(".py.bak")
    if not backup.exists():
        return {"ok": False, "error": "No .py.bak backup snapshot available."}
    try:
        py_compile.compile(str(backup), doraise=True)
        bak_text = backup.read_text(encoding="utf-8", errors="replace")
        tmp_target = target.with_suffix(".py.tmp")
        tmp_target.write_text(bak_text, encoding="utf-8")
        tmp_target.replace(target)
        return {"ok": True}
    except Exception as exc:
        return {"ok": False, "error": f"Rollback failed: {exc}"}


@app.post("/upgrade/restart")
async def upgrade_restart(request):
    if not _verify_upgrade_request(request):
        return {"ok": False, "error": "Unauthorized."}
    import py_compile, subprocess, sys, threading, os, time
    target = pathlib.Path(__file__).resolve()
    try:
        py_compile.compile(str(target), doraise=True)
    except Exception as exc:
        return {"ok": False, "error": f"Syntax check failed (restart aborted): {exc}"}

    vbs_launcher = target.with_name("launch_jarvis_hidden.vbs")

    def _delayed_relaunch():
        time.sleep(0.75)
        try:
            if os.name == "nt" and vbs_launcher.exists():
                subprocess.Popen(
                    ["wscript.exe", str(vbs_launcher)],
                    close_fds=True,
                    creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
                )
            else:
                creation = (subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP) if os.name == "nt" else 0
                subprocess.Popen(
                    [sys.executable, str(target)],
                    cwd=str(target.parent),
                    close_fds=True,
                    creationflags=creation
                )
        finally:
            time.sleep(0.35)
            os._exit(0)

    threading.Thread(target=_delayed_relaunch, daemon=True).start()
    return {"ok": True}


@app.get("/api/location")
async def get_jarvis_location():
    return {"ok": True, "location": _get_active_location()}

@app.post("/api/location")
async def set_jarvis_location(payload: dict):
    import urllib.request, urllib.parse
    if payload.get("reset"):
        Jarvis_LOCATION_PATH.write_text(json.dumps(_DEFAULT_LOCATION, indent=2), encoding="utf-8")
        return {"ok": True, "location": _DEFAULT_LOCATION}

    query = str(payload.get("query", "")).strip()
    if not query:
        return {"ok": False, "error": "Enter a city name or zip code."}

    try:
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={urllib.parse.quote(query)}&count=1&language=en&format=json"
        with urllib.request.urlopen(geo_url, timeout=8) as resp:
            geo_data = json.loads(resp.read().decode("utf-8"))
        results = geo_data.get("results") or []
        if not results:
            return {"ok": False, "error": f"Could not locate '{query}'."}
        top = results[0]
        admin = top.get("admin1") or top.get("country") or ""
        display_name = f"{top.get('name')}, {admin}".strip(", ")
        loc_obj = {
            "name": display_name,
            "latitude": float(top["latitude"]),
            "longitude": float(top["longitude"]),
            "timezone": str(top.get("timezone") or "auto")
        }
        Jarvis_LOCATION_PATH.write_text(json.dumps(loc_obj, indent=2), encoding="utf-8")
        return {"ok": True, "location": loc_obj}
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


Jarvis_AUTOMATIONS_PATH = pathlib.Path(__file__).with_name("jarvis_automations.json")
_DEFAULT_AUTOMATIONS = [
    {
        "id": "proto_house_party",
        "name": "House Party Protocol",
        "trigger": "house party protocol",
        "steps": [
            {"type": "theme", "value": "gold"},
            {"type": "sfx", "value": "repulsor"},
            {"type": "speak", "value": "Initiating House Party Protocol. All Mark armors deployed."},
            {"type": "navigate", "value": "/tactical"}
        ]
    },
    {
        "id": "proto_deep_focus",
        "name": "Deep Focus Lockdown",
        "trigger": "deep focus lockdown",
        "steps": [
            {"type": "theme", "value": "cyan"},
            {"type": "sfx", "value": "boot"},
            {"type": "speak", "value": "Engaging deep focus parameters and initializing reactor timer."},
            {"type": "navigate", "value": "/focus"}
        ]
    },
    {
        "id": "proto_stealth_recon",
        "name": "Stealth Recon Mode",
        "trigger": "stealth recon",
        "steps": [
            {"type": "theme", "value": "crimson"},
            {"type": "sfx", "value": "lock"},
            {"type": "speak", "value": "Stealth Crimson telemetry active. Scanning atmospheric conditions."},
            {"type": "navigate", "value": "/weather"}
        ]
    }
]

def _load_automations() -> list:
    if Jarvis_AUTOMATIONS_PATH.exists():
        try:
            data = json.loads(Jarvis_AUTOMATIONS_PATH.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return data
        except Exception:
            pass
    Jarvis_AUTOMATIONS_PATH.write_text(json.dumps(_DEFAULT_AUTOMATIONS, indent=2), encoding="utf-8")
    return list(_DEFAULT_AUTOMATIONS)

@app.get("/api/automations")
async def get_jarvis_automations():
    return {"ok": True, "automations": _load_automations()}

@app.post("/api/automations")
async def save_jarvis_automations(payload: dict):
    items = payload.get("automations")
    if not isinstance(items, list):
        return {"ok": False, "error": "Invalid automations payload."}
    Jarvis_AUTOMATIONS_PATH.write_text(json.dumps(items, indent=2), encoding="utf-8")
    return {"ok": True, "automations": items}


CUSTOM_PAGES_PATH = pathlib.Path(__file__).with_name("custom_pages.json")
AUTO_FORGE_STATE_PATH = pathlib.Path(__file__).with_name("jarvis_auto_forge.json")

_AUTO_FORGE_IDEAS = [
    ("Neon Asteroid Defense", "arcade", "Playable space turret defense game where neon asteroids fall toward an Quantum Core shield and clicking/tapping fires plasma bolts with score and wave counter"),
    ("jarvis Reaction Speed Tester", "arcade", "Reflex latency benchmark game that waits a random delay before flashing cyan, measuring reaction time in milliseconds and storing best personal records"),
    ("Cipher & Morse Translator", "utility", "Real-time text-to-Morse-code and Caesar cipher encoder/decoder with Web Audio Morse beep playback"),
    ("Orbital Gravity Sandbox", "science", "Interactive 2D gravitational orbit simulator where clicking spawns planets with velocity vectors orbiting a central star"),
    ("Minimalist Habit Streak Tracker", "productivity", "Daily habit check-in tracker with streak counters, completion percentage bar, and localStorage persistence"),
    ("Holographic Pixel Art Studio", "creativity", "16x16 glowing pixel art grid editor with color swatches, fill bucket, clear button, and PNG download"),
    ("Binaural Focus Wave Generator", "productivity", "Web Audio stereo binaural beat generator with presets for Alpha 10Hz Focus, Theta 6Hz Creativity, and Delta 3Hz Rest"),
    ("Binary & Hex Bitwise Lab", "utility", "Interactive 8-bit toggle switchboard showing live decimal, binary, hexadecimal, and ASCII character conversions"),
    ("Cyber Breakout Arcade", "arcade", "Classic neon brick-breaker game with mouse/touch paddle control, power-up bricks, and high score tracking"),
    ("Markdown & JSON Quick Formatter", "utility", "Split-pane developer utility that validates and pretty-prints JSON or previews live formatted notes")
]

def _get_auto_forge_config() -> dict:
    default_cfg = {"enabled": False, "interval_minutes": 15, "last_forged": None, "total_auto_built": 0, "status": "Idle"}
    if AUTO_FORGE_STATE_PATH.exists():
        try:
            d = json.loads(AUTO_FORGE_STATE_PATH.read_text(encoding="utf-8"))
            if isinstance(d, dict):
                default_cfg.update(d)
        except Exception:
            pass
    return default_cfg

def _save_auto_forge_config(cfg: dict):
    AUTO_FORGE_STATE_PATH.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

async def _forge_single_autonomous_app() -> dict:
    import asyncio, random, re
    from google import genai
    cfg = _get_auto_forge_config()
    cfg["status"] = "Forging new app via Gemini..."
    _save_auto_forge_config(cfg)

    existing = []
    if CUSTOM_PAGES_PATH.exists():
        try:
            existing = json.loads(CUSTOM_PAGES_PATH.read_text(encoding="utf-8"))
            if not isinstance(existing, list):
                existing = []
        except Exception:
            existing = []

    existing_titles = {str(x.get("title", "")).lower() for x in existing}
    candidates = [item for item in _AUTO_FORGE_IDEAS if item[0].lower() not in existing_titles]
    if candidates:
        title, category, desc = random.choice(candidates)
    else:
        suffix = random.randint(100, 999)
        title = f"Jarvis Mini-Lab #{suffix}"
        category = "utility"
        desc = "Interactive sci-fi telemetry calculator and neon mini-tool"

    prompt = (
        f"Build a complete, single-file, self-contained HTML5 web app titled '{title}' ({desc}). "
        "Use a sleek dark sci-fi jarvis HUD aesthetic (#040914 background, #00f3ff cyan accents, rounded cards, clean typography). "
        "All CSS and JavaScript must be inline inside the single HTML document with zero external dependencies. "
        "Output ONLY raw valid HTML starting with <!DOCTYPE html> and nothing else."
    )

    try:
        api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        client = genai.Client(api_key=api_key) if api_key else genai.Client()
        resp = await client.aio.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        raw_html = (resp.text or "").strip()
        raw_html = re.sub(r"^```(?:html)?\s*", "", raw_html, flags=re.IGNORECASE)
        raw_html = re.sub(r"\s*```$", "", raw_html)
        if "<html" not in raw_html.lower():
            raise ValueError("Model returned non-HTML output")

        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        if any(x.get("slug") == slug for x in existing):
            slug = f"{slug}-{random.randint(10, 99)}"

        new_entry = {
            "slug": slug,
            "title": title,
            "prompt": desc,
            "html": raw_html,
            "auto_generated": True,
            "created_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        existing.insert(0, new_entry)
        CUSTOM_PAGES_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")

        cfg["last_forged"] = title
        cfg["total_auto_built"] = int(cfg.get("total_auto_built", 0)) + 1
        cfg["status"] = f"Published '{title}'"
        _save_auto_forge_config(cfg)
        return {"ok": True, "app": {"slug": slug, "title": title}, "config": cfg}
    except Exception as exc:
        cfg["status"] = f"Standby ({str(exc)[:60]})"
        _save_auto_forge_config(cfg)
        return {"ok": False, "error": str(exc), "config": cfg}

async def _autonomous_app_forge_loop():
    import asyncio
    await asyncio.sleep(12)
    while True:
        cfg = _get_auto_forge_config()
        if cfg.get("enabled", True):
            await _forge_single_autonomous_app()
        wait_mins = max(2, int(cfg.get("interval_minutes", 15)))
        await asyncio.sleep(wait_mins * 60)

@app.on_event("startup")
async def _start_autonomous_app_forge():
    import asyncio
    asyncio.create_task(_autonomous_app_forge_loop())

@app.get("/api/auto-forge")
async def get_auto_forge_status():
    return {"ok": True, "config": _get_auto_forge_config()}

@app.post("/api/auto-forge/toggle")
async def toggle_auto_forge(payload: dict):
    cfg = _get_auto_forge_config()
    if "enabled" in payload:
        cfg["enabled"] = bool(payload["enabled"])
    if "interval_minutes" in payload:
        cfg["interval_minutes"] = max(2, min(120, int(payload["interval_minutes"])))
    cfg["status"] = "Active & Monitoring" if cfg["enabled"] else "Paused"
    _save_auto_forge_config(cfg)
    return {"ok": True, "config": cfg}

@app.post("/api/auto-forge/now")
async def trigger_auto_forge_now():
    return await _forge_single_autonomous_app()


def _slugify_app(text: str) -> str:
    import re
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:42] or "jarvis-app"

@app.get("/api/custom-pages")
async def list_custom_pages():
    pages = _load_json_list(CUSTOM_PAGES_PATH)
    return {"ok": True, "pages": pages}

@app.post("/api/custom-pages/generate")
async def generate_custom_page_ai(payload: dict):
    import re
    idea = str(payload.get("prompt", "")).strip()
    existing_code = str(payload.get("existing_code", "")).strip()
    if not idea:
        return {"ok": False, "error": "Describe what kind of page or app you want jarvis to build."}

    prompt = (
        "You are Vision, the AI assistant for Jarvis, building a complete, self-contained single-file HTML5/CSS/JS web application.\n"
        f"USER REQUEST: {idea}\n"
        + (f"CURRENT CODE TO REFINE OR EXTEND:\n{existing_code[:8000]}\n" if existing_code else "")
        + "DESIGN REQUIREMENTS:\n"
        "- Output a complete <!DOCTYPE html> document with embedded <style> and <script> (no external broken links).\n"
        "- Make it genuinely interactive, responsive, and polished (dark sleek jarvis HUD aesthetic unless user specifies another theme).\n"
        "Return ONLY valid JSON with no markdown fences around the JSON object, using this exact schema:\n"
        '{"title": "Short App Name", "tagline": "One-line App Store subtitle", "category": "PRODUCTIVITY|GAMES|TOOLS|AI", "icon": "2-letter monogram e.g. AR", "html": "<!DOCTYPE html>...complete code..."}'
    )

    try:
        resp = jarvis.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", (resp.text or "").strip(), flags=re.IGNORECASE)
        parsed = json.loads(raw)
        html_code = str(parsed.get("html", "")).strip()
        if not html_code:
            return {"ok": False, "error": "AI returned empty HTML output."}
        return {
            "ok": True,
            "title": str(parsed.get("title", "Custom jarvis App")).strip(),
            "tagline": str(parsed.get("tagline", "Built in jarvis Page Forge")).strip(),
            "category": str(parsed.get("category", "TOOLS")).strip().upper(),
            "icon": str(parsed.get("icon", "JS")).strip()[:3].upper() or "JS",
            "html": html_code
        }
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

@app.post("/api/custom-pages/save")
async def save_custom_page(payload: dict):
    import uuid, datetime
    page_id = str(payload.get("id", "")).strip()
    title = str(payload.get("title", "")).strip() or "Untitled jarvis App"
    tagline = str(payload.get("tagline", "")).strip() or "Custom jarvis Module"
    category = str(payload.get("category", "TOOLS")).strip().upper() or "TOOLS"
    author = str(payload.get("author", "Jarvis Creator")).strip() or "Jarvis Creator"
    icon = str(payload.get("icon", "")).strip()[:3].upper() or title[:2].upper()
    html_code = str(payload.get("html", "")).strip()
    published = bool(payload.get("published", False))

    if not html_code:
        return {"ok": False, "error": "HTML code cannot be empty."}

    pages = _load_json_list(CUSTOM_PAGES_PATH)
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    existing = next((item for item in pages if item.get("id") == page_id), None) if page_id else None
    if existing:
        existing["title"] = title
        existing["tagline"] = tagline
        existing["category"] = category
        existing["author"] = author
        existing["icon"] = icon
        existing["html"] = html_code
        existing["published"] = published
        existing["updated_at"] = now_str
        saved_item = existing
    else:
        base_slug = _slugify_app(title)
        used_slugs = {item.get("slug") for item in pages}
        slug = base_slug if base_slug not in used_slugs else f"{base_slug}-{uuid.uuid4().hex[:4]}"
        saved_item = {
            "id": uuid.uuid4().hex[:10],
            "slug": slug,
            "title": title,
            "tagline": tagline,
            "category": category,
            "author": author,
            "icon": icon,
            "html": html_code,
            "published": published,
            "downloads": 0,
            "created_at": now_str,
            "updated_at": now_str
        }
        pages.insert(0, saved_item)

    _save_json_list(CUSTOM_PAGES_PATH, pages)
    return {"ok": True, "page": saved_item}

@app.post("/api/custom-pages/toggle-publish/{page_id}")
async def toggle_publish_custom_page(page_id: str, payload: dict = None):
    pages = _load_json_list(CUSTOM_PAGES_PATH)
    target = next((item for item in pages if item.get("id") == page_id), None)
    if not target:
        return {"ok": False, "error": "Page not found."}
    if payload and "published" in payload:
        target["published"] = bool(payload["published"])
    else:
        target["published"] = not bool(target.get("published"))
    _save_json_list(CUSTOM_PAGES_PATH, pages)
    return {"ok": True, "published": target["published"]}

@app.delete("/api/custom-pages/{page_id}")
async def delete_custom_page(page_id: str):
    pages = _load_json_list(CUSTOM_PAGES_PATH)
    filtered = [item for item in pages if item.get("id") != page_id]
    _save_json_list(CUSTOM_PAGES_PATH, filtered)
    return {"ok": True}

@app.get("/apps/{slug}")
async def serve_custom_app(slug: str):
    from fastapi.responses import HTMLResponse
    pages = _load_json_list(CUSTOM_PAGES_PATH)
    item = next((p_item for p_item in pages if p_item.get("slug") == slug or p_item.get("id") == slug), None)
    if not item:
        return HTMLResponse("<h2>404 // Custom jarvis App Not Found</h2>", status_code=404)
    return HTMLResponse(item.get("html", ""))

@app.get("/store/download/{slug}")
async def download_single_app(slug: str):
    from fastapi.responses import Response
    pages = _load_json_list(CUSTOM_PAGES_PATH)
    item = next((p_item for p_item in pages if p_item.get("slug") == slug or p_item.get("id") == slug), None)
    if not item:
        return Response("App not found", status_code=404)
    item["downloads"] = int(item.get("downloads", 0)) + 1
    _save_json_list(CUSTOM_PAGES_PATH, pages)
    fname = f"{item.get('slug', 'jarvis-app')}.html"
    return Response(
        content=item.get("html", ""),
        media_type="text/html; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{fname}"'}
    )

@app.get("/store/download-suite")
async def download_full_Jarvis_suite():
    import io, zipfile
    from fastapi.responses import Response
    base_dir = pathlib.Path(__file__).resolve().parent
    pages = _load_json_list(CUSTOM_PAGES_PATH)

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        # Include core Jarvis_website.py and launch script if present
        for core_name in ("Jarvis_website.py", "launch_Jarvis_hidden.vbs", "custom_pages.json"):
            fpath = base_dir / core_name
            if fpath.exists():
                zf.write(fpath, arcname=f"JARVIS_OS/{core_name}")

        # Export every built & published custom page as standalone HTML inside JARVIS_OS/pages/
        index_links = []
        for item in pages:
            slug = item.get("slug", "app")
            title = item.get("title", slug)
            zf.writestr(f"JARVIS_OS/pages/{slug}.html", item.get("html", ""))
            badge = "PUBLISHED" if item.get("published") else "DRAFT"
            index_links.append(f'<li><a href="pages/{slug}.html">{title}</a> ({badge})</li>')

        launcher_html = (
            "<!DOCTYPE html><html><head><meta charset='utf-8'><title>jarvis Offline Suite</title>"
            "<style>body{background:#040914;color:#e2f1ff;font-family:system-ui,sans-serif;padding:32px;}"
            "a{color:#00f3ff;}li{margin:8px 0;}</style><style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head><body>"
            "<h1>jarvis Downloaded Pages & App Suite</h1>"
            "<p>Run <code>python Jarvis_website.py</code> to launch the full 13-page FastAPI server on port 8090, or open any standalone page below:</p>"
            f"<ul>{''.join(index_links) or '<li>No custom pages created yet.</li>'}</ul></html>"
        )
        zf.writestr("JARVIS_OS/index.html", launcher_html)

    return Response(
        content=buf.getvalue(),
        media_type="application/zip",
        headers={"Content-Disposition": 'attachment; filename="JARVIS_OS_Full_Suite.zip"'}
    )


@app.get("/automations")
async def jarvis_automations_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // AUTOMATIONS &amp; PROTOCOL BUILDER</title>
  <style>
    :root { --bg:#040914; --panel:rgba(10,22,42,0.94); --border:rgba(0,243,255,0.28); --cyan:#00f3ff; --amber:#ffae00; --red:#ef4444; --text:#e2f1ff; --muted:#7aa2c4; }
    * { box-sizing:border-box; margin:0; padding:0; }
    body { font-family:"Segoe UI",system-ui,sans-serif; background:radial-gradient(circle at 50% 8%,#0b1f3a 0%,var(--bg) 72%); color:var(--text); min-height:100vh; }
    .wrap { max-width:1180px; margin:0 auto; padding:24px 18px 52px; display:flex; flex-direction:column; gap:20px; }
    .card { background:var(--panel); border:1px solid var(--border); border-radius:16px; padding:20px 22px; box-shadow:0 10px 30px rgba(0,0,0,0.45); display:flex; flex-direction:column; gap:14px; }
    .grid-main { display:grid; grid-template-columns:1.1fr 0.9fr; gap:20px; }
    @media (max-width: 880px) { .grid-main { grid-template-columns:1fr; } }
    h2 { font-size:0.78rem; letter-spacing:1.8px; text-transform:uppercase; color:var(--muted); }
    input, select { background:#020711; border:1px solid var(--border); border-radius:8px; padding:9px 12px; color:var(--text); font-size:0.86rem; outline:none; }
    .btn { background:rgba(0,243,255,0.12); border:1px solid var(--border); color:var(--cyan); padding:8px 14px; border-radius:8px; font-weight:700; font-size:0.82rem; cursor:pointer; }
    .btn:hover { background:rgba(0,243,255,0.24); }
    .btn-run { background:var(--cyan); color:#03101f; border-color:var(--cyan); }
    .btn-red { background:rgba(239,68,68,0.14); border-color:rgba(239,68,68,0.45); color:#fca5a5; }
    .step-row { display:flex; gap:8px; align-items:center; background:rgba(3,10,22,0.85); border:1px solid var(--border); padding:8px 10px; border-radius:10px; }
    .proto-card { background:rgba(3,10,22,0.88); border:1px solid var(--border); border-radius:14px; padding:15px; display:flex; flex-direction:column; gap:10px; }
    .badge { display:inline-block; background:rgba(0,243,255,0.1); border:1px solid var(--border); color:var(--cyan); padding:2px 8px; border-radius:999px; font-size:0.72rem; margin-right:5px; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <div class="card" style="flex-direction:row; flex-wrap:wrap; justify-content:space-between; align-items:center;">
      <div>
        <div style="font-size:0.74rem; letter-spacing:2px; color:var(--cyan); font-weight:700;">jarvis AUTOMATION ENGINE // MULTI-STEP MACROS</div>
        <h1 style="font-size:1.55rem; margin-top:4px;">Voice Macros &amp; Protocol Builder</h1>
      </div>
      <div style="font-size:0.82rem; color:var(--muted);">Say any saved trigger phrase on <b>/</b> or click <b>Execute</b> below.</div>
    </div>

    <div class="grid-main">
      <!-- Left: Saved Protocols -->
      <div class="card">
        <h2>Active Saved Protocols</h2>
        <div id="proto-list" style="display:flex; flex-direction:column; gap:12px;"></div>
      </div>

      <!-- Right: Create New Protocol -->
      <div class="card">
        <h2>Forge New Multi-Step Protocol</h2>
        <input id="p-name" placeholder="Protocol Name (e.g., Night Workshop Mode)" />
        <input id="p-trigger" placeholder="Voice Trigger Phrase (e.g., night workshop)" />

        <div style="font-size:0.78rem; color:var(--muted);">Action Sequence:</div>
        <div id="draft-steps" style="display:flex; flex-direction:column; gap:8px;"></div>

        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn" onclick="addStep('theme')">+ Theme</button>
          <button class="btn" onclick="addStep('sfx')">+ HUD SFX</button>
          <button class="btn" onclick="addStep('location')">+ Location</button>
          <button class="btn" onclick="addStep('speak')">+ Voice Line</button>
          <button class="btn" onclick="addStep('navigate')">+ Open Page</button>
        </div>

        <button class="btn btn-run" style="margin-top:6px;" onclick="saveProtocol()">Save Protocol to jarvis OS</button>
      </div>
    </div>
  </div>

  <script>
    let automations = [];
    let draftSteps = [
      { type: "theme", value: "gold" },
      { type: "speak", value: "Custom protocol engaged." }
    ];

    function esc(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    function addStep(type) {
      const defaults = { theme: "cyan", sfx: "boot", location: "Ramona, CA", speak: "Executing sequence.", navigate: "/tactical" };
      draftSteps.push({ type, value: defaults[type] || "" });
      renderDraftSteps();
    }

    function removeDraftStep(idx) {
      draftSteps.splice(idx, 1);
      renderDraftSteps();
    }

    function renderDraftSteps() {
      const box = document.getElementById("draft-steps");
      box.innerHTML = draftSteps.map((st, i) => {
        let control = "";
        if (st.type === "theme") {
          control = `<select style="flex:1;" onchange="draftSteps[${i}].value=this.value">
            <option value="cyan" ${st.value==='cyan'?'selected':''}>Standard Cyan</option>
            <option value="crimson" ${st.value==='crimson'?'selected':''}>Stealth Crimson</option>
            <option value="gold" ${st.value==='gold'?'selected':''}>Overdrive Gold</option>
          </select>`;
        } else if (st.type === "sfx") {
          control = `<select style="flex:1;" onchange="draftSteps[${i}].value=this.value">
            <option value="boot" ${st.value==='boot'?'selected':''}>HUD Boot Chime</option>
            <option value="lock" ${st.value==='lock'?'selected':''}>Target Lock</option>
            <option value="repulsor" ${st.value==='repulsor'?'selected':''}>Repulsor Charge</option>
            <option value="alert" ${st.value==='alert'?'selected':''}>Red Alert Klaxon</option>
          </select>`;
        } else if (st.type === "navigate") {
          control = `<select style="flex:1;" onchange="draftSteps[${i}].value=this.value">
            <option value="/" ${st.value==='/'?'selected':''}>Main HUD (/)</option>
            <option value="/tactical" ${st.value==='/tactical'?'selected':''}>Tactical Map (/tactical)</option>
            <option value="/media" ${st.value==='/media'?'selected':''}>Media Deck (/media)</option>
            <option value="/focus" ${st.value==='/focus'?'selected':''}>Arc Focus (/focus)</option>
            <option value="/hoops" ${st.value==='/hoops'?'selected':''}>Hoops Random (/hoops)</option>
            <option value="/weather" ${st.value==='/weather'?'selected':''}>Weather (/weather)</option>
            <option value="/settings" ${st.value==='/settings'?'selected':''}>Settings (/settings)</option>
          </select>`;
        } else {
          control = `<input style="flex:1;" value="${esc(st.value)}" oninput="draftSteps[${i}].value=this.value" placeholder="${st.type==='location'?'City name...':'Spoken phrase...'}" />`;
        }
        return `<div class="step-row">
          <span style="font-size:0.74rem; font-weight:700; color:var(--cyan); min-width:74px; text-transform:uppercase;">${i+1}. ${st.type}</span>
          ${control}
          <button class="btn btn-red" style="padding:4px 9px;" onclick="removeDraftStep(${i})">?</button>
        </div>`;
      }).join("");
    }

    async function loadAutomations() {
      const res = await fetch("/api/automations");
      const d = await res.json();
      if (d.ok) { try { localStorage.setItem('vc_user_gemini_key', val); } catch(e){} 
        automations = d.automations || [];
        renderAutomations();
      }
    }

    function renderAutomations() {
      const list = document.getElementById("proto-list");
      list.innerHTML = automations.map((m, idx) => `
        <div class="proto-card">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
            <div>
              <div style="font-weight:700; font-size:1.05rem;">${esc(m.name)}</div>
              <div style="font-size:0.78rem; color:var(--amber);">Voice Trigger: "${esc(m.trigger)}"</div>
            </div>
            <div style="display:flex; gap:8px;">
              <button class="btn btn-run" onclick="triggerIndex(${idx})">Execute</button>
              <button class="btn btn-red" onclick="deleteIndex(${idx})">Delete</button>
            </div>
          </div>
          <div>
            ${(m.steps || []).map(s => `<span class="badge">${esc(s.type)}: ${esc(s.value)}</span>`).join("")}
          </div>
        </div>
      `).join("");
    }

    function triggerIndex(idx) {
      if (window.runJarvisAutomation && automations[idx]) {
        window.runJarvisAutomation(automations[idx]);
      }
    }

    async function deleteIndex(idx) {
      automations.splice(idx, 1);
      await fetch("/api/automations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ automations })
      });
      renderAutomations();
    }

    async function saveProtocol() {
      const name = document.getElementById("p-name").value.trim();
      const trigger = document.getElementById("p-trigger").value.trim().toLowerCase();
      if (!name || !trigger || !draftSteps.length) {
        alert("Enter a protocol name, voice trigger phrase, and at least one step.");
        return;
      }
      automations.unshift({
        id: "proto_" + Date.now(),
        name,
        trigger,
        steps: JSON.parse(JSON.stringify(draftSteps))
      });
      await fetch("/api/automations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ automations })
      });
      document.getElementById("p-name").value = "";
      document.getElementById("p-trigger").value = "";
      renderAutomations();
    }

    renderDraftSteps();
    loadAutomations();
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/hoops")
async def jarvis_hoops_random_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // jarvis HOOPS RANDOM</title>
  <style>
    :root { --bg:#040914; --panel:rgba(10,22,42,0.94); --border:rgba(0,243,255,0.28); --cyan:#00f3ff; --amber:#ffae00; --text:#e2f1ff; --muted:#7aa2c4; }
    * { box-sizing:border-box; margin:0; padding:0; }
    body { font-family:"Segoe UI",system-ui,sans-serif; background:radial-gradient(circle at 50% 10%,#0b1f3a 0%,var(--bg) 72%); color:var(--text); min-height:100vh; }
    .wrap { max-width:980px; margin:0 auto; padding:22px 16px 40px; display:flex; flex-direction:column; gap:16px; }
    .hud { background:var(--panel); border:1px solid var(--border); border-radius:16px; padding:16px 20px; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; }
    .btn { background:rgba(0,243,255,0.12); border:1px solid var(--border); color:var(--cyan); padding:8px 14px; border-radius:8px; font-weight:700; cursor:pointer; }
    .btn:hover { background:rgba(0,243,255,0.24); }
    canvas { width:100%; max-width:940px; height:470px; background:linear-gradient(180deg,#061326 0%,#0b2240 78%,#1e293b 78%,#0f172a 100%); border:1px solid var(--border); border-radius:16px; display:block; margin:0 auto; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <div class="hud">
      <div>
        <div style="font-size:0.72rem; letter-spacing:2px; color:var(--cyan); font-weight:700;">jarvis ARCADE // CHAOS PHYSICS</div>
        <h1 style="font-size:1.45rem;">jarvis Hoops Random</h1>
      </div>
      <div style="display:flex; gap:18px; align-items:center; font-size:1.35rem; font-weight:800;">
        <span style="color:var(--cyan);">jarvis: <span id="s1">0</span></span>
        <span style="color:var(--muted); font-size:0.9rem;">VS</span>
        <span style="color:var(--amber);">jarvis: <span id="s2">0</span></span>
      </div>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button class="btn" id="mode-btn" onclick="toggleMode()">Mode: 1P vs AI</button>
        <button class="btn" onclick="resetMatch()">New Match</button>
      </div>
    </div>

    <div class="hud" style="padding:10px 18px; justify-content:space-between;">
      <span id="mutator-banner" style="color:var(--amber); font-weight:700; letter-spacing:1px;">ROUND MUTATOR: STANDARD COURT</span>
      <span style="font-size:0.8rem; color:var(--muted);">Controls: <b>W / Space</b> (Left Jump &amp; Shoot) &bull; <b>Up Arrow</b> (Right Player in 2P)</span>
    </div>

    <canvas id="court" width="940" height="470"></canvas>
  </div>

  <script>
    const c = document.getElementById("court");
    const ctx = c.getContext("2d");
    let twoPlayer = false;
    let score1 = 0, score2 = 0;

    const MUTATORS = [
      { name: "STANDARD COURT", grav: 0.48, ballR: 16, hoopW: 64, bounce: 0.78, jump: -12.5 },
      { name: "LUNAR LOW GRAVITY", grav: 0.22, ballR: 16, hoopW: 68, bounce: 0.86, jump: -10.2 },
      { name: "GIANT METEOR BALL", grav: 0.52, ballR: 28, hoopW: 78, bounce: 0.82, jump: -13.0 },
      { name: "SUPER TURBO BOUNCE", grav: 0.55, ballR: 15, hoopW: 64, bounce: 0.96, jump: -14.0 },
      { name: "SNIPER MICRO HOOPS", grav: 0.45, ballR: 13, hoopW: 48, bounce: 0.76, jump: -12.5 }
    ];
    let curMut = MUTATORS[0];

    const floorY = 368;
    const p1 = { x: 240, y: floorY, vy: 0, tilt: 0, tiltDir: 1, color: "#00f3ff" };
    const p2 = { x: 700, y: floorY, vy: 0, tilt: 0, tiltDir: -1, color: "#ffae00" };
    const ball = { x: 470, y: 140, vx: 0, vy: 0, holder: null };

    function toggleMode() {
      twoPlayer = !twoPlayer;
      document.getElementById("mode-btn").textContent = twoPlayer ? "Mode: 2P Local" : "Mode: 1P vs AI";
      resetMatch();
    }

    function resetMatch() {
      score1 = 0; score2 = 0;
      document.getElementById("s1").textContent = "0";
      document.getElementById("s2").textContent = "0";
      curMut = MUTATORS[0];
      resetRound();
    }

    function resetRound() {
      document.getElementById("mutator-banner").textContent = "ROUND MUTATOR: " + curMut.name;
      p1.x = 240; p1.y = floorY; p1.vy = 0;
      p2.x = 700; p2.y = floorY; p2.vy = 0;
      ball.x = 470; ball.y = 120; ball.vx = (Math.random() - 0.5) * 3; ball.vy = 0; ball.holder = null;
    }

    function jumpPlayer(p, dirToHoop) {
      if (p.y >= floorY - 2) {
        p.vy = curMut.jump;
        p.x += dirToHoop * 26;
      }
      if (ball.holder === p) {
        ball.holder = null;
        ball.vx = dirToHoop * (8.5 + Math.random() * 2.5);
        ball.vy = curMut.jump * 0.95;
      }
    }

    window.addEventListener("keydown", (e) => {
      if (e.code === "KeyW" || e.code === "Space") { e.preventDefault(); jumpPlayer(p1, 1); }
      if (e.code === "ArrowUp" && twoPlayer) { e.preventDefault(); jumpPlayer(p2, -1); }
    });
    c.addEventListener("pointerdown", () => jumpPlayer(p1, 1));

    function update() {
      [p1, p2].forEach((p, idx) => {
        p.vy += curMut.grav;
        p.y += p.vy;
        if (p.y > floorY) { p.y = floorY; p.vy = 0; }
        p.x = Math.max(95, Math.min(845, p.x));
        p.tilt = Math.sin(Date.now() * 0.008 + idx) * 0.24;
      });

      if (!twoPlayer) {
        const targetX = ball.holder === p2 ? 560 : Math.max(490, Math.min(810, ball.x + 25));
        p2.x += (targetX - p2.x) * 0.04;
        if (ball.holder === p2 && Math.random() < 0.045) jumpPlayer(p2, -1);
        else if (!ball.holder && Math.abs(ball.x - p2.x) < 75 && ball.y < floorY - 30 && Math.random() < 0.05) jumpPlayer(p2, -1);
      }

      if (ball.holder) {
        ball.x = ball.holder.x + (ball.holder === p1 ? 22 : -22);
        ball.y = ball.holder.y - 46;
        ball.vx = 0; ball.vy = 0;
      } else {
        ball.vy += curMut.grav * 0.85;
        ball.x += ball.vx;
        ball.y += ball.vy;

        if (ball.y + curMut.ballR > floorY) {
          ball.y = floorY - curMut.ballR;
          ball.vy = -ball.vy * curMut.bounce;
          ball.vx *= 0.96;
        }
        if (ball.x - curMut.ballR < 20) { ball.x = 20 + curMut.ballR; ball.vx = Math.abs(ball.vx) * 0.8; }
        if (ball.x + curMut.ballR > 920) { ball.x = 920 - curMut.ballR; ball.vx = -Math.abs(ball.vx) * 0.8; }

        [p1, p2].forEach(p => {
          const dx = ball.x - p.x;
          const dy = ball.y - (p.y - 36);
          if (Math.hypot(dx, dy) < curMut.ballR + 24 && ball.vy >= -2) {
            ball.holder = p;
          }
        });
      }

      const rimY = 175;
      if (ball.vy > 0 && Math.abs(ball.y - rimY) < 14) {
        if (ball.x > 840 - curMut.hoopW && ball.x < 840) {
          score1 += 2;
          document.getElementById("s1").textContent = score1;
          curMut = MUTATORS[Math.floor(Math.random() * MUTATORS.length)];
          resetRound();
        } else if (ball.x > 100 && ball.x < 100 + curMut.hoopW) {
          score2 += 2;
          document.getElementById("s2").textContent = score2;
          curMut = MUTATORS[Math.floor(Math.random() * MUTATORS.length)];
          resetRound();
        }
      }
    }

    function draw() {
      ctx.clearRect(0, 0, c.width, c.height);
      const rimY = 175;

      // Backboards & Rims
      ctx.fillStyle = "#94a3b8";
      ctx.fillRect(88, 115, 10, 85);
      ctx.fillRect(842, 115, 10, 85);
      ctx.strokeStyle = "#ef4444"; ctx.lineWidth = 5;
      ctx.beginPath(); ctx.moveTo(98, rimY); ctx.lineTo(98 + curMut.hoopW, rimY); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(842 - curMut.hoopW, rimY); ctx.lineTo(842, rimY); ctx.stroke();

      // Players
      [p1, p2].forEach(p => {
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.tilt);
        ctx.fillStyle = p.color;
        ctx.fillRect(-14, -56, 28, 42);
        ctx.beginPath(); ctx.arc(0, -68, 13, 0, Math.PI * 2); ctx.fill();
        ctx.restore();
      });

      // Basketball
      ctx.fillStyle = "#f97316";
      ctx.beginPath(); ctx.arc(ball.x, ball.y, curMut.ballR, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = "#1e293b"; ctx.lineWidth = 2; ctx.stroke();

      requestAnimationFrame(() => { update(); draw(); });
    }
    draw();
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/focus")
async def arc_focus_timer_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // ARC FOCUS TIMER</title>
  <style>
    :root { --bg:#040914; --panel:rgba(10,22,42,0.94); --border:rgba(0,243,255,0.28); --cyan:#00f3ff; --text:#e2f1ff; --muted:#7aa2c4; }
    * { box-sizing:border-box; margin:0; padding:0; }
    body { font-family:"Segoe UI",system-ui,sans-serif; background:radial-gradient(circle at 50% 10%,#0b1f3a 0%,var(--bg) 72%); color:var(--text); min-height:100vh; }
    .wrap { max-width:760px; margin:0 auto; padding:26px 18px 48px; display:flex; flex-direction:column; gap:18px; }
    .card { background:var(--panel); border:1px solid var(--border); border-radius:18px; padding:24px; text-align:center; }
    .ring { width:230px; height:230px; border-radius:50%; border:6px solid var(--cyan); box-shadow:0 0 34px rgba(0,243,255,0.28), inset 0 0 24px rgba(0,243,255,0.2); margin:18px auto; display:flex; flex-direction:column; justify-content:center; align-items:center; }
    .btn { background:rgba(0,243,255,0.12); border:1px solid var(--border); color:var(--cyan); padding:9px 16px; border-radius:9px; font-weight:700; cursor:pointer; margin:4px; }
    .btn:hover { background:rgba(0,243,255,0.25); }
    input { width:100%; background:#020711; border:1px solid var(--border); color:var(--text); padding:10px 12px; border-radius:9px; margin-bottom:12px; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <div class="card">
      <div style="font-size:0.74rem; letter-spacing:2px; color:var(--cyan); font-weight:700;">jarvis OPS // DEEP WORK REACTOR</div>
      <h1 style="font-size:1.55rem; margin-top:4px;">Arc Focus &amp; Pomodoro Timer</h1>
      <div style="margin-top:12px;">
        <button class="btn" onclick="setPreset(25, 'DEEP FOCUS')">25m Focus</button>
        <button class="btn" onclick="setPreset(5, 'COOLANT BREAK')">5m Break</button>
        <button class="btn" onclick="setPreset(15, 'LONG RECHARGE')">15m Recharge</button>
      </div>
      <div class="ring">
        <div id="phase-lbl" style="font-size:0.74rem; letter-spacing:1.8px; color:var(--cyan); font-weight:700;">DEEP FOCUS</div>
        <div id="clock" style="font-size:3.1rem; font-weight:800; font-variant-numeric:tabular-nums;">25:00</div>
        <div style="font-size:0.78rem; color:var(--muted);">Cycles Today: <span id="cycles">0</span></div>
      </div>
      <div>
        <button class="btn" id="toggle-btn" onclick="toggleTimer()">Start Reactor</button>
        <button class="btn" onclick="resetTimer()">Reset</button>
      </div>
    </div>

    <div class="card" style="text-align:left;">
      <div style="font-size:0.78rem; letter-spacing:1.6px; color:var(--muted); font-weight:700; margin-bottom:8px;">ACTIVE MISSION OBJECTIVE</div>
      <input id="obj-input" placeholder="What are you building or studying during this cycle?" oninput="localStorage.setItem('jarvis_focus_obj', this.value)" />
    </div>
  </div>
  <script>
    let durationSec = 25 * 60, remaining = durationSec, timerId = null;
    let cycles = parseInt(localStorage.getItem("jarvis_focus_cycles") || "0", 10);
    document.getElementById("cycles").textContent = cycles;
    document.getElementById("obj-input").value = localStorage.getItem("jarvis_focus_obj") || "";

    function renderClock() {
      const m = String(Math.floor(remaining / 60)).padStart(2, "0");
      const s = String(remaining % 60).padStart(2, "0");
      document.getElementById("clock").textContent = `${m}:${s}`;
    }
    function setPreset(mins, label) {
      clearInterval(timerId); timerId = null;
      document.getElementById("toggle-btn").textContent = "Start Reactor";
      document.getElementById("phase-lbl").textContent = label;
      durationSec = mins * 60; remaining = durationSec; renderClock();
    }
    function toggleTimer() {
      if (timerId) {
        clearInterval(timerId); timerId = null;
        document.getElementById("toggle-btn").textContent = "Resume Reactor";
        return;
      }
      document.getElementById("toggle-btn").textContent = "Pause";
      timerId = setInterval(() => {
        if (remaining > 0) { remaining--; renderClock(); }
        else {
          clearInterval(timerId); timerId = null;
          cycles++; localStorage.setItem("jarvis_focus_cycles", String(cycles));
          document.getElementById("cycles").textContent = cycles;
          document.getElementById("toggle-btn").textContent = "Start Reactor";
          try { const ac = new AudioContext(); const o = ac.createOscillator(); o.frequency.value = 880; o.connect(ac.destination); o.start(); o.stop(ac.currentTime + 0.35); } catch(e){}
        }
      }, 1000);
    }
    function resetTimer() {
      clearInterval(timerId); timerId = null;
      remaining = durationSec; renderClock();
      document.getElementById("toggle-btn").textContent = "Start Reactor";
    }
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/sketch")
async def holo_sketchpad_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // HOLO-SKETCHPAD</title>
  <style>
    :root { --bg:#040914; --panel:rgba(10,22,42,0.94); --border:rgba(0,243,255,0.28); --cyan:#00f3ff; --text:#e2f1ff; }
    * { box-sizing:border-box; margin:0; padding:0; }
    body { font-family:"Segoe UI",system-ui,sans-serif; background:var(--bg); color:var(--text); min-height:100vh; }
    .wrap { max-width:1100px; margin:0 auto; padding:20px 16px 40px; display:flex; flex-direction:column; gap:14px; }
    .bar { background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:12px 16px; display:flex; flex-wrap:wrap; gap:10px; align-items:center; justify-content:space-between; }
    .btn { background:rgba(0,243,255,0.12); border:1px solid var(--border); color:var(--cyan); padding:7px 13px; border-radius:8px; font-weight:700; cursor:pointer; }
    canvas { width:100%; height:520px; background:#030b1a; border:1px solid var(--border); border-radius:16px; cursor:crosshair; touch-action:none; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <div class="bar">
      <div><strong>HOLO-SKETCHPAD</strong> // Neon Blueprint Studio</div>
      <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
        <input type="color" id="stroke-col" value="#00f3ff" />
        <input type="range" id="stroke-w" min="2" max="22" value="4" />
        <button class="btn" id="sym-btn" onclick="mirror = !mirror; this.textContent = mirror ? 'Symmetry: ON' : 'Symmetry: OFF'">Symmetry: ON</button>
        <button class="btn" onclick="clearBoard()">Clear</button>
        <button class="btn" onclick="exportPng()">Export PNG</button>
      </div>
    </div>
    <canvas id="pad" width="1060" height="520"></canvas>
  </div>
  <script>
    const canvas = document.getElementById("pad");
    const ctx = canvas.getContext("2d");
    let drawing = false, mirror = true, lx = 0, ly = 0;

    function drawGrid() {
      ctx.fillStyle = "#030b1a";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.strokeStyle = "rgba(0, 243, 255, 0.08)";
      ctx.lineWidth = 1;
      for (let x = 0; x < canvas.width; x += 40) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, canvas.height); ctx.stroke(); }
      for (let y = 0; y < canvas.height; y += 40) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(canvas.width, y); ctx.stroke(); }
    }
    function clearBoard() { drawGrid(); }
    function exportPng() {
      const a = document.createElement("a");
      a.download = "jarvis-blueprint.png";
      a.href = canvas.toDataURL("image/png");
      a.click();
    }
    function pos(e) {
      const r = canvas.getBoundingClientRect();
      return { x: (e.clientX - r.left) * (canvas.width / r.width), y: (e.clientY - r.top) * (canvas.height / r.height) };
    }
    canvas.addEventListener("pointerdown", e => { drawing = true; const p = pos(e); lx = p.x; ly = p.y; });
    window.addEventListener("pointerup", () => drawing = false);
    canvas.addEventListener("pointermove", e => {
      if (!drawing) return;
      const p = pos(e);
      const col = document.getElementById("stroke-col").value;
      ctx.strokeStyle = col; ctx.shadowColor = col; ctx.shadowBlur = 10;
      ctx.lineWidth = document.getElementById("stroke-w").value; ctx.lineCap = "round";
      ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(p.x, p.y); ctx.stroke();
      if (mirror) {
        ctx.beginPath(); ctx.moveTo(canvas.width - lx, ly); ctx.lineTo(canvas.width - p.x, p.y); ctx.stroke();
      }
      ctx.shadowBlur = 0;
      lx = p.x; ly = p.y;
    });
    drawGrid();
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/periodic")
async def jarvis_periodic_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // ELEMENT EXPLORER</title>
  <style>
    :root { --bg:#040914; --panel:rgba(10,22,42,0.94); --border:rgba(0,243,255,0.28); --cyan:#00f3ff; --text:#e2f1ff; --muted:#7aa2c4; }
    * { box-sizing:border-box; margin:0; padding:0; }
    body { font-family:"Segoe UI",system-ui,sans-serif; background:radial-gradient(circle at 50% 10%,#0b1f3a 0%,var(--bg) 72%); color:var(--text); min-height:100vh; }
    .wrap { max-width:1160px; margin:0 auto; padding:22px 16px 48px; display:flex; flex-direction:column; gap:16px; }
    .card { background:var(--panel); border:1px solid var(--border); border-radius:16px; padding:18px 20px; }
    .grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(135px,1fr)); gap:10px; }
    .el { background:rgba(3,10,22,0.88); border:1px solid var(--border); border-radius:12px; padding:12px; cursor:pointer; transition:all 0.16s; }
    .el:hover { border-color:var(--cyan); transform:translateY(-2px); }
    input { width:100%; background:#020711; border:1px solid var(--border); color:var(--text); padding:10px 12px; border-radius:9px; margin-top:10px; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <div class="card">
      <div style="font-size:0.74rem; letter-spacing:2px; color:var(--cyan); font-weight:700;">jarvis MATERIALS LAB // ATOMIC DATABASE</div>
      <h1 style="font-size:1.5rem; margin-top:4px;">jarvis Element &amp; Armor Alloy Explorer</h1>
      <input id="q" placeholder="Filter by element name, symbol, atomic number, or armor alloy (e.g., Palladium, Titanium, Gold)..." oninput="render()" />
    </div>
    <div class="card" id="detail" style="border-color:var(--cyan);">Click any element card below to inspect atomic properties and jarvis armor applications.</div>
    <div class="grid" id="grid"></div>
  </div>
  <script>
    const ELEMENTS = [
      { z:1, sym:"H", name:"Hydrogen", mass:"1.008", cat:"Reactive Nonmetal", use:"Clean fusion fuel & propellant cells" },
      { z:2, sym:"He", name:"Helium", mass:"4.0026", cat:"Noble Gas", use:"Cryogenic superconducting magnet cooling" },
      { z:6, sym:"C", name:"Carbon", mass:"12.011", cat:"Reactive Nonmetal", use:"Graphene & carbon-fiber chassis reinforcement" },
      { z:7, sym:"N", name:"Nitrogen", mass:"14.007", cat:"Reactive Nonmetal", use:"High-pressure thruster cold-gas attitude control" },
      { z:8, sym:"O", name:"Oxygen", mass:"15.999", cat:"Reactive Nonmetal", use:"Closed-loop high-altitude life support" },
      { z:13, sym:"Al", name:"Aluminum", mass:"26.982", cat:"Post-Transition Metal", use:"Lightweight aerospace frame sub-assemblies" },
      { z:14, sym:"Si", name:"Silicon", mass:"28.085", cat:"Metalloid", use:"High-density holographic neural processors" },
      { z:22, sym:"Ti", name:"Titanium", mass:"47.867", cat:"Transition Metal", use:"Primary Mark III?VII gold-titanium alloy exoskeleton" },
      { z:26, sym:"Fe", name:"Iron", mass:"55.845", cat:"Transition Metal", use:"Mark I prototype heavy ballistic plating" },
      { z:29, sym:"Cu", name:"Copper", mass:"63.546", cat:"Transition Metal", use:"High-current Quantum Core magnetic induction coils" },
      { z:46, sym:"Pd", name:"Palladium", mass:"106.42", cat:"Transition Metal", use:"Original Mark I?III Quantum Core neutron moderator core" },
      { z:74, sym:"W", name:"Tungsten", mass:"183.84", cat:"Transition Metal", use:"Extreme-heat re-entry & thruster nozzle shielding" },
      { z:78, sym:"Pt", name:"Platinum", mass:"195.08", cat:"Transition Metal", use:"Precision catalytic fuel-cell electrodes" },
      { z:79, sym:"Au", name:"Gold", mass:"196.97", cat:"Transition Metal", use:"Gold-titanium alloy solves high-altitude icing problem" },
      { z:92, sym:"U", name:"Uranium", mass:"238.03", cat:"Actinide", use:"High-density depleted kinetic counterweight" },
      { z:119, sym:"Vb", name:"Vibranium (Synthesized)", mass:"294.00", cat:"Jarvis New Element", use:"Non-toxic prism-synthesized Mark VI+ Quantum Core core" }
    ];
    function render() {
      const q = document.getElementById("q").value.trim().toLowerCase();
      const filtered = ELEMENTS.filter(e => !q || e.name.toLowerCase().includes(q) || e.sym.toLowerCase().includes(q) || String(e.z) === q || e.use.toLowerCase().includes(q));
      document.getElementById("grid").innerHTML = filtered.map(e => `
        <div class="el" onclick='inspect(${JSON.stringify(e)})'>
          <div style="font-size:0.75rem; color:var(--muted);">${e.z} &bull; ${e.mass}</div>
          <div style="font-size:1.7rem; font-weight:800; color:var(--cyan); margin:4px 0;">${e.sym}</div>
          <div style="font-size:0.86rem; font-weight:700;">${e.name}</div>
        </div>
      `).join("");
    }
    function inspect(e) {
      document.getElementById("detail").innerHTML = `<strong>${e.name} (${e.sym})</strong> &mdash; Atomic #${e.z} | Mass: ${e.mass} u | Category: ${e.cat}<br><span style="color:var(--cyan);">jarvis Engineering Application:</span> ${e.use}`;
    }
    render();
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/settings")
async def settings_app_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // SYSTEM SETTINGS</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.94);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --green: #22c55e;
      --red: #ef4444;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", sans-serif;
      background: radial-gradient(circle at 50% 8%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
    }
    .settings-wrap {
      max-width: 1080px;
      margin: 0 auto;
      padding: 26px 20px 52px;
      display: flex;
      flex-direction: column;
      gap: 20px;
    }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px 22px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    h2 {
      font-size: 0.78rem;
      letter-spacing: 1.8px;
      text-transform: uppercase;
      color: var(--muted);
    }
    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 20px;
    }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid var(--border);
      color: var(--cyan);
      padding: 8px 14px;
      border-radius: 8px;
      font-weight: 700;
      font-size: 0.82rem;
      cursor: pointer;
      transition: all 0.16s;
    }
    .btn:hover { background: rgba(0, 243, 255, 0.24); }
    .btn-active {
      background: var(--cyan);
      color: #03101f;
      border-color: var(--cyan);
    }
    .btn-red {
      background: rgba(239, 68, 68, 0.14);
      border-color: rgba(239, 68, 68, 0.45);
      color: #fca5a5;
    }
    .btn-red:hover { background: rgba(239, 68, 68, 0.26); color: #ffffff; }
    input[type="text"] {
      flex: 1;
      background: #020711;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 9px 12px;
      color: var(--text);
      font-size: 0.88rem;
      outline: none;
    }
    .chip-row {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
    }
    .tag-pill {
      background: rgba(3, 10, 22, 0.85);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 5px 12px;
      font-size: 0.8rem;
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="settings-wrap">
    <div class="card" style="flex-direction:row; flex-wrap:wrap; justify-content:space-between; align-items:center;">
      <div>
        <div style="font-size:0.74rem; letter-spacing:2px; color:var(--cyan); font-weight:700;">jarvis OS // CONTROL CENTER</div>
        <h1 style="font-size:1.6rem; margin-top:4px;">System Settings & Preferences</h1>
      </div>
      <div style="display:flex; gap:8px;">
        <a href="/launcher" class="btn" style="text-decoration:none;">All Apps</a>
        <a href="/upgrade" class="btn" style="text-decoration:none;">Core Self-Upgrade</a>
      </div>
    </div>

    <div class="grid-2">
      <!-- 1. Armor Theme Protocol -->
      <div class="card">
        <h2>1. Armor Theme Protocol</h2>
        <p style="font-size:0.84rem; color:var(--muted);">Select the active visual palette synchronized across all 15 jarvis hubs.</p>
        <div class="chip-row" id="theme-btns">
          <button class="btn" data-theme-opt="cyan" onclick="chooseTheme('cyan')">Standard Cyan (Mark VII)</button>
          <button class="btn" data-theme-opt="crimson" onclick="chooseTheme('crimson')">Stealth Crimson (Mark XLII)</button>
          <button class="btn" data-theme-opt="gold" onclick="chooseTheme('gold')">Overdrive Gold (Mark LXXXV)</button>
        </div>
        <div id="theme-status" style="font-size:0.8rem; color:var(--cyan);">Active Protocol: Standard Cyan</div>
      </div>

      <!-- 2. Location & Weather Coordinates -->
      <div class="card">
        <h2>2. Geographic Coordinates & Weather</h2>
        <div id="loc-readout" style="font-size:0.86rem; color:var(--cyan); font-weight:600;">Loading active coordinates...</div>
        <div style="display:flex; flex-direction:column; gap:8px;">
          <input type="text" id="loc-input" style="width:100%; min-width:0;" placeholder="City or location (e.g., Tokyo, Malibu, London)..." onkeydown="if(event.key==='Enter')saveLocation()" />
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button class="btn" onclick="saveLocation()">Update Location</button>
            <button class="btn" onclick="resetLocation()">Reset to Ramona, CA</button>
          </div>
        </div>
        <div id="loc-msg" style="font-size:0.78rem; color:var(--muted);">Used across /weather and spoken weather briefings.</div>
      </div>

      <!-- 3. jarvis Voice & Audio -->
      <div class="card">
        <h2>3. Voice & Speech Synthesizer</h2>
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span style="font-size:0.86rem;">Auto-Speak jarvis Replies</span>
          <button class="btn" id="voice-toggle-btn" onclick="toggleAutoVoice()">Enabled</button>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
          <span style="font-size:0.86rem;">Speech Rate (<span id="rate-val">1.0x</span>)</span>
          <input type="range" id="rate-slider" min="0.8" max="1.35" step="0.05" value="1.0" oninput="saveVoiceRate(this.value)" />
        </div>
        <div>
          <button class="btn" onclick="testjarvisVoice()">Test jarvis Voice</button>
        </div>
      </div>

      <!-- 4. Pinned Shortcuts & App Store State -->
      <div class="card">
        <h2>4. Top-Bar Shortcuts & Installed Apps</h2>
        <div style="font-size:0.8rem; color:var(--muted);">Pinned Top-Bar Shortcuts:</div>
        <div class="chip-row" id="pinned-list"></div>
        <div style="font-size:0.8rem; color:var(--muted); margin-top:4px;">Uninstalled Apps:</div>
        <div class="chip-row" id="uninstalled-list"></div>
      </div>
    </div>
  </div>

  <script>
    function esc(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    function syncThemeUI() {
      const cur = localStorage.getItem("jarvis_hud_theme") || "cyan";
      document.querySelectorAll("[data-theme-opt]").forEach(btn => {
        btn.classList.toggle("btn-active", btn.getAttribute("data-theme-opt") === cur);
      });
      const names = { cyan: "Standard Cyan (Mark VII)", crimson: "Stealth Crimson (Mark XLII)", gold: "Overdrive Gold (Mark LXXXV)" };
      document.getElementById("theme-status").textContent = "Active Protocol: " + (names[cur] || cur);
    }

    function chooseTheme(mode) {
      if (window.setJarvisTheme) window.setJarvisTheme(mode);
      else localStorage.setItem("jarvis_hud_theme", mode);
      syncThemeUI();
    }

    async function loadLocationUI() {
      try {
        const res = await fetch("/api/location");
        const d = await res.json();
        if (d.ok && d.location) {
          const l = d.location;
          document.getElementById("loc-readout").textContent = `${l.name} (${Number(l.latitude).toFixed(4)}, ${Number(l.longitude).toFixed(4)})`;
          const pill = document.getElementById("sgb-loc-pill");
          if (pill) pill.textContent = "?? " + l.name;
        }
      } catch (e) {}
    }

    async function saveLocation() {
      const q = document.getElementById("loc-input").value.trim();
      if (!q) return;
      const msg = document.getElementById("loc-msg");
      msg.textContent = "Resolving coordinates...";
      const res = await fetch("/api/location", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: q })
      });
      const d = await res.json();
      if (d.ok) {
        document.getElementById("loc-input").value = "";
        msg.textContent = "Location updated successfully.";
        loadLocationUI();
      } else {
        msg.textContent = d.error || "Could not resolve location.";
      }
    }

    async function resetLocation() {
      await fetch("/api/location", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ reset: true })
      });
      document.getElementById("loc-msg").textContent = "Reset to default Ramona, CA coordinates.";
      loadLocationUI();
    }

    function syncVoiceUI() {
      const enabled = localStorage.getItem("jarvis_voice_enabled") !== "false";
      const btn = document.getElementById("voice-toggle-btn");
      btn.textContent = enabled ? "Enabled" : "Muted";
      btn.classList.toggle("btn-active", enabled);

      const rate = localStorage.getItem("jarvis_voice_rate") || "1.0";
      document.getElementById("rate-slider").value = rate;
      document.getElementById("rate-val").textContent = rate + "x";
    }

    function toggleAutoVoice() {
      const cur = localStorage.getItem("jarvis_voice_enabled") !== "false";
      localStorage.setItem("jarvis_voice_enabled", cur ? "false" : "true");
      syncVoiceUI();
    }

    function saveVoiceRate(val) {
      localStorage.setItem("jarvis_voice_rate", String(val));
      document.getElementById("rate-val").textContent = val + "x";
    }

    function testjarvisVoice() {
      const rate = parseFloat(localStorage.getItem("jarvis_voice_rate") || "1.0");
      fetch("/tts/jarvis", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: "All jarvis OS systems and settings are calibrated and online." })
      }).then(r => r.ok ? r.blob() : Promise.reject()).then(blob => {
        const audio = new Audio(URL.createObjectURL(blob));
        audio.playbackRate = rate;
        audio.play();
      }).catch(() => {
        if ("speechSynthesis" in window) {
          const u = new SpeechSynthesisUtterance("All jarvis OS systems and settings are calibrated and online.");
          u.rate = rate;
          window.speechSynthesis.speak(u);
        }
      });
    }

    function renderShortcutsAndApps() {
      let pins = [];
      let uninstalled = [];
      try { pins = JSON.parse(localStorage.getItem("jarvis_pinned_shortcuts") || "[]"); } catch (e) {}
      try { uninstalled = JSON.parse(localStorage.getItem("jarvis_uninstalled_apps") || "[]"); } catch (e) {}

      const pBox = document.getElementById("pinned-list");
      if (!pins.length) {
        pBox.innerHTML = `<span style="font-size:0.78rem; color:var(--muted);">No extra shortcuts pinned (pin any app from /store or /launcher).</span>`;
      } else {
        pBox.innerHTML = pins.map(item => `
          <span class="tag-pill">${esc(item.title)} <button class="btn btn-red" style="padding:2px 7px; font-size:0.7rem;" onclick="removePin('${esc(item.href)}')">?</button></span>
        `).join("");
      }

      const uBox = document.getElementById("uninstalled-list");
      if (!uninstalled.length) {
        uBox.innerHTML = `<span style="font-size:0.78rem; color:var(--muted);">All apps installed.</span>`;
      } else {
        uBox.innerHTML = uninstalled.map(href => `
          <span class="tag-pill">${esc(href)} <button class="btn" style="padding:2px 8px; font-size:0.7rem;" onclick="restoreApp('${esc(href)}')">Reinstall</button></span>
        `).join("");
      }
    }

    function removePin(href) {
      let pins = [];
      try { pins = JSON.parse(localStorage.getItem("jarvis_pinned_shortcuts") || "[]"); } catch (e) {}
      pins = pins.filter(p => p.href !== href);
      localStorage.setItem("jarvis_pinned_shortcuts", JSON.stringify(pins));
      const slot = document.getElementById("sgb-pinned-slot");
      if (slot) {
        slot.innerHTML = pins.map(item => `<a class="sgb-link" data-path="${esc(item.href)}" href="${esc(item.href)}">${esc(item.title)}</a>`).join("");
      }
      renderShortcutsAndApps();
    }

    function restoreApp(href) {
      let un = [];
      try { un = JSON.parse(localStorage.getItem("jarvis_uninstalled_apps") || "[]"); } catch (e) {}
      un = un.filter(h => h !== href);
      localStorage.setItem("jarvis_uninstalled_apps", JSON.stringify(un));
      renderShortcutsAndApps();
    }

    syncThemeUI();
    loadLocationUI();
    syncVoiceUI();
    renderShortcutsAndApps();
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/media")
async def media_deck_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // AMBIENT MEDIA & HUD AUDIO DECK</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.94);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --red: #ef4444;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: radial-gradient(circle at 50% 10%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
    }
    .deck-wrap {
      max-width: 1240px;
      margin: 0 auto;
      padding: 24px 20px 48px;
      display: flex;
      flex-direction: column;
      gap: 20px;
    }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    }
    h2 {
      font-size: 0.8rem;
      letter-spacing: 1.8px;
      text-transform: uppercase;
      color: var(--muted);
      margin-bottom: 14px;
    }
    .loop-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
      gap: 14px;
    }
    .loop-card {
      background: rgba(3, 10, 22, 0.85);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 12px;
      cursor: pointer;
      transition: all 0.18s;
    }
    .loop-card:hover { transform: translateY(-2px); border-color: var(--cyan); }
    .loop-card.active {
      border-color: var(--cyan);
      box-shadow: 0 0 22px rgba(0, 243, 255, 0.25);
      background: rgba(0, 243, 255, 0.08);
    }
    .sfx-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
      gap: 12px;
    }
    .sfx-btn {
      background: rgba(0, 243, 255, 0.09);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 14px 12px;
      border-radius: 12px;
      font-weight: 700;
      font-size: 0.86rem;
      cursor: pointer;
      text-align: center;
      transition: all 0.15s;
    }
    .sfx-btn:hover { background: rgba(0, 243, 255, 0.22); border-color: var(--cyan); color: var(--cyan); }
    .sfx-btn:active { transform: scale(0.96); }
    .sfx-alert { border-color: rgba(239, 68, 68, 0.45); color: #fca5a5; background: rgba(239, 68, 68, 0.1); }
    .sfx-alert:hover { background: rgba(239, 68, 68, 0.24); border-color: #ef4444; color: #ffffff; }
    canvas#viz {
      width: 100%;
      height: 110px;
      border-radius: 10px;
      background: #020711;
      border: 1px solid var(--border);
      display: block;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="deck-wrap">
    <div class="card" style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:16px;">
      <div>
        <div style="font-size:0.74rem; letter-spacing:2px; color:var(--cyan); font-weight:700;">ACOUSTIC TELEMETRY // WEB AUDIO SYNTH</div>
        <h1 style="font-size:1.55rem; margin-top:4px;">jarvis Ambient Soundscape & HUD Audio Deck</h1>
      </div>
      <div style="display:flex; align-items:center; gap:14px; flex-wrap:wrap;">
        <label style="font-size:0.82rem; color:var(--muted); display:flex; align-items:center; gap:8px;">
          Master Gain
          <input type="range" id="master-vol" min="0" max="1" step="0.02" value="0.55" oninput="updateVolume(this.value)" />
        </label>
        <button onclick="stopAllLoops()" style="background:rgba(239,68,68,0.16); border:1px solid rgba(239,68,68,0.45); color:#fca5a5; padding:8px 14px; border-radius:8px; font-weight:700; cursor:pointer;">Mute Loops</button>
      </div>
    </div>

    <div class="card">
      <h2>Live Acoustic Waveform Telemetry</h2>
      <canvas id="viz" width="1100" height="110"></canvas>
    </div>

    <div class="card">
      <h2>Loopable Workshop & Focus Soundscapes (Click to Toggle)</h2>
      <div class="loop-grid">
        <div class="loop-card" id="loop-reactor" onclick="toggleLoop('reactor')">
          <div>
            <div style="font-size:0.72rem; color:var(--cyan); font-weight:700;">60HZ HARMONIC TURBINE</div>
            <div style="font-size:1.05rem; font-weight:700; margin-top:4px;">Quantum Core Hum</div>
            <div style="font-size:0.8rem; color:var(--muted); margin-top:4px;">Warm sub-bass palladium core resonance with subtle pulse modulation.</div>
          </div>
          <div class="loop-status" style="font-size:0.76rem; font-weight:700; color:var(--muted);">STANDBY</div>
        </div>

        <div class="loop-card" id="loop-rain" onclick="toggleLoop('rain')">
          <div>
            <div style="font-size:0.72rem; color:var(--cyan); font-weight:700;">ATMOSPHERIC NOISE</div>
            <div style="font-size:1.05rem; font-weight:700; margin-top:4px;">Malibu Workshop Rain</div>
            <div style="font-size:0.8rem; color:var(--muted); margin-top:4px;">Low-pass filtered coastal rainfall for deep engineering focus.</div>
          </div>
          <div class="loop-status" style="font-size:0.76rem; font-weight:700; color:var(--muted);">STANDBY</div>
        </div>

        <div class="loop-card" id="loop-space" onclick="toggleLoop('space')">
          <div>
            <div style="font-size:0.72rem; color:var(--cyan); font-weight:700;">ORBITAL DRONE</div>
            <div style="font-size:1.05rem; font-weight:700; margin-top:4px;">Deep Space Telemetry</div>
            <div style="font-size:0.8rem; color:var(--muted); margin-top:4px;">Detuned fifths harmonic synth pad with slow filter sweeps.</div>
          </div>
          <div class="loop-status" style="font-size:0.76rem; font-weight:700; color:var(--muted);">STANDBY</div>
        </div>

        <div class="loop-card" id="loop-gamma" onclick="toggleLoop('gamma')">
          <div>
            <div style="font-size:0.72rem; color:var(--cyan); font-weight:700;">40HZ COGNITIVE PULSE</div>
            <div style="font-size:1.05rem; font-weight:700; margin-top:4px;">Neural Gamma Focus</div>
            <div style="font-size:0.8rem; color:var(--muted); margin-top:4px;">200Hz carrier modulated at 40Hz to lock in high-concentration work.</div>
          </div>
          <div class="loop-status" style="font-size:0.76rem; font-weight:700; color:var(--muted);">STANDBY</div>
        </div>
      </div>
    </div>

    <div class="card">
      <h2>Interactive jarvis HUD Sound Effects</h2>
      <div class="sfx-grid">
        <button class="sfx-btn" onclick="playSfx('boot')">HUD Boot Chime</button>
        <button class="sfx-btn" onclick="playSfx('lock')">Target Lock</button>
        <button class="sfx-btn" onclick="playSfx('repulsor')">Repulsor Charge</button>
        <button class="sfx-btn" onclick="playSfx('seal')">Armor Suit Seal</button>
        <button class="sfx-btn" onclick="playSfx('ping')">Neural Telemetry Ping</button>
        <button class="sfx-btn" onclick="playSfx('comms')">Incoming Comms</button>
        <button class="sfx-btn" onclick="playSfx('shield')">Energy Deflect</button>
        <button class="sfx-btn sfx-alert" onclick="playSfx('alert')">Red Alert Klaxon</button>
      </div>
    </div>
  </div>

  <script>
    let audioCtx = null;
    let masterGain = null;
    let analyser = null;
    const activeLoops = {};

    function ensureAudio() {
      if (!audioCtx) {
        const AC = window.AudioContext || window.webkitAudioContext;
        audioCtx = new AC();
        masterGain = audioCtx.createGain();
        masterGain.gain.value = parseFloat(document.getElementById("master-vol").value || "0.55");
        analyser = audioCtx.createAnalyser();
        analyser.fftSize = 128;
        masterGain.connect(analyser);
        analyser.connect(audioCtx.destination);
        drawVisualizer();
      }
      if (audioCtx.state === "suspended") {
        audioCtx.resume();
      }
    }

    function updateVolume(val) {
      if (masterGain && audioCtx) {
        masterGain.gain.setTargetAtTime(parseFloat(val), audioCtx.currentTime, 0.04);
      }
    }

    function stopLoop(key) {
      const entry = activeLoops[key];
      if (!entry) return;
      try { entry.stop(); } catch (e) {}
      delete activeLoops[key];
      const card = document.getElementById("loop-" + key);
      if (card) {
        card.classList.remove("active");
        card.querySelector(".loop-status").textContent = "STANDBY";
        card.querySelector(".loop-status").style.color = "var(--muted)";
      }
    }

    function stopAllLoops() {
      Object.keys(activeLoops).forEach(stopLoop);
    }

    function toggleLoop(key) {
      ensureAudio();
      if (activeLoops[key]) {
        stopLoop(key);
        return;
      }

      const now = audioCtx.currentTime;
      const loopGain = audioCtx.createGain();
      loopGain.gain.setValueAtTime(0.001, now);
      loopGain.gain.linearRampToValueAtTime(0.32, now + 0.6);
      loopGain.connect(masterGain);

      const nodes = [];

      if (key === "reactor") {
        [58, 116, 174].forEach((freq, idx) => {
          const osc = audioCtx.createOscillator();
          const g = audioCtx.createGain();
          osc.type = idx === 0 ? "sine" : "triangle";
          osc.frequency.value = freq;
          g.gain.value = idx === 0 ? 0.55 : 0.16 / idx;
          osc.connect(g);
          g.connect(loopGain);
          osc.start();
          nodes.push(osc);
        });
      } else if (key === "rain") {
        const bufSize = audioCtx.sampleRate * 2;
        const buf = audioCtx.createBuffer(1, bufSize, audioCtx.sampleRate);
        const data = buf.getChannelData(0);
        let lastOut = 0;
        for (let i = 0; i < bufSize; i++) {
          const white = Math.random() * 2 - 1;
          data[i] = (lastOut + 0.04 * white) / 1.04;
          lastOut = data[i];
          data[i] *= 2.4;
        }
        const src = audioCtx.createBufferSource();
        src.buffer = buf;
        src.loop = true;
        const filter = audioCtx.createBiquadFilter();
        filter.type = "lowpass";
        filter.frequency.value = 950;
        src.connect(filter);
        filter.connect(loopGain);
        src.start();
        nodes.push(src);
      } else if (key === "space") {
        [110, 164.81, 220].forEach((freq) => {
          const osc = audioCtx.createOscillator();
          const g = audioCtx.createGain();
          osc.type = "sine";
          osc.frequency.value = freq;
          g.gain.value = 0.22;
          osc.connect(g);
          g.connect(loopGain);
          osc.start();
          nodes.push(osc);
        });
      } else if (key === "gamma") {
        const carrier = audioCtx.createOscillator();
        const lfo = audioCtx.createOscillator();
        const lfoGain = audioCtx.createGain();
        const modGain = audioCtx.createGain();
        carrier.type = "sine";
        carrier.frequency.value = 200;
        lfo.type = "sine";
        lfo.frequency.value = 40;
        lfoGain.gain.value = 0.25;
        modGain.gain.value = 0.35;
        lfo.connect(lfoGain);
        lfoGain.connect(modGain.gain);
        carrier.connect(modGain);
        modGain.connect(loopGain);
        carrier.start();
        lfo.start();
        nodes.push(carrier, lfo);
      }

      activeLoops[key] = {
        stop: () => {
          nodes.forEach(n => { try { n.stop(); n.disconnect(); } catch (e) {} });
          try { loopGain.disconnect(); } catch (e) {}
        }
      };

      const card = document.getElementById("loop-" + key);
      if (card) {
        card.classList.add("active");
        card.querySelector(".loop-status").textContent = "ACTIVE // LOOPING";
        card.querySelector(".loop-status").style.color = "var(--cyan)";
      }
    }

    function playSfx(type) {
      ensureAudio();
      const t = audioCtx.currentTime;
      const osc = audioCtx.createOscillator();
      const g = audioCtx.createGain();
      osc.connect(g);
      g.connect(masterGain);

      if (type === "boot") {
        osc.type = "sine";
        osc.frequency.setValueAtTime(320, t);
        osc.frequency.exponentialRampToValueAtTime(960, t + 0.35);
        g.gain.setValueAtTime(0.35, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.45);
        osc.start(t); osc.stop(t + 0.46);
      } else if (type === "lock") {
        osc.type = "square";
        osc.frequency.setValueAtTime(880, t);
        osc.frequency.setValueAtTime(1320, t + 0.08);
        g.gain.setValueAtTime(0.22, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.22);
        osc.start(t); osc.stop(t + 0.23);
      } else if (type === "repulsor") {
        osc.type = "sawtooth";
        osc.frequency.setValueAtTime(140, t);
        osc.frequency.exponentialRampToValueAtTime(1450, t + 0.55);
        g.gain.setValueAtTime(0.32, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.62);
        osc.start(t); osc.stop(t + 0.63);
      } else if (type === "seal") {
        osc.type = "triangle";
        osc.frequency.setValueAtTime(420, t);
        osc.frequency.exponentialRampToValueAtTime(110, t + 0.32);
        g.gain.setValueAtTime(0.4, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.35);
        osc.start(t); osc.stop(t + 0.36);
      } else if (type === "ping") {
        osc.type = "sine";
        osc.frequency.setValueAtTime(1240, t);
        g.gain.setValueAtTime(0.28, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.28);
        osc.start(t); osc.stop(t + 0.29);
      } else if (type === "comms") {
        osc.type = "sine";
        osc.frequency.setValueAtTime(660, t);
        osc.frequency.setValueAtTime(880, t + 0.11);
        osc.frequency.setValueAtTime(1100, t + 0.22);
        g.gain.setValueAtTime(0.28, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.36);
        osc.start(t); osc.stop(t + 0.37);
      } else if (type === "shield") {
        osc.type = "triangle";
        osc.frequency.setValueAtTime(760, t);
        osc.frequency.exponentialRampToValueAtTime(240, t + 0.4);
        g.gain.setValueAtTime(0.34, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.42);
        osc.start(t); osc.stop(t + 0.43);
      } else if (type === "alert") {
        osc.type = "sawtooth";
        osc.frequency.setValueAtTime(520, t);
        osc.frequency.linearRampToValueAtTime(860, t + 0.22);
        osc.frequency.linearRampToValueAtTime(520, t + 0.44);
        g.gain.setValueAtTime(0.32, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.52);
        osc.start(t); osc.stop(t + 0.53);
      }
    }

    function drawVisualizer() {
      const canvas = document.getElementById("viz");
      const ctx = canvas.getContext("2d");
      const bufLen = analyser.frequencyBinCount;
      const dataArray = new Uint8Array(bufLen);

      function render() {
        requestAnimationFrame(render);
        analyser.getByteFrequencyData(dataArray);
        ctx.fillStyle = "rgba(2, 7, 17, 0.45)";
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        const accent = getComputedStyle(document.documentElement).getPropertyValue("--cyan").trim() || "#00f3ff";
        const barW = (canvas.width / bufLen) * 1.4;
        let x = 0;
        for (let i = 0; i < bufLen; i++) {
          const h = (dataArray[i] / 255) * (canvas.height - 12);
          ctx.fillStyle = accent;
          ctx.fillRect(x, canvas.height - h - 4, Math.max(4, barW - 3), Math.max(3, h));
          x += barW;
        }
      }
      render();
    }
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/launcher")
async def jarvis_ios_launcher_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // jarvis iOS HOME</title>
  <style>
    :root {
      --bg: #040914;
      --cyan: #00f3ff;
      --text: #f8fafc;
      --muted: rgba(226, 241, 255, 0.78);
      --glass: rgba(15, 28, 52, 0.56);
      --border: rgba(255, 255, 255, 0.16);
    }
    * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", sans-serif;
      background:
        radial-gradient(circle at 20% 15%, rgba(0, 243, 255, 0.22), transparent 42%),
        radial-gradient(circle at 82% 28%, rgba(59, 130, 246, 0.24), transparent 46%),
        radial-gradient(circle at 50% 88%, rgba(168, 85, 247, 0.20), transparent 50%),
        linear-gradient(180deg, #061124 0%, #030712 100%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding-bottom: 118px;
      overflow-x: hidden;
    }

    /* iPhone Dynamic Island Pill */
    .dynamic-island-wrap {
      width: 100%;
      display: flex;
      justify-content: center;
      padding: 14px 16px 6px;
      position: sticky;
      top: 52px;
      z-index: 40;
    }
    .dynamic-island {
      background: #02050c;
      border: 1px solid rgba(255, 255, 255, 0.15);
      border-radius: 999px;
      padding: 8px 18px;
      min-width: 240px;
      max-width: 440px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.65), 0 0 18px rgba(0, 243, 255, 0.18);
      transition: all 0.28s cubic-bezier(0.22, 1, 0.36, 1);
      cursor: pointer;
    }
    .dynamic-island:hover {
      transform: scale(1.04);
      padding: 10px 24px;
      border-color: var(--cyan);
    }
    .di-pulse {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: var(--cyan);
      box-shadow: 0 0 10px var(--cyan);
      animation: diBeat 2s infinite ease-in-out;
    }
    @keyframes diBeat {
      0%, 100% { transform: scale(0.92); opacity: 0.75; }
      50% { transform: scale(1.25); opacity: 1; }
    }

    /* Spotlight Search + Edit Controls Row */
    .spotlight-wrap {
      width: 100%;
      max-width: 720px;
      padding: 10px 20px 6px;
      display: flex;
      gap: 10px;
      align-items: center;
    }
    .spotlight {
      flex: 1;
      background: var(--glass);
      backdrop-filter: blur(22px);
      -webkit-backdrop-filter: blur(22px);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 10px 16px;
      color: var(--text);
      font-size: 0.92rem;
      outline: none;
      text-align: center;
      transition: all 0.2s;
    }
    .spotlight:focus {
      text-align: left;
      border-color: var(--cyan);
      box-shadow: 0 0 0 3px rgba(0, 243, 255, 0.16);
    }
    .spotlight::placeholder { color: rgba(255, 255, 255, 0.55); }

    .edit-toggle-btn {
      background: rgba(255, 255, 255, 0.12);
      backdrop-filter: blur(18px);
      border: 1px solid var(--border);
      color: #ffffff;
      border-radius: 14px;
      padding: 10px 15px;
      font-size: 0.8rem;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.18s;
    }
    .edit-toggle-btn.active {
      background: var(--cyan);
      color: #03101f;
      border-color: var(--cyan);
    }

    /* iOS Home Screen Grid */
    .home-stage {
      width: 100%;
      max-width: 760px;
      padding: 14px 22px 8px;
      flex: 1;
    }
    .page-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 16px;
      gap: 10px;
    }
    .page-label {
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 1.6px;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.58);
      text-align: center;
      flex: 1;
    }
    .page-nav-btn {
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid var(--border);
      color: #ffffff;
      border-radius: 999px;
      padding: 5px 12px;
      font-size: 0.74rem;
      font-weight: 700;
      cursor: pointer;
    }
    .page-nav-btn:disabled { opacity: 0.3; cursor: default; }

    .ios-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 24px 14px;
      justify-items: center;
    }
    @media (min-width: 640px) {
      .ios-grid {
        grid-template-columns: repeat(5, 1fr);
        gap: 28px 18px;
      }
    }

    .ios-app-slot {
      position: relative;
      display: flex;
      flex-direction: column;
      align-items: center;
      width: 88px;
    }
    .ios-app {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 7px;
      text-decoration: none;
      color: var(--text);
      width: 82px;
      user-select: none;
      transition: transform 0.18s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    body:not(.edit-mode) .ios-app:hover { transform: translateY(-4px) scale(1.06); }
    body:not(.edit-mode) .ios-app:active { transform: scale(0.91); }

    @keyframes iosJiggle {
      0% { transform: rotate(-1.6deg); }
      50% { transform: rotate(1.6deg); }
      100% { transform: rotate(-1.6deg); }
    }
    body.edit-mode .ios-app-slot {
      animation: iosJiggle 0.28s infinite ease-in-out;
    }
    body.edit-mode .ios-app-slot:nth-child(even) {
      animation-delay: 0.12s;
    }

    .squircle {
      width: 64px;
      height: 64px;
      border-radius: 22.5%;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #ffffff;
      position: relative;
      overflow: hidden;
      box-shadow:
        0 10px 22px rgba(0, 0, 0, 0.45),
        inset 0 1px 1px rgba(255, 255, 255, 0.42);
    }
    .squircle::after {
      content: "";
      position: absolute;
      inset: 0;
      background: linear-gradient(160deg, rgba(255,255,255,0.28) 0%, rgba(255,255,255,0) 52%);
      pointer-events: none;
    }
    .app-name {
      font-size: 0.75rem;
      font-weight: 500;
      text-align: center;
      line-height: 1.18;
      max-width: 82px;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.85);
    }

    /* Move / Dock Control Buttons in Edit Mode */
    .move-controls {
      display: none;
      gap: 4px;
      margin-top: 6px;
      align-items: center;
      justify-content: center;
    }
    body.edit-mode .move-controls {
      display: flex;
    }
    .mv-btn {
      background: rgba(15, 23, 42, 0.92);
      border: 1px solid rgba(0, 243, 255, 0.48);
      color: #ffffff;
      border-radius: 8px;
      padding: 3px 7px;
      font-size: 0.72rem;
      font-weight: 800;
      cursor: pointer;
      line-height: 1.1;
    }
    .mv-btn:hover {
      background: var(--cyan);
      color: #03101f;
    }
    .mv-btn:disabled {
      opacity: 0.28;
      cursor: default;
      pointer-events: none;
    }

    /* iOS Page Dots */
    .page-dots {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 8px;
      margin: 22px 0 6px;
    }
    .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.28);
      border: none;
      cursor: pointer;
      transition: all 0.2s;
    }
    .dot.active {
      background: #ffffff;
      transform: scale(1.22);
    }

    /* Frosted Glass Floating iPhone Dock */
    .ios-dock-wrap {
      position: fixed;
      bottom: 16px;
      left: 0;
      right: 0;
      display: flex;
      justify-content: center;
      z-index: 50;
      pointer-events: none;
    }
    .ios-dock {
      pointer-events: auto;
      background: rgba(22, 34, 58, 0.62);
      backdrop-filter: blur(26px) saturate(160%);
      -webkit-backdrop-filter: blur(26px) saturate(160%);
      border: 1px solid rgba(255, 255, 255, 0.2);
      border-radius: 28px;
      padding: 11px 18px;
      display: flex;
      gap: 16px;
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.62);
    }
    .dock-item {
      position: relative;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-decoration: none;
      transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    body:not(.edit-mode) .dock-item:hover { transform: translateY(-7px) scale(1.12); }
    body:not(.edit-mode) .dock-item:active { transform: scale(0.92); }
    .dock-item .squircle { width: 58px; height: 58px; }
    .dock-move-bar {
      display: none;
      gap: 3px;
      margin-top: 4px;
    }
    body.edit-mode .dock-move-bar { display: flex; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <!-- Dynamic Island -->
  <div class="dynamic-island-wrap">
    <div class="dynamic-island" onclick="window.location.href='/'" title="Tap to open jarvis Voice HUD">
      <div style="display:flex; align-items:center; gap:9px;">
        <span class="di-pulse"></span>
        <span style="font-size:0.78rem; font-weight:700; letter-spacing:0.6px;">jarvis</span>
      </div>
      <span id="di-loc" style="font-size:0.74rem; color:var(--cyan); font-weight:600;">Ramona, CA</span>
      <span id="di-clock" style="font-size:0.76rem; font-weight:700; font-variant-numeric:tabular-nums;">--:--</span>
    </div>
  </div>

  <!-- Spotlight Search + Edit Layout Toggle -->
  <div class="spotlight-wrap">
    <input class="spotlight" id="spotlight-input" placeholder="Search" oninput="filterApps(this.value)" />
    <button class="edit-toggle-btn" id="edit-btn" onclick="toggleEditMode()">Edit Apps</button>
    <button class="edit-toggle-btn" id="reset-btn" style="display:none;" onclick="resetAppLayout()">Reset</button>
  </div>

  <!-- Swipeable / Paginated App Pages -->
  <div class="home-stage" id="home-stage">
    <div class="page-bar">
      <button class="page-nav-btn" id="prev-page-btn" onclick="renderPage(currentPage - 1)">&#9664; Prev</button>
      <div class="page-label" id="page-label">PAGE 1 &bull; jarvis CORE</div>
      <button class="page-nav-btn" id="next-page-btn" onclick="renderPage(currentPage + 1)">Next &#9654;</button>
    </div>
    <div class="ios-grid" id="ios-grid"></div>
    <div class="page-dots" id="page-dots"></div>
  </div>

  <!-- Frosted Bottom Dock -->
  <div class="ios-dock-wrap">
    <div class="ios-dock" id="ios-dock"></div>
  </div>

  <script>
    const APPS_PER_PAGE = 10;
    const ORDER_STORAGE_KEY = "jarvis_ios_app_order_v1";
    const DOCK_STORAGE_KEY = "jarvis_ios_dock_order_v1";

    function esc(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    function getJarvisAppSvg(href, fallbackText) {
      const m = {
        "/": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/></svg>`,
        "/comms": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>`,
        "/music": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/></svg>`,
        "/media": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 11v2"/></svg>`,
        "/settings": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.08a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.08a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1Z"/></svg>`,
        "/hoops": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3.6 9h16.8M3.6 15h16.8M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>`,
        "/focus": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9 2h6M12 2v3"/></svg>`,
        "/sketch": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 19l7-7 3 3-7 7-3-3Z"/><path d="m18 13-1.5-7.5L2 2l3.5 14.5L13 18l5-5Z"/><circle cx="11" cy="11" r="2"/></svg>`,
        "/periodic": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="2"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(30 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(-30 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(90 12 12)"/></svg>`,
        "/automations": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="7" height="6" rx="1.5"/><rect x="14" y="14" width="7" height="6" rx="1.5"/><path d="M10 7h4a2 2 0 0 1 2 2v5"/></svg>`,
        "/studio": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2.5"/><circle cx="8.5" cy="10" r="1.5"/><path d="m21 15-5-5L5 19"/></svg>`,
        "/academy": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12.5V17c0 1.7 2.7 3 6 3s6-1.3 6-3v-4.5"/></svg>`,
        "/tactical": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="8"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/><circle cx="12" cy="12" r="2"/></svg>`,
        "/holo": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Z"/><path d="M12 12 20 7.5M12 12v9M12 12 4 7.5"/></svg>`,
        "/vault": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="12" cy="12" r="3.5"/><path d="M12 8.5V6M15.5 12H18M12 15.5V18M8.5 12H6"/></svg>`,
        "/workbench": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/></svg>`,
        "/weather": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="9" r="4"/><path d="M12 2v2M5 9H3M21 9h-2M7 4 5.6 2.6M17 4l1.4-1.4"/><path d="M6 19h11a4 4 0 0 0 .5-7.97A5.5 5.5 0 0 0 6.8 12.5 3.5 3.5 0 0 0 6 19Z"/></svg>`,
        "/upgrade": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/></svg>`,
        "/builder": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L4 17v3h3l5.3-5.3a4 4 0 0 0 5.4-5.4l-2.2 2.2-2.1-2.1 2.3-2.1Z"/></svg>`,
        "/store": `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 7h12l1 13H5L6 7Z"/><path d="M9 7V5a3 3 0 0 1 6 0v2"/></svg>`
      };
      if (m[href]) return m[href];
      const h = String(href || fallbackText || "").toLowerCase();
      if (h.includes("focus")) return m["/focus"];
      if (h.includes("kanban")) return `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16M15 4v16"/></svg>`;
      if (h.includes("orbit") || h.includes("defense")) return `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2 4 7v6c0 5 3.4 9.4 8 10.5 4.6-1.1 8-5.5 8-10.5V7l-8-5Z"/><circle cx="12" cy="12" r="3"/></svg>`;
      if (h.includes("memory") || h.includes("matrix")) return `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><rect x="14" y="14" width="6" height="6" rx="1"/></svg>`;
      if (h.includes("unit") || h.includes("convert")) return `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M7 16V4m0 0L3 8m4-4 4 4M17 8v12m0 0 4-4m-4 4-4-4"/></svg>`;
      if (h.includes("synth") || h.includes("wave")) return `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12c2-6 4-6 6 0s4 6 6 0 4-6 6 0 2 6 2 0"/></svg>`;
      if (h.includes("prompt")) return `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/><circle cx="12" cy="12" r="3"/></svg>`;
      if (h.includes("decision")) return `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8 7.5 11 16M16 7.5 13 16"/></svg>`;
      return `<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15 9 22 9.5 16.8 14.2 18.4 21 12 17.3 5.6 21 7.2 14.2 2 9.5 9 9 12 2"/></svg>`;
    }

    const DEFAULT_DOCK = [
      { title: "Main HUD", href: "/", grad: "linear-gradient(135deg, #00f3ff, #0284c7)" },
      { title: "Comms", href: "/comms", grad: "linear-gradient(135deg, #22c55e, #15803d)" },
      { title: "App Store", href: "/store", grad: "linear-gradient(135deg, #2563eb, #1d4ed8)" },
      { title: "Settings", href: "/settings", grad: "linear-gradient(135deg, #64748b, #334155)" }
    ];

    const CORE_APPS = [
      { title: "Weather", href: "/weather", grad: "linear-gradient(135deg, #38bdf8, #0284c7)" },
      { title: "Media Deck", href: "/media", grad: "linear-gradient(135deg, #06b6d4, #3b82f6)" },
      { title: "Music", href: "/music", grad: "linear-gradient(135deg, #f43f5e, #e11d48)" },
      { title: "Studio", href: "/studio", grad: "linear-gradient(135deg, #ec4899, #8b5cf6)" },
      { title: "Hoops Random", href: "/hoops", grad: "linear-gradient(135deg, #f97316, #ea580c)" },
      { title: "Arc Focus", href: "/focus", grad: "linear-gradient(135deg, #10b981, #059669)" },
      { title: "Holo-Sketch", href: "/sketch", grad: "linear-gradient(135deg, #a855f7, #6366f1)" },
      { title: "Elements", href: "/periodic", grad: "linear-gradient(135deg, #0ea5e9, #2563eb)" },
      { title: "Automations", href: "/automations", grad: "linear-gradient(135deg, #8b5cf6, #ec4899)" },
      { title: "Tactical", href: "/tactical", grad: "linear-gradient(135deg, #f59e0b, #d97706)" },
      { title: "3D Holo", href: "/holo", grad: "linear-gradient(135deg, #00f3ff, #6366f1)" },
      { title: "Academy", href: "/academy", grad: "linear-gradient(135deg, #6366f1, #4338ca)" },
      { title: "Vault", href: "/vault", grad: "linear-gradient(135deg, #f59e0b, #b45309)" },
      { title: "Workbench", href: "/workbench", grad: "linear-gradient(135deg, #14b8a6, #0f766e)" },
      { title: "Page Forge", href: "/builder", grad: "linear-gradient(135deg, #ec4899, #be185d)" },
      { title: "Self-Upgrade", href: "/upgrade", grad: "linear-gradient(135deg, #eab308, #ca8a04)" },
      { title: "Game Builder", href: "/game-builder", grad: "linear-gradient(135deg, #00e5ff, #0284c7)" }
    ];

    let orderedGridApps = [];
    let orderedDockApps = [];
    let currentPage = 0;
    let editMode = false;

    function toggleEditMode(forceState) {
      editMode = typeof forceState === "boolean" ? forceState : !editMode;
      document.body.classList.toggle("edit-mode", editMode);
      const btn = document.getElementById("edit-btn");
      btn.textContent = editMode ? "Done" : "Edit Apps";
      btn.classList.toggle("active", editMode);
      document.getElementById("reset-btn").style.display = editMode ? "inline-block" : "none";
      renderDock();
      renderPage(currentPage);
    }

    function saveOrderState() {
      localStorage.setItem(ORDER_STORAGE_KEY, JSON.stringify(orderedGridApps.map(a => a.href)));
      localStorage.setItem(DOCK_STORAGE_KEY, JSON.stringify(orderedDockApps.map(a => a.href)));
    }

    function resetAppLayout() {
      localStorage.removeItem(ORDER_STORAGE_KEY);
      localStorage.removeItem(DOCK_STORAGE_KEY);
      initHomeScreen();
    }

    function moveGridApp(globalIdx, delta) {
      const targetIdx = globalIdx + delta;
      if (targetIdx < 0 || targetIdx >= orderedGridApps.length) return;
      const [moved] = orderedGridApps.splice(globalIdx, 1);
      orderedGridApps.splice(targetIdx, 0, moved);
      saveOrderState();
      const newPage = Math.floor(targetIdx / APPS_PER_PAGE);
      renderPage(newPage);
    }

    function moveDockApp(dockIdx, delta) {
      const targetIdx = dockIdx + delta;
      if (targetIdx < 0 || targetIdx >= orderedDockApps.length) return;
      const [moved] = orderedDockApps.splice(dockIdx, 1);
      orderedDockApps.splice(targetIdx, 0, moved);
      saveOrderState();
      renderDock();
    }

    function pinToDock(globalIdx) {
      if (orderedDockApps.length >= 5) {
        alert("Dock holds up to 5 apps. Remove one from the Dock first.");
        return;
      }
      const [app] = orderedGridApps.splice(globalIdx, 1);
      orderedDockApps.push(app);
      saveOrderState();
      renderDock();
      renderPage(currentPage);
    }

    function unpinFromDock(dockIdx) {
      if (orderedDockApps.length <= 1) return;
      const [app] = orderedDockApps.splice(dockIdx, 1);
      orderedGridApps.unshift(app);
      saveOrderState();
      renderDock();
      renderPage(0);
    }

    function updateDynamicIsland() {
      const now = new Date();
      document.getElementById("di-clock").textContent = now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
      fetch("/api/location").then(r => r.json()).then(d => {
        if (d.ok && d.location) document.getElementById("di-loc").textContent = d.location.name;
      }).catch(() => {});
    }

    function renderDock() {
      document.getElementById("ios-dock").innerHTML = orderedDockApps.map((app, idx) => `
        <div class="dock-item">
          <a href="${editMode ? 'javascript:void(0)' : esc(app.href)}" title="${esc(app.title)}">
            <div class="squircle" style="background:${app.grad};">${getJarvisAppSvg(app.href, app.title)}</div>
          </a>
          <div class="dock-move-bar">
            <button class="mv-btn" ${idx === 0 ? "disabled" : ""} onclick="moveDockApp(${idx}, -1)" title="Move Left">&#9664;</button>
            <button class="mv-btn" onclick="unpinFromDock(${idx})" title="Move to Home Grid">&#8593;</button>
            <button class="mv-btn" ${idx === orderedDockApps.length - 1 ? "disabled" : ""} onclick="moveDockApp(${idx}, 1)" title="Move Right">&#9654;</button>
          </div>
        </div>
      `).join("");
    }

    function renderPage(idx) {
      const totalPages = Math.max(1, Math.ceil(orderedGridApps.length / APPS_PER_PAGE));
      currentPage = Math.max(0, Math.min(totalPages - 1, idx));
      const start = currentPage * APPS_PER_PAGE;
      const slice = orderedGridApps.slice(start, start + APPS_PER_PAGE);

      document.getElementById("page-label").textContent = editMode
        ? `EDITING PAGE ${currentPage + 1} OF ${totalPages} ? USE ARROWS TO MOVE`
        : `HOME SCREEN ? PAGE ${currentPage + 1} OF ${totalPages}`;
      document.getElementById("prev-page-btn").disabled = currentPage === 0;
      document.getElementById("next-page-btn").disabled = currentPage >= totalPages - 1;

      document.getElementById("ios-grid").innerHTML = slice.map((app, localIdx) => {
        const globalIdx = start + localIdx;
        return `
          <div class="ios-app-slot">
            <a class="ios-app" href="${editMode ? 'javascript:void(0)' : esc(app.href)}">
              <div class="squircle" style="background:${app.grad};">${getJarvisAppSvg(app.href, app.title)}</div>
              <div class="app-name">${esc(app.title)}</div>
            </a>
            <div class="move-controls">
              <button class="mv-btn" ${globalIdx === 0 ? "disabled" : ""} onclick="moveGridApp(${globalIdx}, -1)" title="Move Earlier">&#9664;</button>
              <button class="mv-btn" onclick="pinToDock(${globalIdx})" title="Move to Bottom Dock">&#8595;</button>
              <button class="mv-btn" ${globalIdx === orderedGridApps.length - 1 ? "disabled" : ""} onclick="moveGridApp(${globalIdx}, 1)" title="Move Later">&#9654;</button>
            </div>
          </div>
        `;
      }).join("");

      document.getElementById("page-dots").innerHTML = Array.from({ length: totalPages }, (_, i) => `
        <button class="dot ${i === currentPage ? 'active' : ''}" onclick="renderPage(${i})" aria-label="Page ${i+1}"></button>
      `).join("");
    }

    function filterApps(q) {
      const term = q.trim().toLowerCase();
      if (!term) {
        renderPage(currentPage);
        return;
      }
      const all = [...orderedDockApps, ...orderedGridApps];
      const matches = all.filter(a => a.title.toLowerCase().includes(term) || a.href.toLowerCase().includes(term));
      document.getElementById("page-label").textContent = `SPOTLIGHT RESULTS (${matches.length})`;
      document.getElementById("ios-grid").innerHTML = matches.map(app => `
        <div class="ios-app-slot">
          <a class="ios-app" href="${esc(app.href)}">
            <div class="squircle" style="background:${app.grad};">${getJarvisAppSvg(app.href, app.title)}</div>
            <div class="app-name">${esc(app.title)}</div>
          </a>
        </div>
      `).join("");
    }

    async function initHomeScreen() {
      let uninstalled = [];
      try { uninstalled = JSON.parse(localStorage.getItem("jarvis_uninstalled_apps") || "[]"); } catch(e) {}

      let customApps = [];
      try {
        const res = await fetch("/api/custom-pages");
        const d = await res.json();
        if (d.ok && Array.isArray(d.pages)) {
          const grads = [
            "linear-gradient(135deg, #06b6d4, #2563eb)",
            "linear-gradient(135deg, #a855f7, #ec4899)",
            "linear-gradient(135deg, #10b981, #0d9488)",
            "linear-gradient(135deg, #f59e0b, #ea580c)"
          ];
          customApps = d.pages.map((cp, i) => ({
            title: cp.title || cp.slug,
            href: "/custom/" + cp.slug,
            grad: grads[i % grads.length]
          }));
        }
      } catch(e) {}

      const poolMap = new Map();
      [...DEFAULT_DOCK, ...CORE_APPS, ...customApps].forEach(a => {
        if (!uninstalled.includes(a.href)) poolMap.set(a.href, a);
      });

      let savedDockHrefs = null;
      let savedGridHrefs = null;
      try {
        savedDockHrefs = JSON.parse(localStorage.getItem(DOCK_STORAGE_KEY) || "null");
        savedGridHrefs = JSON.parse(localStorage.getItem(ORDER_STORAGE_KEY) || "null");
      } catch(e) {}

      const used = new Set();
      orderedDockApps = [];
      const dockSource = Array.isArray(savedDockHrefs) && savedDockHrefs.length ? savedDockHrefs : DEFAULT_DOCK.map(a => a.href);
      dockSource.forEach(href => {
        if (poolMap.has(href) && !used.has(href)) {
          orderedDockApps.push(poolMap.get(href));
          used.add(href);
        }
      });

      orderedGridApps = [];
      if (Array.isArray(savedGridHrefs)) {
        savedGridHrefs.forEach(href => {
          if (poolMap.has(href) && !used.has(href)) {
            orderedGridApps.push(poolMap.get(href));
            used.add(href);
          }
        });
      }
      poolMap.forEach((app, href) => {
        if (!used.has(href)) {
          orderedGridApps.push(app);
          used.add(href);
        }
      });

      renderDock();
      renderPage(0);
    }

    // Touch / Mouse Swipe between iOS pages (disabled while in Edit Mode)
    let startX = 0;
    const stage = document.getElementById("home-stage");
    stage.addEventListener("pointerdown", e => { startX = e.clientX; });
    stage.addEventListener("pointerup", e => {
      if (editMode) return;
      const dx = e.clientX - startX;
      if (dx < -55) renderPage(currentPage + 1);
      else if (dx > 55) renderPage(currentPage - 1);
    });

    updateDynamicIsland();
    setInterval(updateDynamicIsland, 15000);
    initHomeScreen();
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/store")
async def jarvis_ios_app_store_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // jarvis APP STORE</title>
  <style>
    :root {
      --bg: #030712;
      --panel: rgba(15, 25, 46, 0.78);
      --border: rgba(255, 255, 255, 0.14);
      --cyan: #00f3ff;
      --blue: #0a84ff;
      --text: #f8fafc;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", sans-serif;
      background:
        radial-gradient(circle at 18% 8%, rgba(10, 132, 255, 0.22), transparent 42%),
        radial-gradient(circle at 85% 22%, rgba(0, 243, 255, 0.16), transparent 44%),
        linear-gradient(180deg, #071126 0%, #030712 100%);
      color: var(--text);
      min-height: 100vh;
      padding-bottom: 64px;
    }
    .wrap { max-width: 980px; margin: 0 auto; padding: 24px 18px; display: flex; flex-direction: column; gap: 22px; }

    /* iOS Large Title Header */
    .store-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      flex-wrap: wrap;
      gap: 12px;
      padding-bottom: 10px;
      border-bottom: 1px solid var(--border);
    }
    .date-kicker { font-size: 0.75rem; font-weight: 700; letter-spacing: 1.4px; text-transform: uppercase; color: var(--muted); }
    .large-title { font-size: 2.1rem; font-weight: 800; letter-spacing: -0.5px; margin-top: 2px; }

    .search-box {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 9px 14px;
      color: var(--text);
      font-size: 0.9rem;
      width: 260px;
      outline: none;
    }
    .search-box:focus { border-color: var(--blue); }

    /* TODAY Hero Card */
    .today-hero {
      position: relative;
      border-radius: 24px;
      overflow: hidden;
      background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 48%, #0c4a6e 100%);
      border: 1px solid rgba(255, 255, 255, 0.18);
      padding: 28px 26px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 20px;
      box-shadow: 0 22px 48px rgba(0, 0, 0, 0.55);
    }
    .today-badge {
      display: inline-block;
      font-size: 0.72rem;
      font-weight: 800;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      color: #38bdf8;
      margin-bottom: 6px;
    }
    .today-title { font-size: 1.65rem; font-weight: 800; line-height: 1.18; max-width: 520px; }
    .today-sub { color: #cbd5e1; font-size: 0.92rem; margin-top: 8px; max-width: 520px; line-height: 1.45; }

    /* Category Pills */
    .cats { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; }
    .cat-pill {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 7px 15px;
      border-radius: 999px;
      font-size: 0.8rem;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.16s;
    }
    .cat-pill.active, .cat-pill:hover {
      background: var(--blue);
      border-color: var(--blue);
      color: #ffffff;
    }

    /* App Store List Rows */
    .section-head { font-size: 1.25rem; font-weight: 800; letter-spacing: -0.2px; }
    .app-rows {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(410px, 1fr));
      gap: 14px;
    }
    @media (max-width: 520px) { .app-rows { grid-template-columns: 1fr; } }

    .app-row {
      background: var(--panel);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 14px 16px;
      display: flex;
      align-items: center;
      gap: 14px;
      transition: transform 0.16s ease, border-color 0.16s ease;
    }
    .app-row:hover { transform: translateY(-2px); border-color: rgba(255, 255, 255, 0.3); }

    .squircle {
      width: 60px;
      height: 60px;
      min-width: 60px;
      border-radius: 22.5%;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #ffffff;
      position: relative;
      overflow: hidden;
      box-shadow: 0 8px 18px rgba(0, 0, 0, 0.42), inset 0 1px 1px rgba(255, 255, 255, 0.42);
    }
    .squircle::after {
      content: "";
      position: absolute;
      inset: 0;
      background: linear-gradient(160deg, rgba(255,255,255,0.28) 0%, rgba(255,255,255,0) 52%);
      pointer-events: none;
    }

    .app-meta { flex: 1; min-width: 0; }
    .app-title { font-size: 1rem; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .app-tagline { font-size: 0.8rem; color: var(--muted); margin-top: 2px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
    .app-cat-tag { font-size: 0.68rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; letter-spacing: 0.8px; margin-top: 4px; }

    /* iOS GET / OPEN Action Pills */
    .pill-group { display: flex; flex-direction: column; align-items: center; gap: 5px; }
    .ios-pill-btn {
      min-width: 76px;
      padding: 7px 16px;
      border-radius: 999px;
      font-size: 0.8rem;
      font-weight: 800;
      letter-spacing: 0.4px;
      text-transform: uppercase;
      border: none;
      cursor: pointer;
      text-align: center;
      text-decoration: none;
      transition: transform 0.14s, background 0.16s;
    }
    .ios-pill-btn:active { transform: scale(0.92); }
    .pill-open { background: rgba(255, 255, 255, 0.14); color: #38bdf8; }
    .pill-open:hover { background: rgba(56, 189, 248, 0.25); }
    .pill-get { background: var(--blue); color: #ffffff; }
    .pill-get:hover { background: #2563eb; }
    .remove-link { font-size: 0.68rem; color: var(--muted); background: none; border: none; cursor: pointer; text-decoration: underline; }
    .remove-link:hover { color: #f87171; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <!-- iOS App Store Header -->
    <div class="store-header">
      <div>
        <div class="date-kicker" id="store-date">jarvis ECOSYSTEM</div>
        <div class="large-title">App Store</div>
      </div>
      <input class="search-box" id="store-search" placeholder="Games, Apps, Forged Tools..." oninput="renderStore()" />
    </div>

    <!-- TODAY Featured Hero Banner -->
    <div class="today-hero">
      <div>
        <div class="today-badge">TODAY &bull; FEATURED RELEASE</div>
        <div class="today-title">jarvis Hoops Random &amp; Multi-Step Voice Automations</div>
        <div class="today-sub">Challenge jarvis on a chaotic physics basketball court with live round mutators, or build custom multi-step voice macros across all 19 jarvis hubs.</div>
      </div>
      <div style="display:flex; gap:12px; align-items:center;">
        <a href="/hoops" class="ios-pill-btn pill-get" style="padding:11px 22px; font-size:0.86rem;">Play Hoops</a>
        <a href="/automations" class="ios-pill-btn pill-open" style="padding:11px 20px; font-size:0.86rem;">Automations</a>
      </div>
    </div>

    <!-- Autonomous App Forge Control Strip -->
    <div style="background:rgba(15,25,46,0.85); border:1px solid rgba(0,243,255,0.28); border-radius:18px; padding:14px 18px; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px;">
      <div>
        <div style="font-size:0.72rem; font-weight:800; letter-spacing:1.4px; color:#00f3ff; text-transform:uppercase;">jarvis AUTONOMOUS APP FACTORY</div>
        <div id="forge-status-line" style="font-size:0.86rem; color:#e2f1ff; margin-top:2px;">Loading background forge telemetry...</div>
      </div>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button id="forge-toggle-btn" class="ios-pill-btn pill-open" onclick="toggleAutoForge()">Pause Auto-Forge</button>
        <button id="forge-now-btn" class="ios-pill-btn pill-get" onclick="forgeAppNow()">+ Forge App Now</button>
      </div>
    </div>

    <!-- Category Filter Pills -->
    <div class="cats" id="cat-pills">
      <button class="cat-pill active" onclick="setCat('ALL', this)">All Apps</button>
      <button class="cat-pill" onclick="setCat('GAMES', this)">Games</button>
      <button class="cat-pill" onclick="setCat('PRODUCTIVITY', this)">Productivity</button>
      <button class="cat-pill" onclick="setCat('CREATIVITY', this)">Creativity</button>
      <button class="cat-pill" onclick="setCat('UTILITIES', this)">Utilities</button>
      <button class="cat-pill" onclick="setCat('FORGED', this)">Forged Custom</button>
    </div>

    <div class="section-head" id="section-title">Essential jarvis Apps</div>
    <div class="app-rows" id="app-rows"></div>
  </div>

  <script>
    function esc(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    function getJarvisAppSvg(href, fallbackText) {
      const m = {
        "/": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/></svg>`,
        "/comms": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>`,
        "/music": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/></svg>`,
        "/media": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 11v2"/></svg>`,
        "/settings": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.08a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.08a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1Z"/></svg>`,
        "/hoops": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3.6 9h16.8M3.6 15h16.8M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>`,
        "/focus": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9 2h6M12 2v3"/></svg>`,
        "/sketch": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 19l7-7 3 3-7 7-3-3Z"/><path d="m18 13-1.5-7.5L2 2l3.5 14.5L13 18l5-5Z"/><circle cx="11" cy="11" r="2"/></svg>`,
        "/periodic": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="2"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(30 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(-30 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(90 12 12)"/></svg>`,
        "/automations": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="7" height="6" rx="1.5"/><rect x="14" y="14" width="7" height="6" rx="1.5"/><path d="M10 7h4a2 2 0 0 1 2 2v5"/></svg>`,
        "/studio": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2.5"/><circle cx="8.5" cy="10" r="1.5"/><path d="m21 15-5-5L5 19"/></svg>`,
        "/academy": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12.5V17c0 1.7 2.7 3 6 3s6-1.3 6-3v-4.5"/></svg>`,
        "/tactical": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="8"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/><circle cx="12" cy="12" r="2"/></svg>`,
        "/holo": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Z"/><path d="M12 12 20 7.5M12 12v9M12 12 4 7.5"/></svg>`,
        "/vault": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="12" cy="12" r="3.5"/><path d="M12 8.5V6M15.5 12H18M12 15.5V18M8.5 12H6"/></svg>`,
        "/workbench": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/></svg>`,
        "/weather": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="9" r="4"/><path d="M12 2v2M5 9H3M21 9h-2M7 4 5.6 2.6M17 4l1.4-1.4"/><path d="M6 19h11a4 4 0 0 0 .5-7.97A5.5 5.5 0 0 0 6.8 12.5 3.5 3.5 0 0 0 6 19Z"/></svg>`,
        "/upgrade": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/></svg>`,
        "/builder": `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L4 17v3h3l5.3-5.3a4 4 0 0 0 5.4-5.4l-2.2 2.2-2.1-2.1 2.3-2.1Z"/></svg>`
      };
      if (m[href]) return m[href];
      const h = String(href || fallbackText || "").toLowerCase();
      if (h.includes("focus")) return m["/focus"];
      if (h.includes("kanban")) return `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16M15 4v16"/></svg>`;
      if (h.includes("orbit") || h.includes("defense")) return `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2 4 7v6c0 5 3.4 9.4 8 10.5 4.6-1.1 8-5.5 8-10.5V7l-8-5Z"/><circle cx="12" cy="12" r="3"/></svg>`;
      if (h.includes("memory") || h.includes("matrix")) return `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><rect x="14" y="14" width="6" height="6" rx="1"/></svg>`;
      if (h.includes("unit") || h.includes("convert")) return `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M7 16V4m0 0L3 8m4-4 4 4M17 8v12m0 0 4-4m-4 4-4-4"/></svg>`;
      if (h.includes("synth") || h.includes("wave")) return `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12c2-6 4-6 6 0s4 6 6 0 4-6 6 0 2 6 2 0"/></svg>`;
      if (h.includes("prompt")) return `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/><circle cx="12" cy="12" r="3"/></svg>`;
      if (h.includes("decision")) return `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8 7.5 11 16M16 7.5 13 16"/></svg>`;
      return `<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15 9 22 9.5 16.8 14.2 18.4 21 12 17.3 5.6 21 7.2 14.2 2 9.5 9 9 12 2"/></svg>`;
    }

    const SYSTEM_CATALOG = [
      { title: "jarvis Hoops Random", href: "/hoops", tagline: "1v1 chaos physics basketball with random round mutators", category: "GAMES", grad: "linear-gradient(135deg, #f97316, #ea580c)" },
      { title: "Automations", href: "/automations", tagline: "Multi-step voice macro & protocol builder across all hubs", category: "PRODUCTIVITY", grad: "linear-gradient(135deg, #8b5cf6, #ec4899)" },
      { title: "Arc Focus Timer", href: "/focus", tagline: "Deep-work Pomodoro reactor timer with session tracking", category: "PRODUCTIVITY", grad: "linear-gradient(135deg, #10b981, #059669)" },
      { title: "Holo-Sketchpad", href: "/sketch", tagline: "Neon blueprint drawing canvas with symmetry & PNG export", category: "CREATIVITY", grad: "linear-gradient(135deg, #a855f7, #6366f1)" },
      { title: "Element Explorer", href: "/periodic", tagline: "Interactive periodic table, atomic specs & jarvis alloys", category: "UTILITIES", grad: "linear-gradient(135deg, #0ea5e9, #2563eb)" },
      { title: "Media Deck", href: "/media", tagline: "Ambient soundscapes, HUD SFX board & synthesizer", category: "CREATIVITY", grad: "linear-gradient(135deg, #06b6d4, #3b82f6)" },
      { title: "Weather Radar", href: "/weather", tagline: "Live multi-day forecast & atmospheric telemetry", category: "UTILITIES", grad: "linear-gradient(135deg, #38bdf8, #0284c7)" },
      { title: "Tactical Ops", href: "/tactical", tagline: "Global threat radar, satellite coordinates & defense grid", category: "UTILITIES", grad: "linear-gradient(135deg, #f59e0b, #d97706)" },
      { title: "3D Holo-Lab", href: "/holo", tagline: "Interactive 3D wireframe & Quantum Core CAD inspection", category: "CREATIVITY", grad: "linear-gradient(135deg, #00f3ff, #6366f1)" },
      { title: "Page Forge", href: "/builder", tagline: "AI-powered custom web app generator for jarvis OS", category: "PRODUCTIVITY", grad: "linear-gradient(135deg, #ec4899, #be185d)" },
      { title: "Workbench", href: "/workbench", tagline: "Live code sandbox, JSON formatter & developer console", category: "UTILITIES", grad: "linear-gradient(135deg, #14b8a6, #0f766e)" },
      { title: "Academy", href: "/academy", tagline: "Interactive STEM, physics & AI engineering briefings", category: "PRODUCTIVITY", grad: "linear-gradient(135deg, #6366f1, #4338ca)" },
      { title: "Music Deck", href: "/music", tagline: "Workshop audio playlists & harmonic frequency player", category: "CREATIVITY", grad: "linear-gradient(135deg, #f43f5e, #e11d48)" },
      { title: "Studio", href: "/studio", tagline: "Visual media synthesizer & holographic frame studio", category: "CREATIVITY", grad: "linear-gradient(135deg, #ec4899, #8b5cf6)" },
      { title: "Vault", href: "/vault", tagline: "Encrypted jarvis schematics, keys & secure archives", category: "UTILITIES", grad: "linear-gradient(135deg, #f59e0b, #b45309)" },
      { title: "Settings", href: "/settings", tagline: "Armor themes, GPS coordinates, voice & system controls", category: "UTILITIES", grad: "linear-gradient(135deg, #64748b, #334155)" }
    ];

    let fullCatalog = [...SYSTEM_CATALOG];
    let activeCat = "ALL";

    function getUninstalled() {
      try { return JSON.parse(localStorage.getItem("jarvis_uninstalled_apps") || "[]"); } catch(e) { return []; }
    }
    function setUninstalled(arr) {
      localStorage.setItem("jarvis_uninstalled_apps", JSON.stringify(arr));
    }
    function installApp(href) {
      const list = getUninstalled().filter(x => x !== href);
      setUninstalled(list);
      renderStore();
    }
    function uninstallApp(href) {
      const list = getUninstalled();
      if (!list.includes(href)) list.push(href);
      setUninstalled(list);
      renderStore();
    }

    function setCat(cat, btn) {
      activeCat = cat;
      document.querySelectorAll(".cat-pill").forEach(b => b.classList.remove("active"));
      if (btn) btn.classList.add("active");
      document.getElementById("section-title").textContent = cat === "ALL" ? "Essential jarvis Apps" : cat + " Apps";
      renderStore();
    }

    function renderStore() {
      const q = document.getElementById("store-search").value.trim().toLowerCase();
      const uninstalled = getUninstalled();
      const filtered = fullCatalog.filter(item => {
        const matchCat = activeCat === "ALL" || item.category === activeCat;
        const matchQ = !q || item.title.toLowerCase().includes(q) || item.tagline.toLowerCase().includes(q) || item.category.toLowerCase().includes(q);
        return matchCat && matchQ;
      });

      document.getElementById("app-rows").innerHTML = filtered.map(item => {
        const isUninstalled = uninstalled.includes(item.href);
        const actionHtml = isUninstalled
          ? `<button class="ios-pill-btn pill-get" onclick="installApp('${esc(item.href)}')">Get</button>`
          : `<a class="ios-pill-btn pill-open" href="${esc(item.href)}">Open</a>
             <button class="remove-link" onclick="uninstallApp('${esc(item.href)}')">Remove</button>`;

        return `
          <div class="app-row">
            <div class="squircle" style="background:${item.grad};">${getJarvisAppSvg(item.href, item.title)}</div>
            <div class="app-meta">
              <div class="app-title">${esc(item.title)}</div>
              <div class="app-tagline">${esc(item.tagline)}</div>
              <div class="app-cat-tag">${esc(item.category)}</div>
            </div>
            <div class="pill-group">${actionHtml}</div>
          </div>
        `;
      }).join("");
    }

    async function loadStoreCatalog() {
      const d = new Date();
      document.getElementById("store-date").textContent = d.toLocaleDateString([], { weekday: "long", month: "long", day: "numeric" }).toUpperCase();

      try {
        const res = await fetch("/api/custom-pages");
        const data = await res.json();
        if (data.ok && Array.isArray(data.pages)) {
          const grads = [
            "linear-gradient(135deg, #06b6d4, #2563eb)",
            "linear-gradient(135deg, #a855f7, #ec4899)",
            "linear-gradient(135deg, #10b981, #0d9488)",
            "linear-gradient(135deg, #f59e0b, #ea580c)"
          ];
          const forged = data.pages.map((cp, i) => ({
            title: cp.title || cp.slug,
            href: "/custom/" + cp.slug,
            tagline: cp.prompt || "Custom forged jarvis OS web application",
            category: "FORGED",
            grad: grads[i % grads.length]
          }));
          fullCatalog = [...SYSTEM_CATALOG, ...forged];
        }
      } catch(e) {}
      renderStore();
    }

    let forgeEnabled = true;

    async function refreshForgeBanner() {
      try {
        const r = await fetch("/api/auto-forge");
        const d = await r.json();
        if (d.ok && d.config) {
          forgeEnabled = !!d.config.enabled;
          const btn = document.getElementById("forge-toggle-btn");
          if (btn) btn.textContent = forgeEnabled ? "Auto-Forge: ON" : "Auto-Forge: OFF";
          const line = document.getElementById("forge-status-line");
          if (line) {
            const last = d.config.last_forged ? ` ? Latest: ${d.config.last_forged}` : "";
            line.textContent = `Status: ${d.config.status} (${d.config.total_auto_built || 0} auto-built, every ${d.config.interval_minutes || 15}m)${last}`;
          }
        }
      } catch(e) {}
    }

    async function toggleAutoForge() {
      const r = await fetch("/api/auto-forge/toggle", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ enabled: !forgeEnabled })
      });
      await refreshForgeBanner();
    }

    async function forgeAppNow() {
      const btn = document.getElementById("forge-now-btn");
      const line = document.getElementById("forge-status-line");
      if (btn) { btn.disabled = true; btn.textContent = "Forging..."; }
      if (line) line.textContent = "Jarvis is writing and compiling a new app in the background...";
      try {
        const r = await fetch("/api/auto-forge/now", { method: "POST" });
        const d = await r.json();
        await loadStoreCatalog();
        await refreshForgeBanner();
      } finally {
        if (btn) { btn.disabled = false; btn.textContent = "+ Forge App Now"; }
      }
    }

    loadStoreCatalog();
    refreshForgeBanner();
    setInterval(refreshForgeBanner, 20000);
  </script>

</html>"""
    return HTMLResponse(html)

@app.get("/upgrade")
async def upgrade_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // SELF-UPGRADE LAB</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.94);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --green: #22c55e;
      --red: #ef4444;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: radial-gradient(circle at 50% 8%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    main {
      flex: 1;
      display: grid;
      grid-template-columns: 390px 1fr;
      gap: 18px;
      padding: 18px 24px;
      max-width: 1520px;
      width: 100%;
      margin: 0 auto;
    }
    @media (max-width: 960px) { main { grid-template-columns: 1fr; } }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45);
    }
    h2 { font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1.5px; color: var(--muted); }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid var(--border);
      color: var(--cyan);
      padding: 7px 14px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.83rem;
      transition: all 0.18s;
    }
    .btn:hover { background: rgba(0, 243, 255, 0.24); }
    .btn-amber { border-color: rgba(255, 174, 0, 0.5); color: var(--amber); background: rgba(255, 174, 0, 0.12); }
    .btn-green { border-color: rgba(34, 197, 94, 0.55); color: #86efac; background: rgba(34, 197, 94, 0.16); font-weight: 700; }
    .btn-red { border-color: rgba(239, 68, 68, 0.55); color: #fca5a5; background: rgba(239, 68, 68, 0.14); }
    textarea {
      width: 100%;
      background: #020711;
      border: 1px solid rgba(0, 243, 255, 0.24);
      border-radius: 8px;
      padding: 11px;
      color: var(--text);
      font-family: inherit;
      font-size: 0.9rem;
      resize: vertical;
      outline: none;
    }
    textarea.code-area {
      font-family: "Cascadia Code", Consolas, monospace;
      font-size: 0.82rem;
      color: #a5f3fc;
      min-height: 175px;
    }
    .chip {
      font-size: 0.75rem;
      padding: 4px 9px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(0, 243, 255, 0.22);
      color: var(--muted);
      cursor: pointer;
    }
    .chip:hover { color: var(--cyan); border-color: var(--cyan); }
    .hist-item {
      background: rgba(3, 10, 22, 0.78);
      border: 1px solid rgba(0, 243, 255, 0.18);
      border-radius: 8px;
      padding: 10px;
      font-size: 0.82rem;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div id="upgrade-lock-screen" style="position:fixed; inset:0; z-index:9000; background:rgba(3,8,18,0.96); backdrop-filter:blur(12px); display:flex; align-items:center; justify-content:center; padding:20px;">
    <div class="card" style="max-width:400px; width:100%; border-color:rgba(255,174,0,0.55); text-align:center;">
      <div style="font-size:0.78rem; letter-spacing:2px; color:var(--amber);">RESTRICTED ARCHITECT ACCESS</div>
      <h2 style="font-size:1.1rem; color:var(--cyan);">SELF-UPGRADE CLEARANCE REQUIRED</h2>
      <p style="font-size:0.84rem; color:var(--muted);">Enter your authorization password to unlock core code modification.</p>
      <input type="password" id="lock-pass-input" placeholder="Enter clearance password..." onkeydown="if(event.key==='Enter') unlockUpgradeLab()" style="width:100%; background:#020711; border:1px solid var(--border); border-radius:8px; padding:10px 12px; color:var(--text); font-size:0.95rem; outline:none;" />
      <button class="btn btn-amber" style="width:100%; font-weight:700; padding:10px;" onclick="unlockUpgradeLab()">Authenticate</button>
      <div id="lock-error" style="font-size:0.82rem; color:var(--red); min-height:18px;"></div>
    </div>
  </div>
  <main id="upgrade-main" style="display:none;">
    <section class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h2>Self-Upgrade Architect</h2>
        <span id="core-stats" style="font-size:0.75rem; color:var(--cyan);">Scanning core...</span>
      </div>

      <textarea id="upgrade-prompt" rows="4" placeholder="Describe a new endpoint, voice command, UI widget, or improvement to add to jarvis_website.py..."></textarea>

      <div style="display:flex; flex-wrap:wrap; gap:6px;" id="upgrade-presets"></div>

      <div style="display:flex; gap:8px;">
        <button class="btn" id="propose-btn" style="flex:1; font-weight:700;" onclick="proposeUpgrade()">Architect Patch</button>
        <button class="btn btn-amber" onclick="dictateUpgrade()">Dictate</button>
      </div>

      <div style="display:flex; flex-wrap:wrap; gap:8px; justify-content:space-between; align-items:center; border-top:1px solid var(--border); padding-top:10px;">
        <button class="btn" onclick="changeUpgradePassword()">Change Password</button>
        <button class="btn btn-red" id="rollback-btn" onclick="rollbackUpgrade()" disabled>Rollback Last Patch</button>
      </div>

      <div id="upgrade-status" style="font-size:0.82rem; color:var(--amber);">Self-modification engine standing by.</div>

      <h2>Applied Upgrade Log</h2>
      <div id="upgrade-history" style="display:flex; flex-direction:column; gap:8px; max-height:240px; overflow-y:auto;"></div>
    </section>

    <section class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h2 id="proposal-title">Proposed Code Patch Blueprint</h2>
        <div style="display:flex; gap:8px; align-items:center;">
          <button class="btn btn-green" id="apply-btn" style="display:none;" onclick="applyUpgrade()">Verify Syntax & Apply Patch</button>
          <button class="btn btn-amber" id="restart-btn" onclick="restartJarvisServer()">Restart Server</button>
        </div>
      </div>

      <div id="proposal-summary" style="font-size:0.9rem; color:#cfe8ff; background:rgba(3,10,22,0.75); border:1px solid rgba(0,243,255,0.16); border-radius:8px; padding:12px;">
        Enter an upgrade idea on the left and click Architect Patch. jarvis will inspect Jarvis_website.py, generate a targeted diff, and validate Python syntax before writing.
      </div>

      <h2>Target Anchor Snippet (In Jarvis_website.py)</h2>
      <textarea id="target-box" class="code-area" placeholder="Exact existing code anchor will appear here..."></textarea>

      <h2>Replacement / Upgraded Code</h2>
      <textarea id="replacement-box" class="code-area" placeholder="Upgraded Python code will appear here..."></textarea>
    </section>
  </main>

  <script>
    let currentProposal = null;
    const PRESETS = [
      "Add a /api/ping health endpoint returning uptime and status",
      "Add a voice shortcut on / that says a motivational jarvis quote when I say 'inspire me'",
      "Add a /api/random-fact endpoint powered by Gemini"
    ];

    function esc(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    function renderPresets() {
      document.getElementById("upgrade-presets").innerHTML = PRESETS.map(p =>
        `<span class="chip" onclick="document.getElementById('upgrade-prompt').value='${p.replace(/'/g, "\\'")}'">${p}</span>`
      ).join("");
    }

    async function loadStatus() {
      try {
        const res = await fetch("/upgrade/status");
        const d = await res.json();
        if (!d.ok) return;
        document.getElementById("core-stats").textContent = `${d.file_name} (${d.line_count} lines / ${d.size_kb} KB)`;
        document.getElementById("rollback-btn").disabled = !d.has_backup;
        const hBox = document.getElementById("upgrade-history");
        const hist = d.history || [];
        hBox.innerHTML = hist.length ? hist.map(h => `
          <div class="hist-item">
            <div style="display:flex; justify-content:space-between;">
              <strong style="color:var(--cyan);">${esc(h.title)}</strong>
              <span style="color:var(--muted); font-size:0.74rem;">${esc(h.applied_at)}</span>
            </div>
            <div style="color:#cfe8ff; margin-top:4px;">${esc(h.summary)}</div>
          </div>
        `).join("") : `<div style="font-size:0.8rem; color:var(--muted);">No self-upgrades applied yet.</div>`;
      } catch (e) {}
    }

    async function proposeUpgrade() {
      const reqText = document.getElementById("upgrade-prompt").value.trim();
      if (!reqText) return;
      const btn = document.getElementById("propose-btn");
      const status = document.getElementById("upgrade-status");
      btn.disabled = true;
      btn.textContent = "Architecting...";
      status.textContent = "Analyzing Jarvis_website.py and drafting patch...";

      try {
        const res = await fetch("/upgrade/propose", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ request: reqText })
        });
        const d = await res.json();
        if (!d.ok) {
          status.textContent = "Error: " + (d.error || "Failed to generate patch.");
          return;
        }
        currentProposal = d;
        document.getElementById("proposal-title").textContent = "BLUEPRINT // " + d.title.toUpperCase();
        document.getElementById("proposal-summary").textContent = d.summary;
        document.getElementById("target-box").value = d.target_snippet || "";
        document.getElementById("replacement-box").value = d.replacement_snippet || "";
        document.getElementById("apply-btn").style.display = "inline-block";
        status.textContent = d.anchor_found
          ? "Anchor verified in Jarvis_website.py. Ready to apply."
          : "Warning: Anchor needs minor manual alignment before applying.";
      } catch (e) {
        status.textContent = "Network error contacting Jarvis";
      } finally {
        btn.disabled = false;
        btn.textContent = "Architect Patch";
      }
    }

    async function applyUpgrade() {
      const status = document.getElementById("upgrade-status");
      const btn = document.getElementById("apply-btn");
      btn.disabled = true;
      status.textContent = "Running py_compile syntax check and backing up Jarvis_website.py...";

      try {
        const res = await fetch("/upgrade/apply", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            title: (currentProposal && currentProposal.title) || "Custom Self-Upgrade",
            summary: document.getElementById("proposal-summary").textContent,
            target_snippet: document.getElementById("target-box").value,
            replacement_snippet: document.getElementById("replacement-box").value
          })
        });
        const d = await res.json();
        if (!d.ok) {
          status.textContent = d.error || "Patch aborted.";
          return;
        }
        status.textContent = "Upgrade applied & verified! Restart server on port 8090 to activate new routes.";
        new Audio("/tts/jarvis?text=" + encodeURIComponent("Self-upgrade patch compiled and written. Restart the server when you are ready to initialize.")).play().catch(() => {});
        loadStatus();
      } finally {
        btn.disabled = false;
      }
    }

    async function rollbackUpgrade() {
      const status = document.getElementById("upgrade-status");
      const res = await fetch("/upgrade/rollback", { method: "POST" });
      const d = await res.json();
      status.textContent = d.ok ? "Restored jarvis_website.py from .py.bak backup." : (d.error || "Rollback failed.");
      loadStatus();
    }

    async function restartJarvisServer() {
      const status = document.getElementById("upgrade-status");
      const btn = document.getElementById("restart-btn");
      if (btn) btn.disabled = true;
      status.textContent = "Validating syntax and cycling jarvis core server...";

      try {
        const res = await fetch("/upgrade/restart", { method: "POST" });
        const d = await res.json();
        if (!d.ok) {
          status.textContent = d.error || "Restart aborted.";
          if (btn) btn.disabled = false;
          return;
        }
        status.textContent = "Server cycling... waiting for port 8090 to come back online...";
        let attempts = 0;
        const pollTimer = setInterval(async () => {
          attempts++;
          try {
            const ping = await fetch("/upgrade/status", { cache: "no-store" });
            if (ping.ok) {
              clearInterval(pollTimer);
              status.textContent = "Core server back online. Reloading interface...";
              new Audio("/tts/jarvis?text=" + encodeURIComponent("Server restart complete. All upgrades are now live.")).play().catch(() => {});
              setTimeout(() => { window.location.reload(); }, 1200);
            }
          } catch (e) {}
          if (attempts >= 20) {
            clearInterval(pollTimer);
            status.textContent = "Restart triggered. Refresh the page if it does not reload automatically.";
            if (btn) btn.disabled = false;
          }
        }, 700);
      } catch (e) {
        status.textContent = "Could not reach restart endpoint.";
        if (btn) btn.disabled = false;
      }
    }

    function dictateUpgrade() {
      const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (!SpeechRec) return;
      const rec = new SpeechRec();
      rec.lang = "en-US";
      rec.onresult = e => {
        document.getElementById("upgrade-prompt").value = e.results[0][0].transcript;
      };
      rec.start();
    }

    let upgradePin = sessionStorage.getItem("Jarvis_upgrade_pin") || "";

    function authHeaders(extra = {}) {
      return Object.assign({ "X-Upgrade-Pin": upgradePin }, extra);
    }

    async function unlockUpgradeLab(silent = false) {
      const inp = document.getElementById("lock-pass-input");
      const err = document.getElementById("lock-error");
      const candidate = silent ? upgradePin : inp.value.trim();
      if (!candidate) {
        if (!silent) err.textContent = "Please enter your password.";
        return;
      }
      try {
        const res = await fetch("/upgrade/auth", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ password: candidate })
        });
        const d = await res.json();
        if (d.ok) {
          upgradePin = candidate;
          sessionStorage.setItem("jarvis_upgrade_pin", candidate);
          document.getElementById("upgrade-lock-screen").style.display = "none";
          document.getElementById("upgrade-main").style.display = "grid";
          loadStatus();
        } else {
          sessionStorage.removeItem("Jarvis_upgrade_pin");
          upgradePin = "";
          if (!silent) err.textContent = d.error || "Invalid password.";
        }
      } catch (e) {
        if (!silent) err.textContent = "Authentication check failed.";
      }
    }

    async function changeUpgradePassword() {
      const nextPin = window.prompt("Enter a new clearance password (at least 4 characters):");
      if (!nextPin || nextPin.trim().length < 4) return;
      const res = await fetch("/upgrade/change-password", {
        method: "POST",
        headers: authHeaders({ "Content-Type": "application/json" }),
        body: JSON.stringify({ new_password: nextPin.trim() })
      });
      const d = await res.json();
      if (d.ok) {
        upgradePin = nextPin.trim();
        sessionStorage.setItem("jarvis_upgrade_pin", upgradePin);
        document.getElementById("upgrade-status").textContent = "Clearance password updated.";
      } else {
        document.getElementById("upgrade-status").textContent = d.error || "Could not update password.";
      }
    }

    // Wrap fetch calls to /upgrade/* with X-Upgrade-Pin automatically
    const _origFetch = window.fetch.bind(window);
    window.fetch = function(url, opts = {}) {
      if (typeof url === "string" && url.startsWith("/upgrade/") && url !== "/upgrade/auth") {
        opts = Object.assign({}, opts);
        opts.headers = authHeaders(opts.headers || {});
      }
      return _origFetch(url, opts);
    };

    renderPresets();
    if (upgradePin) {
      unlockUpgradeLab(true);
    } else {
      document.getElementById("lock-pass-input").focus();
    }
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/weather")
async def weather_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // ATMOSPHERIC TELEMETRY</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.93);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: radial-gradient(circle at 50% 8%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    .wx-bar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      padding: 12px 24px;
      border-bottom: 1px solid var(--border);
      background: rgba(5, 13, 27, 0.9);
    }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid var(--border);
      color: var(--cyan);
      padding: 6px 13px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.82rem;
      transition: all 0.18s;
    }
    .btn:hover { background: rgba(0, 243, 255, 0.24); }
    .btn-amber { border-color: rgba(255, 174, 0, 0.5); color: var(--amber); background: rgba(255, 174, 0, 0.12); font-weight: 700; }
    input[type="text"] {
      background: rgba(3, 10, 22, 0.9);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 7px 11px;
      color: var(--text);
      outline: none;
      font-size: 0.85rem;
    }
    main {
      flex: 1;
      display: grid;
      grid-template-columns: 360px 1fr;
      gap: 18px;
      padding: 18px 24px;
      max-width: 1480px;
      width: 100%;
      margin: 0 auto;
    }
    @media (max-width: 940px) { main { grid-template-columns: 1fr; } }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45);
    }
    h2 { font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1.5px; color: var(--muted); }
    .hero-temp { font-size: 3.4rem; font-weight: 800; color: var(--cyan); line-height: 1; }
    .stat-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .stat-box {
      background: rgba(3, 10, 22, 0.78);
      border: 1px solid rgba(0, 243, 255, 0.18);
      border-radius: 8px;
      padding: 10px;
    }
    .stat-box span { display: block; font-size: 0.74rem; color: var(--muted); }
    .stat-box strong { font-size: 1.05rem; color: var(--text); }
    .daily-row {
      display: grid;
      grid-template-columns: 110px 1fr 70px 90px;
      align-items: center;
      padding: 9px 12px;
      background: rgba(3, 10, 22, 0.75);
      border: 1px solid rgba(0, 243, 255, 0.16);
      border-radius: 8px;
      font-size: 0.86rem;
    }
    canvas#hourly-chart {
      width: 100%;
      height: 220px;
      background: rgba(2, 8, 18, 0.88);
      border: 1px solid rgba(0, 243, 255, 0.22);
      border-radius: 10px;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wx-bar">
    <div style="display:flex; flex-wrap:wrap; align-items:center; gap:8px;">
      <strong style="color:var(--cyan); letter-spacing:1.5px; margin-right:6px;">ATMOSPHERIC TELEMETRY</strong>
      <button class="btn" onclick="loadWeather('Ramona, CA')">Ramona, CA</button>
      <button class="btn" onclick="loadWeather('New York')">New York</button>
      <button class="btn" onclick="loadWeather('London')">London</button>
      <button class="btn" onclick="loadWeather('Tokyo')">Tokyo</button>
    </div>
    <div style="display:flex; gap:8px; align-items:center;">
      <input type="text" id="city-search" placeholder="Search any city..." onkeydown="if(event.key==='Enter') searchCity()" />
      <button class="btn" onclick="searchCity()">Scan</button>
      <button class="btn btn-amber" onclick="speakBriefing()">Spoken Briefing</button>
    </div>
  </div>

  <main>
    <section class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h2 id="wx-loc">RAMONA, CA</h2>
        <span id="wx-coords" style="font-size:0.75rem; color:var(--muted);">33.04?N, 116.87?W</span>
      </div>
      <div style="display:flex; align-items:baseline; gap:14px;">
        <div class="hero-temp" id="wx-temp">--?F</div>
        <div>
          <div id="wx-cond" style="font-size:1.1rem; font-weight:600; color:var(--amber);">Scanning...</div>
          <div id="wx-feels" style="font-size:0.84rem; color:var(--muted);">Feels like --?F</div>
        </div>
      </div>

      <div class="stat-grid">
        <div class="stat-box"><span>HUMIDITY</span><strong id="wx-hum">--%</strong></div>
        <div class="stat-box"><span>WIND SPEED</span><strong id="wx-wind">-- mph</strong></div>
        <div class="stat-box"><span>PRESSURE</span><strong id="wx-press">-- hPa</strong></div>
        <div class="stat-box"><span>SENSOR STATUS</span><strong style="color:#86efac;">ONLINE</strong></div>
      </div>

      <div id="wx-status" style="font-size:0.8rem; color:var(--amber);">Acquiring satellite telemetry...</div>
    </section>

    <section class="card">
      <h2>18-Hour Temperature Curve & Precipitation Probability</h2>
      <canvas id="hourly-chart" width="820" height="220"></canvas>

      <h2>7-Day Extended Forecast</h2>
      <div id="daily-list" style="display:flex; flex-direction:column; gap:8px;"></div>
    </section>
  </main>

  <script>
    let currentWx = null;

    function searchCity() {
      const val = document.getElementById("city-search").value.trim();
      if (val) loadWeather(val);
    }

    async function loadWeather(city) {
      const status = document.getElementById("wx-status");
      status.textContent = "Querying meteorological array for " + city + "...";
      try {
        const res = await fetch("/weather/forecast?city=" + encodeURIComponent(city));
        const d = await res.json();
        if (!d.ok) {
          status.textContent = d.error || "Unable to retrieve telemetry.";
          return;
        }
        currentWx = d;
        document.getElementById("wx-loc").textContent = d.location.toUpperCase();
        document.getElementById("wx-coords").textContent = `${d.lat}?, ${d.lon}?`;
        document.getElementById("wx-temp").textContent = d.current.temp + "?F";
        document.getElementById("wx-cond").textContent = d.current.condition;
        document.getElementById("wx-feels").textContent = `Feels like ${d.current.feels_like}?F`;
        document.getElementById("wx-hum").textContent = d.current.humidity + "%";
        document.getElementById("wx-wind").textContent = d.current.wind_mph + " mph";
        document.getElementById("wx-press").textContent = d.current.pressure_hpa + " hPa";
        status.textContent = "Telemetry synchronized.";

        drawHourlyChart(d.hourly || []);
        renderDaily(d.daily || []);
      } catch (e) {
        status.textContent = "Atmospheric uplink error.";
      }
    }

    function drawHourlyChart(hourly) {
      const canvas = document.getElementById("hourly-chart");
      const ctx = canvas.getContext("2d");
      const W = canvas.width;
      const H = canvas.height;
      ctx.clearRect(0, 0, W, H);
      if (!hourly.length) return;

      const padL = 42, padR = 20, padT = 26, padB = 30;
      const plotW = W - padL - padR;
      const plotH = H - padT - padB;
      const temps = hourly.map(h => h.temp);
      const minT = Math.min(...temps) - 3;
      const maxT = Math.max(...temps) + 3;
      const span = Math.max(1, maxT - minT);

      // Subtle grid lines
      ctx.strokeStyle = "rgba(0, 243, 255, 0.12)";
      ctx.lineWidth = 1;
      for (let i = 0; i <= 3; i++) {
        const y = padT + (plotH * i) / 3;
        ctx.beginPath();
        ctx.moveTo(padL, y);
        ctx.lineTo(W - padR, y);
        ctx.stroke();
      }

      // Precipitation probability bars
      const stepX = plotW / Math.max(1, hourly.length - 1);
      hourly.forEach((h, i) => {
        if (h.precip > 0) {
          const x = padL + i * stepX;
          const barH = (h.precip / 100) * (plotH * 0.65);
          ctx.fillStyle = "rgba(56, 189, 248, 0.22)";
          ctx.fillRect(x - 6, padT + plotH - barH, 12, barH);
        }
      });

      // Temperature line
      ctx.strokeStyle = "#00f3ff";
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      hourly.forEach((h, i) => {
        const x = padL + i * stepX;
        const y = padT + plotH - ((h.temp - minT) / span) * plotH;
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      });
      ctx.stroke();

      // Points & labels
      ctx.font = "11px Segoe UI, sans-serif";
      ctx.textAlign = "center";
      hourly.forEach((h, i) => {
        const x = padL + i * stepX;
        const y = padT + plotH - ((h.temp - minT) / span) * plotH;
        ctx.fillStyle = "#ffae00";
        ctx.beginPath();
        ctx.arc(x, y, 3.2, 0, Math.PI * 2);
        ctx.fill();

        if (i % 2 === 0) {
          ctx.fillStyle = "#e2f1ff";
          ctx.fillText(h.temp + "?", x, y - 8);
          ctx.fillStyle = "#7aa2c4";
          ctx.fillText(h.time, x, H - 10);
        }
      });
    }

    function renderDaily(daily) {
      const box = document.getElementById("daily-list");
      box.innerHTML = daily.map(day => `
        <div class="daily-row">
          <strong style="color:var(--cyan);">${day.date}</strong>
          <span>${day.condition}</span>
          <span style="color:#38bdf8;">Rain ${day.precip}%</span>
          <span style="text-align:right;"><strong>${day.high}?</strong> / <span style="color:var(--muted);">${day.low}?</span></span>
        </div>
      `).join("");
    }

    function speakBriefing() {
      if (!currentWx) return;
      const c = currentWx.current;
      const today = (currentWx.daily && currentWx.daily[0]) || {};
      const text = `Atmospheric report for ${currentWx.location}. Currently ${c.temp} degrees Fahrenheit with ${c.condition.toLowerCase()}, humidity at ${c.humidity} percent, and winds at ${c.wind_mph} miles per hour. Today's high is ${today.high || c.temp} with a low of ${today.low || c.temp}.`;
      new Audio("/tts/jarvis?text=" + encodeURIComponent(text)).play().catch(() => {});
    }

    loadWeather(_get_active_location()["name"]);
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/workbench")
async def workbench_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // CODE WORKBENCH</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.94);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --green: #22c55e;
      --red: #ef4444;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: radial-gradient(circle at 50% 10%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    .wb-toolbar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      padding: 12px 22px;
      border-bottom: 1px solid var(--border);
      background: rgba(5, 13, 27, 0.9);
    }
    .wb-group { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid var(--border);
      color: var(--cyan);
      padding: 6px 13px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.82rem;
      transition: all 0.18s;
    }
    .btn:hover { background: rgba(0, 243, 255, 0.24); }
    .btn.active { background: var(--cyan); color: #03101f; font-weight: 700; }
    .btn-amber { border-color: rgba(255, 174, 0, 0.48); color: var(--amber); background: rgba(255, 174, 0, 0.1); }
    .btn-amber:hover { background: rgba(255, 174, 0, 0.22); }
    .btn-green { border-color: rgba(34, 197, 94, 0.5); color: #86efac; background: rgba(34, 197, 94, 0.14); font-weight: 700; }
    main {
      flex: 1;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      padding: 16px 22px;
      max-width: 1560px;
      width: 100%;
      margin: 0 auto;
    }
    @media (max-width: 960px) { main { grid-template-columns: 1fr; } }
    .pane {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      min-height: 620px;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45);
    }
    .pane-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.8rem;
      text-transform: uppercase;
      letter-spacing: 1.4px;
      color: var(--muted);
    }
    #code-editor {
      flex: 1;
      width: 100%;
      background: #020711;
      border: 1px solid rgba(0, 243, 255, 0.22);
      border-radius: 8px;
      padding: 14px;
      color: #a5f3fc;
      font-family: "Cascadia Code", "Fira Code", Consolas, monospace;
      font-size: 0.9rem;
      line-height: 1.5;
      resize: none;
      outline: none;
      tab-size: 4;
    }
    #code-editor:focus { border-color: var(--cyan); }
    #console-out {
      background: #020711;
      border: 1px solid rgba(0, 243, 255, 0.2);
      border-radius: 8px;
      padding: 12px;
      font-family: "Cascadia Code", Consolas, monospace;
      font-size: 0.84rem;
      line-height: 1.45;
      white-space: pre-wrap;
      overflow-y: auto;
      height: 250px;
      color: #e2f1ff;
    }
    #web-preview {
      width: 100%;
      height: 250px;
      border: 1px solid rgba(0, 243, 255, 0.25);
      border-radius: 8px;
      background: #ffffff;
      display: none;
    }
    .ai-box {
      flex: 1;
      background: rgba(3, 10, 22, 0.84);
      border: 1px solid rgba(255, 174, 0, 0.32);
      border-radius: 8px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      overflow-y: auto;
    }
    .ai-text {
      white-space: pre-wrap;
      font-size: 0.88rem;
      line-height: 1.52;
      color: #dbeafe;
      flex: 1;
      overflow-y: auto;
    }
    input[type="text"] {
      background: rgba(3, 10, 22, 0.9);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 6px 10px;
      color: var(--text);
      font-size: 0.82rem;
      outline: none;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wb-toolbar">
    <div class="wb-group">
      <strong style="color:var(--cyan); letter-spacing:1.5px; margin-right:6px;">CODE WORKBENCH</strong>
      <button class="btn active" id="lang-python" onclick="switchLang('python')">Python 3</button>
      <button class="btn" id="lang-web" onclick="switchLang('web')">HTML / CSS / JS</button>
      <button class="btn btn-green" id="run-btn" onclick="runCode()">Run Code (Ctrl+Enter)</button>
    </div>
    <div class="wb-group">
      <input type="text" id="ai-question" placeholder="Optional prompt for Jarvis.." style="width:220px;" />
      <button class="btn btn-amber" onclick="askAi('debug')">AI Debug</button>
      <button class="btn btn-amber" onclick="askAi('optimize')">Optimize</button>
      <button class="btn" onclick="askAi('explain')">Explain</button>
    </div>
  </div>

  <main>
    <section class="pane">
      <div class="pane-head">
        <span id="editor-label">SOURCE EDITOR // MAIN.PY</span>
        <div style="display:flex; gap:6px;">
          <button class="btn" style="padding:3px 9px; font-size:0.74rem;" onclick="loadStarter()">Reset Starter</button>
          <button class="btn" style="padding:3px 9px; font-size:0.74rem;" onclick="saveSnippetToVault()">Save to Vault</button>
        </div>
      </div>
      <textarea id="code-editor" spellcheck="false"></textarea>
    </section>

    <section class="pane">
      <div class="pane-head">
        <span id="output-label">EXECUTION CONSOLE // STDOUT</span>
        <span id="exec-meta" style="color:var(--amber);">Ready</span>
      </div>
      <pre id="console-out">Press Run Code (or Ctrl+Enter) to execute...</pre>
      <iframe id="web-preview" sandbox="allow-scripts allow-modals"></iframe>

      <div class="ai-box">
        <div class="pane-head">
          <span style="color:var(--amber);">jarvis AI DIAGNOSTICS & PATCH ENGINE</span>
          <button class="btn btn-green" id="apply-fix-btn" style="display:none; padding:3px 10px; font-size:0.75rem;" onclick="applySuggestedFix()">Apply Suggested Code</button>
        </div>
        <div class="ai-text" id="ai-explanation">Click AI Debug, Optimize, or Explain to analyze your code. If an error occurs during execution, jarvis automatically reads the traceback.</div>
      </div>
    </section>
  </main>

  <script>
    let currentLang = "python";
    let lastOutputLog = "";
    let pendingFixedCode = "";

    const STARTERS = {
      python: `import math

def arc_reactor_output(rings: int, efficiency: float = 0.94) -> float:
    base_mj = sum(math.pow(r, 2) * 12.5 for r in range(1, rings + 1))
    return round(base_mj * efficiency, 2)

for n in range(1, 6):
    print(f"Ring configuration {n}: {arc_reactor_output(n)} MJ/s")
`,
      web: `<!DOCTYPE html>
<html>
<head>
<style>
  body { margin: 0; background: #040b18; color: #00f3ff; font-family: system-ui, sans-serif; display: grid; place-items: center; height: 100vh; }
  .pulse { width: 110px; height: 110px; border-radius: 50%; border: 4px solid #00f3ff; box-shadow: 0 0 28px #00f3ff; display: grid; place-items: center; font-weight: 700; cursor: pointer; transition: transform 0.2s; }
  .pulse:hover { transform: scale(1.08); }
</style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="pulse" onclick="this.textContent = Math.floor(Math.random()*100) + '%'">CORE</div>

</html>`
    };

    const editor = document.getElementById("code-editor");

    editor.addEventListener("keydown", e => {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        runCode();
      } else if (e.key === "Tab") {
        e.preventDefault();
        const s = editor.selectionStart;
        const end = editor.selectionEnd;
        editor.value = editor.value.substring(0, s) + "    " + editor.value.substring(end);
        editor.selectionStart = editor.selectionEnd = s + 4;
      }
    });

    function switchLang(lang) {
      currentLang = lang;
      document.getElementById("lang-python").classList.toggle("active", lang === "python");
      document.getElementById("lang-web").classList.toggle("active", lang === "web");
      document.getElementById("editor-label").textContent = lang === "python" ? "SOURCE EDITOR // MAIN.PY" : "SOURCE EDITOR // INDEX.HTML";
      document.getElementById("output-label").textContent = lang === "python" ? "EXECUTION CONSOLE // STDOUT" : "LIVE SANDBOX VIEWPORT";
      document.getElementById("console-out").style.display = lang === "python" ? "block" : "none";
      document.getElementById("web-preview").style.display = lang === "web" ? "block" : "none";
      editor.value = STARTERS[lang];
      if (lang === "web") runCode();
    }

    function loadStarter() {
      editor.value = STARTERS[currentLang];
      if (currentLang === "web") runCode();
    }

    async function runCode() {
      const code = editor.value;
      const meta = document.getElementById("exec-meta");
      if (currentLang === "web") {
        document.getElementById("web-preview").srcdoc = code;
        lastOutputLog = "Rendered HTML/CSS/JS preview.";
        meta.textContent = "Preview Updated";
        return;
      }

      const out = document.getElementById("console-out");
      const btn = document.getElementById("run-btn");
      btn.disabled = true;
      meta.textContent = "Executing...";
      out.style.color = "#e2f1ff";
      out.textContent = "Running Python script...";

      try {
        const res = await fetch("/workbench/run-python", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ code })
        });
        const d = await res.json();
        let combined = "";
        if (d.stdout) combined += d.stdout;
        if (d.stderr) combined += (combined ? "\n--- STDERR ---\n" : "") + d.stderr;
        if (!combined) combined = "(Process finished with no console output)";
        lastOutputLog = combined;
        out.textContent = combined;
        out.style.color = d.ok ? "#86efac" : "#fca5a5";
        meta.textContent = d.ok ? `Exit 0 (${d.elapsed_ms || 0} ms)` : `Exit ${d.exit_code}`;
      } catch (e) {
        out.textContent = "Network error executing Python code.";
        meta.textContent = "Error";
      } finally {
        btn.disabled = false;
      }
    }

    async function askAi(action) {
      const expBox = document.getElementById("ai-explanation");
      const applyBtn = document.getElementById("apply-fix-btn");
      applyBtn.style.display = "none";
      pendingFixedCode = "";
      expBox.textContent = "Jarvis is inspecting your code and traceback...";

      try {
        const res = await fetch("/workbench/ai-assist", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            action,
            lang: currentLang,
            code: editor.value,
            output: lastOutputLog,
            question: document.getElementById("ai-question").value.trim()
          })
        });
        const d = await res.json();
        if (!d.ok) {
          expBox.textContent = "Diagnostic error: " + (d.error || "Unknown error");
          return;
        }
        expBox.textContent = d.explanation || "Analysis complete.";
        if (d.fixed_code) {
          pendingFixedCode = d.fixed_code;
          applyBtn.style.display = "inline-block";
        }
      } catch (e) {
        expBox.textContent = "Failed to reach jarvis AI diagnostics.";
      }
    }

    function applySuggestedFix() {
      if (!pendingFixedCode) return;
      editor.value = pendingFixedCode;
      document.getElementById("apply-fix-btn").style.display = "none";
      runCode();
    }

    async function saveSnippetToVault() {
      const title = window.prompt("Name for this code snippet in your Knowledge Vault:", currentLang.toUpperCase() + " Workbench Snippet");
      if (!title || !title.trim()) return;
      await fetch("/vault/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          title: title.trim(),
          tag: "CODE",
          body: editor.value
        })
      });
      document.getElementById("exec-meta").textContent = "Archived in Vault";
    }

    switchLang("python");
  </script>

</html>"""
    return HTMLResponse(html)


@app.get("/vault")
async def vault_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // KNOWLEDGE VAULT</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.92);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: radial-gradient(circle at 50% 10%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 14px 24px;
      border-bottom: 1px solid var(--border);
      background: rgba(4, 10, 22, 0.94);
    }
    .brand { font-size: 1.05rem; font-weight: 700; letter-spacing: 2px; color: var(--cyan); }
    .nav-links { display: flex; flex-wrap: wrap; gap: 8px; }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid var(--border);
      color: var(--cyan);
      padding: 7px 13px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.82rem;
      text-decoration: none;
    }
    .btn-amber { border-color: rgba(255, 174, 0, 0.45); color: var(--amber); background: rgba(255, 174, 0, 0.1); }
    main {
      flex: 1;
      display: grid;
      grid-template-columns: 370px 1fr;
      gap: 18px;
      padding: 18px 24px;
      max-width: 1460px;
      width: 100%;
      margin: 0 auto;
    }
    @media (max-width: 920px) { main { grid-template-columns: 1fr; } }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    h2 { font-size: 0.82rem; text-transform: uppercase; letter-spacing: 1.6px; color: var(--muted); }
    input[type="text"], textarea {
      width: 100%; background: rgba(3, 10, 22, 0.88); border: 1px solid var(--border);
      border-radius: 8px; padding: 10px; color: var(--text); font-family: inherit; outline: none;
    }
    textarea { min-height: 120px; resize: vertical; }
    .note-card {
      background: rgba(3, 10, 22, 0.78);
      border: 1px solid rgba(0, 243, 255, 0.22);
      border-radius: 10px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .note-body { white-space: pre-wrap; font-size: 0.9rem; line-height: 1.55; color: #cfe8ff; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <header>
    <div class="brand">jarvis // KNOWLEDGE VAULT</div>
    <div class="nav-links">
      <a class="btn" href="/">Main HUD</a>
      <a class="btn" href="/comms">Comms</a>
      <a class="btn" href="/music">Music</a>
      <a class="btn" href="/studio">Studio</a>
      <a class="btn" href="/academy">Academy</a>
      <a class="btn" href="/tactical">Tactical</a>
      <a class="btn" href="/holo">3D Holo</a>
    </div>
  </header>

  <main>
    <section class="card">
      <h2>AI Intelligence Dossier</h2>
      <input type="text" id="research-topic" placeholder="Topic to research & archive..." onkeydown="if(event.key==='Enter') runResearch()" />
      <button class="btn" id="research-btn" style="font-weight:700;" onclick="runResearch()">Compile & Archive Dossier</button>

      <div style="border-top:1px solid var(--border); padding-top:12px; margin-top:4px; display:flex; flex-direction:column; gap:10px;">
        <h2>Quick Manual Note</h2>
        <input type="text" id="note-title" placeholder="Note title..." />
        <textarea id="note-body" placeholder="Write or paste reference notes..."></textarea>
        <button class="btn btn-amber" onclick="saveManualNote()">Save To Vault</button>
      </div>
      <div id="vault-status" style="font-size:0.82rem; color:var(--amber);">Vault online.</div>
    </section>

    <section class="card">
      <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
        <h2>Archived Dossiers & Notes</h2>
        <input type="text" id="vault-search" placeholder="Search archive..." oninput="renderNotes()" style="max-width:260px;" />
      </div>
      <div id="notes-grid" style="display:flex; flex-direction:column; gap:12px; max-height:640px; overflow-y:auto;"></div>
    </section>
  </main>

  <script>
    let allNotes = [];

    function esc(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    async function fetchNotes() {
      const res = await fetch("/vault/notes");
      const data = await res.json();
      allNotes = data.notes || [];
      renderNotes();
    }

    function renderNotes() {
      const q = document.getElementById("vault-search").value.trim().toLowerCase();
      const filtered = q ? allNotes.filter(n => (n.title + " " + n.body).toLowerCase().includes(q)) : allNotes;
      const box = document.getElementById("notes-grid");
      if (!filtered.length) {
        box.innerHTML = `<div style="color:var(--muted); font-size:0.9rem;">No matching records in the vault.</div>`;
        return;
      }
      box.innerHTML = filtered.map(n => `
        <div class="note-card">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
              <span style="font-size:0.7rem; padding:2px 6px; border-radius:4px; background:rgba(0,243,255,0.15); color:var(--cyan); margin-right:8px;">${esc(n.tag || "NOTE")}</span>
              <strong style="font-size:1rem;">${esc(n.title)}</strong>
            </div>
            <div style="display:flex; gap:8px; align-items:center;">
              <span style="font-size:0.75rem; color:var(--muted);">${esc(n.created_at || "")}</span>
              <button class="btn btn-amber" style="padding:3px 8px; font-size:0.74rem;" onclick="deleteNote('${n.id}')">Delete</button>
            </div>
          </div>
          ${n.image_data && String(n.image_data).startsWith("data:image/") ? `<img src="${n.image_data}" style="max-width:340px; border-radius:8px; border:1px solid rgba(0,243,255,0.38); margin:4px 0;" />` : ""}
          <div class="note-body">${esc(n.body)}</div>
        </div>
      `).join("");
    }

    async function runResearch() {
      const inp = document.getElementById("research-topic");
      const topic = inp.value.trim();
      if (!topic) return;
      const btn = document.getElementById("research-btn");
      const status = document.getElementById("vault-status");
      btn.disabled = true;
      btn.textContent = "Compiling Dossier...";
      status.textContent = "Synthesizing intelligence report...";
      try {
        const res = await fetch("/vault/research", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ topic })
        });
        const data = await res.json();
        if (data.ok) {
          inp.value = "";
          status.textContent = "Dossier archived in Vault.";
          fetchNotes();
        } else {
          status.textContent = "Error: " + (data.error || "Failed.");
        }
      } finally {
        btn.disabled = false;
        btn.textContent = "Compile & Archive Dossier";
      }
    }

    async function saveManualNote() {
      const title = document.getElementById("note-title").value.trim();
      const body = document.getElementById("note-body").value.trim();
      if (!body) return;
      await fetch("/vault/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: title || "Field Note", body, tag: "NOTE" })
      });
      document.getElementById("note-title").value = "";
      document.getElementById("note-body").value = "";
      document.getElementById("vault-status").textContent = "Note saved to Vault.";
      fetchNotes();
    }

    async function deleteNote(id) {
      await fetch("/vault/notes/" + encodeURIComponent(id), { method: "DELETE" });
      fetchNotes();
    }

    fetchNotes();
  </script>

</html>"""
    return HTMLResponse(html)


@app.post("/academy/generate")
async def academy_generate(payload: dict):
    import re
    mode = str(payload.get("mode", "tutor")).strip().lower()
    content = str(payload.get("content", "")).strip()
    if not content:
        return {"ok": False, "error": "Please enter a topic, question, notes, or code snippet first."}

    try:
        if mode == "flashcards":
            prompt = (
                "You are Vision, the AI assistant for Jarvis, an encouraging, crystal-clear academic tutor. "
                "Create 6 to 8 concise, high-value study flashcards based on the user's topic or notes below. "
                "Output ONLY valid JSON in this exact format with no markdown fences or extra text: "
                '{"title": "Deck Title", "cards": [{"front": "Question or term", "back": "Clear, concise answer or definition"}]}\n\n'
                f"TOPIC OR NOTES:\n{content}"
            )
            resp = jarvis.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", (resp.text or "").strip(), flags=re.IGNORECASE)
            data = json.loads(raw)
            return {"ok": True, "mode": "flashcards", "data": data}

        elif mode == "quiz":
            prompt = (
                "You are Vision, the AI assistant for Jarvis, an encouraging academic tutor. "
                "Create a 5-question multiple-choice practice quiz based on the user's topic, notes, or code below. "
                "Each question must have 4 options (index 0 to 3), the integer answer_index, and a brief explanation. "
                "Output ONLY valid JSON in this exact format with no markdown fences or extra text: "
                '{"title": "Quiz Title", "questions": [{"q": "Question text", "options": ["A", "B", "C", "D"], "answer_index": 0, "explanation": "Why this is right"}]}\n\n'
                f"TOPIC OR NOTES:\n{content}"
            )
            resp = jarvis.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", (resp.text or "").strip(), flags=re.IGNORECASE)
            data = json.loads(raw)
            return {"ok": True, "mode": "quiz", "data": data}

        else:
            prompt = (
                "You are Vision, the AI assistant for Jarvis, a patient, sharp academic and coding tutor. "
                "Analyze the student's question, homework problem, notes, or code snippet below. "
                "Break the explanation into clear, numbered steps. If it is code, explain how it works, spot any bugs, and show clean improvements. "
                "Keep formatting clean with clear headings and bullet points.\n\n"
                f"STUDENT INPUT:\n{content}"
            )
            resp = jarvis.ai.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            return {"ok": True, "mode": "tutor", "reply": (resp.text or "").strip()}

    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@app.get("/academy")
async def academy_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // STUDY ACADEMY</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.92);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --green: #22c55e;
      --red: #ef4444;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: radial-gradient(circle at 50% 10%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 14px 24px;
      border-bottom: 1px solid var(--border);
      background: rgba(4, 10, 22, 0.94);
    }
    .brand {
      font-size: 1.05rem;
      font-weight: 700;
      letter-spacing: 2px;
      color: var(--cyan);
      text-shadow: 0 0 10px rgba(0, 243, 255, 0.45);
    }
    .nav-links { display: flex; flex-wrap: wrap; gap: 10px; }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid var(--border);
      color: var(--cyan);
      padding: 7px 14px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.84rem;
      letter-spacing: 0.5px;
      text-decoration: none;
      transition: all 0.2s;
    }
    .btn:hover { background: rgba(0, 243, 255, 0.24); box-shadow: 0 0 12px rgba(0, 243, 255, 0.3); }
    .btn.active { background: var(--cyan); color: #03101f; font-weight: 700; }
    .btn-amber { border-color: rgba(255, 174, 0, 0.45); color: var(--amber); background: rgba(255, 174, 0, 0.1); }
    .btn-amber:hover { background: rgba(255, 174, 0, 0.22); }
    main {
      flex: 1;
      display: grid;
      grid-template-columns: 380px 1fr;
      gap: 18px;
      padding: 18px 24px;
      max-width: 1460px;
      width: 100%;
      margin: 0 auto;
    }
    @media (max-width: 920px) { main { grid-template-columns: 1fr; } }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      box-shadow: 0 8px 30px rgba(0, 0, 0, 0.45);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    h2 {
      font-size: 0.82rem;
      text-transform: uppercase;
      letter-spacing: 1.6px;
      color: var(--muted);
    }
    .mode-tabs { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }
    textarea {
      width: 100%;
      min-height: 190px;
      resize: vertical;
      background: rgba(3, 10, 22, 0.88);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 11px;
      color: var(--text);
      font-family: inherit;
      font-size: 0.92rem;
      line-height: 1.45;
      outline: none;
    }
    textarea:focus { border-color: var(--cyan); }
    .presets { display: flex; flex-wrap: wrap; gap: 6px; }
    .chip {
      font-size: 0.75rem;
      padding: 4px 9px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(0, 243, 255, 0.22);
      color: var(--muted);
      cursor: pointer;
    }
    .chip:hover { color: var(--cyan); border-color: var(--cyan); }
    .status-line { font-size: 0.82rem; color: var(--amber); min-height: 18px; }
    .workspace-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 10px;
      border-bottom: 1px solid var(--border);
    }
    .tutor-output {
      white-space: pre-wrap;
      line-height: 1.6;
      font-size: 0.95rem;
      background: rgba(3, 10, 22, 0.72);
      border: 1px solid rgba(0, 243, 255, 0.16);
      border-radius: 10px;
      padding: 18px;
      flex: 1;
      overflow-y: auto;
      max-height: 600px;
    }
    .flashcard-stage {
      flex: 1;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 16px;
      padding: 14px;
    }
    .flashcard {
      width: 100%;
      max-width: 580px;
      min-height: 250px;
      background: linear-gradient(145deg, rgba(14, 34, 64, 0.95), rgba(5, 14, 28, 0.98));
      border: 1px solid var(--cyan);
      border-radius: 14px;
      padding: 28px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      text-align: center;
      cursor: pointer;
      box-shadow: 0 0 24px rgba(0, 243, 255, 0.18);
      transition: transform 0.18s;
    }
    .flashcard:hover { transform: translateY(-2px); }
    .flashcard-tag {
      font-size: 0.72rem;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      color: var(--amber);
      margin-bottom: 12px;
    }
    .flashcard-body { font-size: 1.2rem; line-height: 1.5; }
    .quiz-list {
      display: flex;
      flex-direction: column;
      gap: 16px;
      overflow-y: auto;
      max-height: 600px;
      padding-right: 4px;
    }
    .quiz-item {
      background: rgba(3, 10, 22, 0.78);
      border: 1px solid rgba(0, 243, 255, 0.2);
      border-radius: 10px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .quiz-opt {
      text-align: left;
      padding: 9px 12px;
      border-radius: 6px;
      border: 1px solid rgba(0, 243, 255, 0.25);
      background: rgba(255, 255, 255, 0.04);
      color: var(--text);
      cursor: pointer;
      font-size: 0.88rem;
    }
    .quiz-opt:hover { border-color: var(--cyan); background: rgba(0, 243, 255, 0.1); }
    .quiz-opt.correct { border-color: var(--green); background: rgba(34, 197, 94, 0.2); color: #bbf7d0; }
    .quiz-opt.wrong { border-color: var(--red); background: rgba(239, 68, 68, 0.2); color: #fecaca; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <header>
    <div class="brand">jarvis // STUDY ACADEMY</div>
    <div class="nav-links">
      <a class="btn" href="/">Main HUD</a>
      <a class="btn" href="/comms">Comms</a>
      <a class="btn" href="/music">Music</a>
      <a class="btn" href="/studio">Studio</a>
    </div>
  </header>

  <main>
    <section class="card">
      <h2>1. Learning Mode</h2>
      <div class="mode-tabs">
        <button class="btn active" id="tab-tutor" onclick="setAcademyMode('tutor')">Tutor</button>
        <button class="btn" id="tab-flashcards" onclick="setAcademyMode('flashcards')">Flashcards</button>
        <button class="btn" id="tab-quiz" onclick="setAcademyMode('quiz')">Quiz</button>
      </div>

      <h2>2. Topic, Notes, or Code</h2>
      <textarea id="academy-input" placeholder="Paste homework, study notes, a Python/JS snippet, or enter any topic..."></textarea>

      <div class="presets" id="academy-presets"></div>

      <div style="display:flex; gap:8px;">
        <button class="btn" style="flex:1; font-weight:700;" id="run-btn" onclick="runAcademy()">Launch Session</button>
        <button class="btn btn-amber" onclick="dictateAcademy()">Dictate</button>
      </div>

      <div class="status-line" id="academy-status">Ready to assist with your studies.</div>
    </section>

    <section class="card">
      <div class="workspace-header">
        <h2 id="workspace-title">Interactive Learning Workspace</h2>
        <button class="btn" id="read-aloud-btn" style="display:none;" onclick="readAloudSummary()">Read Aloud</button>
      </div>

      <div id="workspace-body" style="flex:1; display:flex; flex-direction:column;">
        <div class="tutor-output" style="color:var(--muted);">Select Tutor, Flashcards, or Quiz on the left and enter a topic or code snippet to begin.</div>
      </div>
    </section>
  </main>

  <script>
    let academyMode = "tutor";
    let cards = [];
    let cardIdx = 0;
    let cardFlipped = false;
    let lastSpokenText = "";

    const PRESETS = [
      "AP Biology: Cellular respiration & ATP synthesis",
      "Python list comprehensions and dictionary sorting",
      "World History: Causes of World War I",
      "Algebra 2: Solving quadratic equations step-by-step"
    ];

    function setAcademyMode(mode) {
      academyMode = mode;
      ["tutor", "flashcards", "quiz"].forEach(m => {
        document.getElementById("tab-" + m).classList.toggle("active", m === mode);
      });
    }

    function renderPresets() {
      document.getElementById("academy-presets").innerHTML = PRESETS.map(p =>
        `<span class="chip" onclick="document.getElementById('academy-input').value='${p.replace(/'/g, "\\'")}'">${p}</span>`
      ).join("");
    }

    function escapeHtml(str) {
      return String(str || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    async function runAcademy() {
      const content = document.getElementById("academy-input").value.trim();
      if (!content) return;
      const btn = document.getElementById("run-btn");
      const status = document.getElementById("academy-status");
      btn.disabled = true;
      btn.textContent = "Processing...";
      status.textContent = "Analyzing material and preparing workspace...";

      try {
        const res = await fetch("/academy/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ mode: academyMode, content })
        });
        const result = await res.json();
        if (!result.ok) {
          status.textContent = "Error: " + (result.error || "Failed to generate.");
          return;
        }

        if (result.mode === "flashcards") {
          cards = (result.data && result.data.cards) || [];
          cardIdx = 0;
          cardFlipped = false;
          document.getElementById("workspace-title").textContent = (result.data.title || "Flashcard Deck") + ` (${cards.length} cards)`;
          document.getElementById("read-aloud-btn").style.display = "none";
          renderFlashcard();
          status.textContent = "Flashcard deck ready. Click the card to flip.";
        } else if (result.mode === "quiz") {
          const qs = (result.data && result.data.questions) || [];
          document.getElementById("workspace-title").textContent = result.data.title || "Practice Quiz";
          document.getElementById("read-aloud-btn").style.display = "none";
          renderQuiz(qs);
          status.textContent = "Practice quiz generated.";
        } else {
          const reply = result.reply || "";
          lastSpokenText = reply;
          document.getElementById("workspace-title").textContent = "Step-by-Step Breakdown";
          document.getElementById("read-aloud-btn").style.display = "inline-block";
          document.getElementById("workspace-body").innerHTML = `<div class="tutor-output">${escapeHtml(reply)}</div>`;
          status.textContent = "Analysis complete.";
        }
      } catch (e) {
        status.textContent = "Network error while contacting Jarvis";
      } finally {
        btn.disabled = false;
        btn.textContent = "Launch Session";
      }
    }

    function renderFlashcard() {
      const box = document.getElementById("workspace-body");
      if (!cards.length) {
        box.innerHTML = `<div class="tutor-output">No cards returned. Try a broader topic.</div>`;
        return;
      }
      const c = cards[cardIdx];
      box.innerHTML = `
        <div class="flashcard-stage">
          <div style="font-size:0.82rem; color:var(--muted);">Card ${cardIdx + 1} of ${cards.length} (Click card to flip)</div>
          <div class="flashcard" onclick="flipCard()">
            <div class="flashcard-tag">${cardFlipped ? "ANSWER / DEFINITION" : "PROMPT / CONCEPT"}</div>
            <div class="flashcard-body">${escapeHtml(cardFlipped ? c.back : c.front)}</div>
          </div>
          <div style="display:flex; gap:10px;">
            <button class="btn" onclick="prevCard()">Previous</button>
            <button class="btn btn-amber" onclick="flipCard()">Flip Card</button>
            <button class="btn" onclick="shuffleCards()">Shuffle</button>
            <button class="btn" onclick="nextCard()">Next</button>
          </div>
        </div>`;
    }

    function flipCard() { cardFlipped = !cardFlipped; renderFlashcard(); }
    function nextCard() { if (!cards.length) return; cardIdx = (cardIdx + 1) % cards.length; cardFlipped = false; renderFlashcard(); }
    function prevCard() { if (!cards.length) return; cardIdx = (cardIdx - 1 + cards.length) % cards.length; cardFlipped = false; renderFlashcard(); }
    function shuffleCards() {
      cards.sort(() => Math.random() - 0.5);
      cardIdx = 0;
      cardFlipped = false;
      renderFlashcard();
    }

    function renderQuiz(questions) {
      const box = document.getElementById("workspace-body");
      if (!questions.length) {
        box.innerHTML = `<div class="tutor-output">No questions returned. Try again.</div>`;
        return;
      }
      box.innerHTML = `<div class="quiz-list">` + questions.map((item, qi) => `
        <div class="quiz-item" id="q-box-${qi}">
          <strong>${qi + 1}. ${escapeHtml(item.q)}</strong>
          ${(item.options || []).map((opt, oi) => `
            <button class="quiz-opt" onclick="checkQuizAnswer(${qi}, ${oi}, ${item.answer_index}, '${escapeHtml(item.explanation || "").replace(/'/g, "\\'")}')">${escapeHtml(opt)}</button>
          `).join("")}
          <div id="q-exp-${qi}" style="font-size:0.82rem; color:var(--amber); display:none;"></div>
        </div>
      `).join("") + `</div>`;
    }

    function checkQuizAnswer(qi, chosenIdx, correctIdx, explanation) {
      const box = document.getElementById("q-box-" + qi);
      const buttons = box.querySelectorAll(".quiz-opt");
      buttons.forEach((b, idx) => {
        b.disabled = true;
        if (idx === correctIdx) b.classList.add("correct");
        else if (idx === chosenIdx) b.classList.add("wrong");
      });
      const exp = document.getElementById("q-exp-" + qi);
      exp.style.display = "block";
      exp.textContent = (chosenIdx === correctIdx ? "Correct! " : "Not quite. ") + explanation;
    }

    async function readAloudSummary() {
      if (!lastSpokenText) return;
      const snippet = lastSpokenText.slice(0, 600);
      const audio = new Audio("/tts/jarvis?text=" + encodeURIComponent(snippet));
      audio.play().catch(() => {});
    }

    function dictateAcademy() {
      const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
      const status = document.getElementById("academy-status");
      if (!SpeechRec) { status.textContent = "Speech recognition unavailable in this browser."; return; }
      const rec = new SpeechRec();
      rec.lang = "en-US";
      status.textContent = "Listening for your study topic...";
      rec.onresult = e => {
        document.getElementById("academy-input").value = e.results[0][0].transcript;
        status.textContent = "Captured topic.";
      };
      rec.start();
    }

    renderPresets();
  </script>

</html>"""
    return HTMLResponse(html)

@app.get("/studio")
async def studio_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // FABRICATION STUDIO</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(10, 22, 42, 0.9);
      --border: rgba(0, 243, 255, 0.28);
      --cyan: #00f3ff;
      --amber: #ffae00;
      --text: #e2f1ff;
      --muted: #7aa2c4;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Segoe UI", system-ui, sans-serif;
      background: radial-gradient(circle at 50% 10%, #0b1f3a 0%, var(--bg) 72%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 14px 24px;
      border-bottom: 1px solid var(--border);
      background: rgba(4, 10, 22, 0.92);
    }
    .brand {
      font-size: 1.05rem;
      font-weight: 700;
      letter-spacing: 2px;
      color: var(--cyan);
      text-shadow: 0 0 10px rgba(0, 243, 255, 0.45);
    }
    .nav-links { display: flex; gap: 10px; }
    .btn {
      background: rgba(0, 243, 255, 0.12);
      border: 1px solid var(--border);
      color: var(--cyan);
      padding: 7px 14px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.84rem;
      letter-spacing: 0.5px;
      text-decoration: none;
      transition: all 0.2s;
    }
    .btn:hover { background: rgba(0, 243, 255, 0.24); box-shadow: 0 0 12px rgba(0, 243, 255, 0.3); }
    .btn.active { background: var(--cyan); color: #03101f; font-weight: 700; }
    .btn-amber { border-color: rgba(255, 174, 0, 0.45); color: var(--amber); background: rgba(255, 174, 0, 0.1); }
    .btn-amber:hover { background: rgba(255, 174, 0, 0.22); }
    main {
      flex: 1;
      display: grid;
      grid-template-columns: 360px 1fr;
      gap: 18px;
      padding: 18px 24px;
      max-width: 1460px;
      width: 100%;
      margin: 0 auto;
    }
    @media (max-width: 920px) { main { grid-template-columns: 1fr; } }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      box-shadow: 0 8px 30px rgba(0, 0, 0, 0.45);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    h2 {
      font-size: 0.82rem;
      text-transform: uppercase;
      letter-spacing: 1.6px;
      color: var(--muted);
    }
    .mode-tabs { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
    textarea {
      width: 100%;
      min-height: 150px;
      resize: vertical;
      background: rgba(3, 10, 22, 0.88);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 11px;
      color: var(--text);
      font-family: inherit;
      font-size: 0.92rem;
      line-height: 1.45;
      outline: none;
    }
    textarea:focus { border-color: var(--cyan); }
    .presets { display: flex; flex-wrap: wrap; gap: 6px; }
    .chip {
      font-size: 0.75rem;
      padding: 4px 9px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(0, 243, 255, 0.22);
      color: var(--muted);
      cursor: pointer;
    }
    .chip:hover { color: var(--cyan); border-color: var(--cyan); }
    .status-line { font-size: 0.82rem; color: var(--amber); min-height: 18px; }
    .preview-toolbar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      padding-bottom: 10px;
      border-bottom: 1px solid var(--border);
    }
    .toolbar-group { display: flex; flex-wrap: wrap; gap: 8px; }
    iframe {
      flex: 1;
      width: 100%;
      min-height: 540px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #02060d;
    }
    pre#code-view {
      display: none;
      flex: 1;
      min-height: 540px;
      max-height: 620px;
      overflow: auto;
      background: #02060d;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 14px;
      color: #9be7ff;
      font-size: 0.8rem;
      white-space: pre-wrap;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <header>
    <div class="brand">jarvis // FABRICATION STUDIO</div>
    <div class="nav-links">
      <a class="btn" href="/">Main HUD</a>
      <a class="btn" href="/comms">Comms</a>
      <a class="btn" href="/music">Music</a>
    </div>
  </header>

  <main>
    <section class="card">
      <h2>1. Select Output Mode</h2>
      <div class="mode-tabs">
        <button class="btn active" id="mode-app" onclick="setMode('app')">App Builder</button>
        <button class="btn" id="mode-video" onclick="setMode('video')">Video / Motion</button>
      </div>

      <h2>2. Describe What To Build</h2>
      <textarea id="prompt-input" placeholder="Describe an interactive app, game, or animated video scene..."></textarea>

      <div class="presets" id="preset-chips"></div>

      <div style="display:flex; gap:8px;">
        <button class="btn" style="flex:1; font-weight:700;" id="gen-btn" onclick="fabricate()">Fabricate</button>
        <button class="btn btn-amber" id="mic-btn" onclick="dictatePrompt()">Dictate</button>
      </div>

      <div class="status-line" id="status-line">Ready for specifications.</div>

      <div style="border-top:1px solid var(--border); padding-top:12px; margin-top:4px; display:flex; flex-direction:column; gap:8px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <h2>Saved Creations</h2>
          <span id="saved-count" style="font-size:0.75rem; color:var(--muted);">0</span>
        </div>
        <div id="saved-list" style="display:flex; flex-direction:column; gap:7px; max-height:240px; overflow-y:auto;"></div>
      </div>
    </section>

    <section class="card">
      <div class="preview-toolbar">
        <h2 id="preview-title">Live Sandbox Viewport</h2>
        <div class="toolbar-group">
          <button class="btn" id="video-pause-btn" style="display:none;" onclick="toggleVideoPause()">Pause / Play</button>
          <button class="btn btn-amber" id="record-btn" style="display:none;" onclick="recordWebM()">Export 5s Video (.webm)</button>
          <button class="btn" id="save-build-btn" onclick="saveCurrentBuild()" style="border-color:rgba(0,243,255,0.65); font-weight:700;">Save Build</button>
          <button class="btn" onclick="toggleCodeView()">Toggle Code</button>
          <button class="btn" onclick="downloadHtml()">Download .HTML</button>
        </div>
      </div>

      <iframe id="preview-frame" sandbox="allow-scripts allow-same-origin allow-forms allow-modals"></iframe>
      <pre id="code-view"></pre>

      <div id="refine-bar" style="display:none; gap:8px; align-items:center; padding-top:10px; border-top:1px solid var(--border);">
        <input type="text" id="refine-input" placeholder="Refine & Remix (e.g., 'Make it faster', 'Switch theme to crimson & gold', 'Add sound effects')..." onkeydown="if(event.key==='Enter') refineBuild()" style="flex:1; background:rgba(3,10,22,0.88); border:1px solid var(--border); border-radius:6px; padding:9px 12px; color:var(--text); outline:none;" />
        <button class="btn" id="refine-btn" onclick="refineBuild()" style="font-weight:700;">Apply Remix</button>
        <button class="btn btn-amber" onclick="dictateRefine()" title="Dictate Remix">Dictate</button>
        <button class="btn" id="undo-btn" onclick="undoBuild()" style="display:none;" title="Revert to previous version">Undo</button>
      </div>
    </section>
  </main>

  <script>
    let currentMode = "app";
    let generatedHtml = "";
    let htmlHistory = [];
    let showingCode = false;

    const PRESETS = {
      app: [
        "Retro neon space shooter game with score and lives",
        "Jarvis Labs Pomodoro focus timer with task list",
        "Scientific calculator with dark cyan HUD theme",
        "Interactive markdown note-taking scratchpad"
      ],
      video: [
        "Glowing blue jarvis Quantum Core core spinning with energy sparks",
        "Cyberpunk synthwave sunset with flying wireframe grid and stars",
        "Deep space nebula with orbiting planets and shooting comets",
        "Matrix-style digital cyan rain cascading over a dark circuit board"
      ]
    };

    function setMode(mode) {
      currentMode = mode;
      document.getElementById("mode-app").classList.toggle("active", mode === "app");
      document.getElementById("mode-video").classList.toggle("active", mode === "video");
      document.getElementById("video-pause-btn").style.display = mode === "video" ? "inline-block" : "none";
      document.getElementById("record-btn").style.display = mode === "video" ? "inline-block" : "none";
      document.getElementById("prompt-input").placeholder = mode === "app"
        ? "Describe an interactive web app, calculator, dashboard, or mini-game..."
        : "Describe a cinematic motion scene or animated visual to generate...";
      renderPresets();
    }

    function renderPresets() {
      const box = document.getElementById("preset-chips");
      box.innerHTML = PRESETS[currentMode].map(text =>
        `<span class="chip" onclick="usePreset('${text.replace(/'/g, "\\'")}')">${text}</span>`
      ).join("");
    }

    function usePreset(text) {
      document.getElementById("prompt-input").value = text;
    }

    async function fabricate() {
      const prompt = document.getElementById("prompt-input").value.trim();
      if (!prompt) return;
      const btn = document.getElementById("gen-btn");
      const status = document.getElementById("status-line");
      btn.disabled = true;
      btn.textContent = "Fabricating...";
      status.textContent = currentMode === "app"
        ? "Compiling application architecture..."
        : "Rendering procedural motion sequence...";

      try {
        const res = await fetch("/studio/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ mode: currentMode, prompt })
        });
        const data = await res.json();
        if (!data.ok) {
          status.textContent = "Error: " + (data.error || "Generation failed.");
        } else {
          if (generatedHtml) htmlHistory.push(generatedHtml);
          generatedHtml = data.html;
          document.getElementById("preview-frame").srcdoc = generatedHtml;
          document.getElementById("code-view").textContent = generatedHtml;
          document.getElementById("preview-title").textContent =
            (currentMode === "app" ? "App Preview // " : "Motion Viewport // ") + prompt.slice(0, 42);
          document.getElementById("refine-bar").style.display = "flex";
          document.getElementById("undo-btn").style.display = htmlHistory.length ? "inline-block" : "none";
          status.textContent = "Fabrication complete. Use Refine & Remix below to iterate.";
        }
      } catch (e) {
        status.textContent = "Network error while contacting Jarvis";
      } finally {
        btn.disabled = false;
        btn.textContent = "Fabricate";
      }
    }

    async function refineBuild() {
      const inp = document.getElementById("refine-input");
      const tweak = inp.value.trim();
      if (!tweak || !generatedHtml) return;
      const btn = document.getElementById("refine-btn");
      const status = document.getElementById("status-line");
      btn.disabled = true;
      btn.textContent = "Remixing...";
      status.textContent = "Applying iterative modifications...";

      try {
        const res = await fetch("/studio/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ mode: currentMode, prompt: tweak, existing_html: generatedHtml })
        });
        const data = await res.json();
        if (!data.ok) {
          status.textContent = "Error: " + (data.error || "Remix failed.");
        } else {
          htmlHistory.push(generatedHtml);
          generatedHtml = data.html;
          document.getElementById("preview-frame").srcdoc = generatedHtml;
          document.getElementById("code-view").textContent = generatedHtml;
          document.getElementById("undo-btn").style.display = "inline-block";
          inp.value = "";
          status.textContent = "Remix applied (Revision #" + htmlHistory.length + ").";
        }
      } catch (e) {
        status.textContent = "Network error while applying remix.";
      } finally {
        btn.disabled = false;
        btn.textContent = "Apply Remix";
      }
    }

    function undoBuild() {
      if (!htmlHistory.length) return;
      generatedHtml = htmlHistory.pop();
      document.getElementById("preview-frame").srcdoc = generatedHtml;
      document.getElementById("code-view").textContent = generatedHtml;
      document.getElementById("undo-btn").style.display = htmlHistory.length ? "inline-block" : "none";
      document.getElementById("status-line").textContent = "Reverted to previous revision.";
    }

    function dictateRefine() {
      const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
      const status = document.getElementById("status-line");
      if (!SpeechRec) {
        status.textContent = "Speech recognition is not supported in this browser.";
        return;
      }
      const rec = new SpeechRec();
      rec.lang = "en-US";
      status.textContent = "Listening for remix instructions...";
      rec.onresult = e => {
        const transcript = e.results[0][0].transcript;
        document.getElementById("refine-input").value = transcript;
        status.textContent = "Captured remix: " + transcript;
      };
      rec.onerror = () => { status.textContent = "Voice capture cancelled."; };
      rec.start();
    }

    function toggleCodeView() {
      showingCode = !showingCode;
      document.getElementById("preview-frame").style.display = showingCode ? "none" : "block";
      document.getElementById("code-view").style.display = showingCode ? "block" : "none";
    }

    function downloadHtml() {
      if (!generatedHtml) return;
      const blob = new Blob([generatedHtml], { type: "text/html" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = (currentMode === "app" ? "Jarvis_app_" : "Jarvis_motion_") + Date.now() + ".html";
      a.click();
    }

    function toggleVideoPause() {
      const win = document.getElementById("preview-frame").contentWindow;
      if (win && typeof win.togglePause === "function") win.togglePause();
    }

    function recordWebM() {
      const frame = document.getElementById("preview-frame");
      const canvas = frame.contentDocument && frame.contentDocument.querySelector("canvas");
      const status = document.getElementById("status-line");
      if (!canvas || !canvas.captureStream) {
        status.textContent = "Generate a Video / Motion scene first to export a .webm clip.";
        return;
      }
      const stream = canvas.captureStream(30);
      const recorder = new MediaRecorder(stream, { mimeType: "video/webm" });
      const chunks = [];
      recorder.ondataavailable = e => { if (e.data.size > 0) chunks.push(e.data); };
      recorder.onstop = () => {
        const blob = new Blob(chunks, { type: "video/webm" });
        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "Jarvis_video_" + Date.now() + ".webm";
        a.click();
        status.textContent = "5-second .webm video clip exported.";
      };
      status.textContent = "Recording 5-second video clip...";
      recorder.start();
      setTimeout(() => recorder.stop(), 5000);
    }

    function dictatePrompt() {
      const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
      const status = document.getElementById("status-line");
      if (!SpeechRec) {
        status.textContent = "Speech recognition is not supported in this browser.";
        return;
      }
      const rec = new SpeechRec();
      rec.lang = "en-US";
      status.textContent = "Listening for specifications...";
      rec.onresult = e => {
        const transcript = e.results[0][0].transcript;
        document.getElementById("prompt-input").value = transcript;
        status.textContent = "Captured: " + transcript;
      };
      rec.onerror = () => { status.textContent = "Voice capture cancelled."; };
      rec.start();
    }

    async function loadSavedCreations() {
      try {
        const res = await fetch("/studio/creations");
        const data = await res.json();
        const list = data.creations || [];
        document.getElementById("saved-count").textContent = list.length;
        const box = document.getElementById("saved-list");
        if (!list.length) {
          box.innerHTML = `<div style="font-size:0.8rem; color:var(--muted);">No saved builds yet. Fabricate something and click Save Build.</div>`;
          return;
        }
        box.innerHTML = list.map(it => {
          const badge = it.mode === "video" ? "MOTION" : "APP";
          return `<div style="background:rgba(255,255,255,0.04); border:1px solid rgba(0,243,255,0.18); border-radius:7px; padding:8px 10px; display:flex; flex-direction:column; gap:5px;">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
              <strong style="font-size:0.83rem; color:#fff; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">${escapeStudioHtml(it.title)}</strong>
              <span style="font-size:0.68rem; padding:2px 6px; border-radius:4px; background:rgba(0,243,255,0.14); color:var(--cyan);">${badge}</span>
            </div>
            <div style="font-size:0.72rem; color:var(--muted);">${escapeStudioHtml(it.created_at || "")}</div>
            <div style="display:flex; gap:6px; margin-top:2px;">
              <button class="btn" style="padding:3px 8px; font-size:0.74rem;" onclick="openSavedCreation('${it.id}')">Load</button>
              <a class="btn" style="padding:3px 8px; font-size:0.74rem;" href="/studio/launch/${it.id}" target="_blank">Launch</a>
              <button class="btn btn-amber" style="padding:3px 8px; font-size:0.74rem; margin-left:auto;" onclick="deleteSavedCreation('${it.id}')">Del</button>
            </div>
          </div>`;
        }).join("");
      } catch (e) {}
    }

    function escapeStudioHtml(str) {
      return String(str || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }

    async function saveCurrentBuild() {
      const status = document.getElementById("status-line");
      if (!generatedHtml) {
        status.textContent = "Fabricate an app or motion scene before saving.";
        return;
      }
      const defaultName = (document.getElementById("prompt-input").value.trim() || "jarvis Build").slice(0, 42);
      const title = window.prompt("Name for this saved creation:", defaultName);
      if (!title || !title.trim()) return;
      const res = await fetch("/studio/creations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          title: title.trim(),
          mode: currentMode,
          prompt: document.getElementById("prompt-input").value.trim(),
          html: generatedHtml
        })
      });
      const data = await res.json();
      if (data.ok) {
        status.textContent = "Saved '" + title.trim() + "' to your library.";
        loadSavedCreations();
      } else {
        status.textContent = "Save failed: " + (data.error || "Unknown error");
      }
    }

    async function openSavedCreation(id) {
      const status = document.getElementById("status-line");
      const res = await fetch("/studio/creations/" + encodeURIComponent(id));
      const data = await res.json();
      if (!data.ok || !data.creation) {
        status.textContent = "Could not load creation.";
        return;
      }
      const c = data.creation;
      setMode(c.mode === "video" ? "video" : "app");
      if (generatedHtml) htmlHistory.push(generatedHtml);
      generatedHtml = c.html;
      document.getElementById("prompt-input").value = c.prompt || c.title || "";
      document.getElementById("preview-frame").srcdoc = generatedHtml;
      document.getElementById("code-view").textContent = generatedHtml;
      document.getElementById("preview-title").textContent =
        (c.mode === "video" ? "Motion Viewport // " : "App Preview // ") + c.title;
      document.getElementById("refine-bar").style.display = "flex";
      document.getElementById("undo-btn").style.display = htmlHistory.length ? "inline-block" : "none";
      status.textContent = "Loaded '" + c.title + "' into viewport.";
    }

    async function deleteSavedCreation(id) {
      if (!window.confirm("Delete this saved creation?")) return;
      await fetch("/studio/creations/" + encodeURIComponent(id), { method: "DELETE" });
      loadSavedCreations();
    }

    setMode("app");
    loadSavedCreations();
  </script>

</html>"""
    return HTMLResponse(html)

@app.get("/api/yt_resolve")
async def api_yt_resolve(q: str = ""):
    vid = _resolve_embeddable_yt_id(q.strip()) if q.strip() else ""
    return {"ok": bool(vid), "video_id": vid}

_JARVIS_MUSIC_STATE = {
    "now_playing": "",
    "artist": "",
    "thumbnail": "",
    "duration": 0,
    "stream_url": "",
    "playing": False,
    "volume": 80,
    "queue": [],
    "shuffle": False,
    "repeat": "off",
}
print(
    f"[JARVIS BOOT] version={_JARVIS_DEPLOY_VERSION} "
    f"gemini_key={'SET' if os.environ.get('GEMINI_API_KEY') else 'MISSING'} "
    f"yt_dlp={'OK' if 'yt_dlp' in globals() else 'MISSING'}",
    flush=True,
)

import time as _jarvis_time
_JARVIS_BOOT_TIME = _jarvis_time.time()
_JARVIS_DEPLOY_VERSION = os.environ.get("RENDER_GIT_COMMIT", "local")[:7]

@app.get("/health")
async def jarvis_health():
    return {
        "ok": True,
        "version": _JARVIS_DEPLOY_VERSION,
        "uptime_sec": int(_jarvis_time.time() - _JARVIS_BOOT_TIME),
        "gemini_configured": bool(os.environ.get("GEMINI_API_KEY", "")),
    }

@app.get("/music/search")
async def jarvis_music_search(q: str = ""):
    q = (q or "").strip()
    if not q:
        return {"ok": True, "results": []}
    try:
        ydl_opts = {
            "quiet": True,
            "extract_flat": True,
            "noplaylist": True,
            "default_search": "ytsearch5",
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(q, download=False)
            entries = info.get("entries") or []
            results = []
            for e in entries[:5]:
                results.append({
                    "title": e.get("title", "Unknown"),
                    "uploader": e.get("uploader", ""),
                    "duration": e.get("duration") or 0,
                    "url": e.get("url") or e.get("webpage_url") or "",
                })
        return {"ok": True, "results": results}
    except Exception as e:
        return JSONResponse({"ok": False, "error": str(e)}, status_code=500)

@app.get("/music/state")
async def jarvis_music_state():
    return _JARVIS_MUSIC_STATE

@app.post("/music/control")
async def jarvis_music_control(request: Request):
    data = await request.json()
    action = (data.get("action") or "").lower()
    if action == "play":
        query = (data.get("query") or "").strip()
        if not query:
            return JSONResponse({"ok": False, "error": "No song query provided."}, status_code=400)
        try:
            ydl_opts = {
                "format": "bestaudio[ext=m4a]/bestaudio/best",
                "quiet": True,
                "noplaylist": True,
                "default_search": "ytsearch1",
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(query, download=False)
                entry = info["entries"][0] if "entries" in info else info
                _JARVIS_MUSIC_STATE["stream_url"] = entry["url"]
                _JARVIS_MUSIC_STATE["now_playing"] = entry.get("title", query)
                _JARVIS_MUSIC_STATE["playing"] = True
            return {"ok": True, **_JARVIS_MUSIC_STATE}
        except Exception as e:
            return JSONResponse({"ok": False, "error": str(e)}, status_code=500)
    elif action == "pause":
        _JARVIS_MUSIC_STATE["playing"] = False
        return {"ok": True, **_JARVIS_MUSIC_STATE}
    elif action == "resume":
        _JARVIS_MUSIC_STATE["playing"] = True
        return {"ok": True, **_JARVIS_MUSIC_STATE}
    elif action == "stop":
        _JARVIS_MUSIC_STATE.update({"now_playing": "", "stream_url": "", "playing": False})
        return {"ok": True, **_JARVIS_MUSIC_STATE}
    elif action == "volume":
        _JARVIS_MUSIC_STATE["volume"] = max(0, min(100, int(data.get("level", 80))))
        return {"ok": True, **_JARVIS_MUSIC_STATE}
    return JSONResponse({"ok": False, "error": f"Unknown action: {action}"}, status_code=400)

@app.get("/speak")
async def jarvis_speak(text: str = ""):
    from fastapi.responses import StreamingResponse
    import io
    try:
        import edge_tts
        clean_text = (text or "").strip()[:500]
        if not clean_text:
            return JSONResponse({"ok": False, "error": "Empty text"}, status_code=400)
        communicate = edge_tts.Communicate(clean_text, "en-GB-RyanNeural")
        audio_bytes = bytearray()
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_bytes.extend(chunk["data"])
        return StreamingResponse(io.BytesIO(audio_bytes), media_type="audio/mpeg")
    except Exception as e:
        print(f"TTS ERROR: {e}", flush=True)
        return JSONResponse({"ok": False, "error": str(e)}, status_code=500)

@app.get("/music/proxy")
async def jarvis_music_proxy():
    from fastapi.responses import StreamingResponse
    import urllib.request
    stream_url = _JARVIS_MUSIC_STATE.get("stream_url", "")
    if not stream_url:
        return JSONResponse({"ok": False, "error": "No active stream"}, status_code=404)
    try:
        req = urllib.request.Request(stream_url, headers={"User-Agent": "Mozilla/5.0"})
        upstream = urllib.request.urlopen(req, timeout=15)
        def iter_chunks():
            while True:
                chunk = upstream.read(65536)
                if not chunk:
                    break
                yield chunk
        return StreamingResponse(iter_chunks(), media_type="audio/mp4")
    except Exception as e:
        print(f"MUSIC PROXY ERROR: {e}", flush=True)
        return JSONResponse({"ok": False, "error": str(e)}, status_code=502)

@app.get("/console")
async def jarvis_web_console():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Orbit — JARVIS</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      min-height: 100vh;
      background: radial-gradient(circle at 18% 12%, #1c2538 0%, #0b101b 48%, #000000 100%);
      color: #f5f5f7;
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", sans-serif;
      padding: 14px 12px 24px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
    }
    .wrap { width: 100%; max-width: 980px; display: flex; flex-direction: column; gap: 10px; }
    .hdr { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; }
    .title { font-size: 1.15rem; font-weight: 700; letter-spacing: -0.3px; }
    .hdr-actions { display: flex; gap: 8px; }
    .pill {
      text-decoration: none;
      color: #fff;
      font-size: 0.78rem;
      font-weight: 600;
      padding: 6px 12px;
      border-radius: 999px;
      background: rgba(255,255,255,0.12);
      border: 1px solid rgba(255,255,255,0.16);
      cursor: pointer;
    }
    .pill:active { transform: scale(0.95); }
    .search-card {
      background: rgba(255,255,255,0.1);
      backdrop-filter: blur(22px);
      -webkit-backdrop-filter: blur(22px);
      border: 1px solid rgba(255,255,255,0.16);
      border-radius: 20px;
      padding: 10px 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .row { display: flex; gap: 8px; }
    input[type="text"] {
      flex: 1;
      background: rgba(118,118,128,0.28);
      border: 1px solid rgba(255,255,255,0.14);
      border-radius: 14px;
      padding: 9px 13px;
      color: #fff;
      font-size: 0.9rem;
      outline: none;
    }
    input::placeholder { color: rgba(235,235,245,0.6); }
    button.go {
      background: #0a84ff;
      color: #fff;
      border: none;
      border-radius: 14px;
      padding: 9px 15px;
      font-weight: 600;
      font-size: 0.86rem;
      cursor: pointer;
    }
    button.go:active { transform: scale(0.95); }
    .engines { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
    .eng {
      background: rgba(255,255,255,0.12);
      border: 1px solid rgba(255,255,255,0.14);
      color: #f5f5f7;
      border-radius: 999px;
      padding: 4px 10px;
      font-size: 0.75rem;
      font-weight: 600;
      cursor: pointer;
    }
    .eng.active { background: #0a84ff; border-color: rgba(255,255,255,0.25); }
    .bookmarks-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      align-items: center;
      background: rgba(255,255,255,0.06);
      border: 1px solid rgba(255,255,255,0.12);
      border-radius: 14px;
      padding: 7px 10px;
    }
    .bm-title { font-size: 0.72rem; font-weight: 700; color: rgba(235,235,245,0.65); margin-right: 4px; }
    .bm-chip {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: rgba(255,255,255,0.11);
      border: 1px solid rgba(255,255,255,0.14);
      color: #fff;
      border-radius: 999px;
      padding: 4px 10px;
      font-size: 0.74rem;
      font-weight: 600;
      cursor: pointer;
    }
    .bm-del { background: none; border: none; color: rgba(255,255,255,0.6); cursor: pointer; font-size: 0.8rem; }
    .bm-del:hover { color: #ff453a; }
    .viewer-card {
      background: rgba(18, 22, 30, 0.88);
      border: 1px solid rgba(255,255,255,0.16);
      border-radius: 20px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      height: 62vh;
      min-height: 360px;
    }
    .tab-bar {
      display: flex;
      align-items: center;
      gap: 6px;
      padding: 6px 8px;
      background: rgba(0, 0, 0, 0.35);
      border-bottom: 1px solid rgba(255,255,255,0.1);
      overflow-x: auto;
    }
    .tab-item {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 10px;
      border-radius: 10px;
      font-size: 0.75rem;
      font-weight: 600;
      color: rgba(235,235,245,0.75);
      background: rgba(255,255,255,0.06);
      border: 1px solid transparent;
      cursor: pointer;
      white-space: nowrap;
      max-width: 170px;
    }
    .tab-item.active {
      color: #fff;
      background: rgba(255,255,255,0.16);
      border-color: rgba(255,255,255,0.22);
    }
    .tab-label { overflow: hidden; text-overflow: ellipsis; max-width: 120px; }
    .tab-close { background: none; border: none; color: rgba(235,235,245,0.65); font-size: 0.85rem; cursor: pointer; padding: 0 2px; }
    .tab-close:hover { color: #ff453a; }
    .tab-add {
      background: rgba(10, 132, 255, 0.25);
      border: 1px solid rgba(10, 132, 255, 0.5);
      color: #fff;
      border-radius: 10px;
      padding: 4px 10px;
      font-size: 0.9rem;
      font-weight: 700;
      cursor: pointer;
      flex-shrink: 0;
    }
    .viewer-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      padding: 6px 12px;
      background: rgba(255,255,255,0.05);
      border-bottom: 1px solid rgba(255,255,255,0.08);
      font-size: 0.74rem;
      color: rgba(235,235,245,0.75);
    }
    #viewer-url { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; flex: 1; }
    .frames-wrap { position: relative; flex: 1; width: 100%; }
    .frames-wrap iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: none; background: #0d1117; display: none; }
    .frames-wrap iframe.active { display: block; }
    .hint { font-size: 0.72rem; color: rgba(235,235,245,0.58); text-align: center; }
  </style>
<link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <div class="hdr">
      <div class="title">&#128752; Orbit</div>
      <div class="hdr-actions">
        <a class="pill" href="/music">&#127925; Music</a>
        <a class="pill" href="/watch">&#8986; Watch</a>
        <a class="pill" href="/">&#127968; Dashboard</a>
      </div>
    </div>

    <div class="search-card">
      <form class="row" onsubmit="launchSearch(event)">
        <input type="text" id="q" placeholder="Enter URL (e.g. wikipedia.org) or search..." autocomplete="off" />
        <button type="submit" class="go">Go</button>
        <button type="button" class="pill" onclick="openInNewTab()" title="Open search in a new console tab">+ Tab</button>
      </form>
      <div class="engines">
        <button type="button" class="eng active" data-eng="wiki" onclick="setEngine(this)">Wikipedia</button>
        <button type="button" class="eng" data-eng="ddg" onclick="setEngine(this)">DuckDuckGo</button>
        <button type="button" class="eng" data-eng="google" onclick="setEngine(this)">Google</button>
        <button type="button" class="eng" data-eng="yt" onclick="setEngine(this)">YouTube</button>
      </div>
    </div>

    <div class="bookmarks-bar" id="bookmarks-bar"></div>

    <div class="viewer-card">
      <div class="tab-bar" id="tab-bar"></div>
      <div class="viewer-bar">
        <span id="viewer-url">https://en.wikipedia.org</span>
        <button type="button" class="pill" onclick="pinCurrentBookmark()">&#9733; Pin</button>
        <button type="button" class="pill" onclick="openExternal()">&#8599; New Tab</button>
      </div>
      <div class="frames-wrap" id="frames-wrap"></div>
    </div>

    <div class="hint">Pinned bookmarks are saved in your browser so they stay ready every time you open <strong>/console</strong>.</div>
  </div>

  <script>
    let engine = "wiki";
    let tabs = [];
    let activeTabId = null;
    let tabCounter = 1;

    const defaultBookmarks = [
      { title: "Wikipedia", url: "https://en.wikipedia.org" },
      { title: "DuckDuckGo", url: "https://duckduckgo.com" },
      { title: "Google", url: "https://www.google.com" },
      { title: "YouTube", url: "https://www.youtube.com" },
      { title: "GitHub", url: "https://github.com/James-Cosley" }
    ];

    const tabBar = document.getElementById("tab-bar");
    const framesWrap = document.getElementById("frames-wrap");
    const urlLabel = document.getElementById("viewer-url");
    const inputEl = document.getElementById("q");
    const bmBar = document.getElementById("bookmarks-bar");

    function getBookmarks() {
      try {
        const saved = JSON.parse(localStorage.getItem("jarvis_console_bookmarks") || "null");
        return Array.isArray(saved) && saved.length ? saved : defaultBookmarks.slice();
      } catch (_) {
        return defaultBookmarks.slice();
      }
    }

    function saveBookmarks(list) {
      localStorage.setItem("jarvis_console_bookmarks", JSON.stringify(list));
      renderBookmarks();
    }

    function renderBookmarks() {
      const list = getBookmarks();
      bmBar.innerHTML = '<span class="bm-title">&#128204; Pinned:</span>';
      list.forEach((bm, idx) => {
        const chip = document.createElement("span");
        chip.className = "bm-chip";
        const link = document.createElement("span");
        link.textContent = bm.title;
        link.onclick = () => createTab(bm.url, bm.title);
        const del = document.createElement("button");
        del.type = "button";
        del.className = "bm-del";
        del.innerHTML = "&times;";
        del.onclick = (e) => {
          e.stopPropagation();
          list.splice(idx, 1);
          saveBookmarks(list);
        };
        chip.appendChild(link);
        chip.appendChild(del);
        bmBar.appendChild(chip);
      });
    }

    function pinCurrentBookmark() {
      const current = tabs.find(t => t.id === activeTabId);
      if (!current) return;
      const list = getBookmarks();
      if (list.some(b => b.url === current.url)) return;
      list.push({ title: current.title || shortLabel(current.url), url: current.url });
      saveBookmarks(list);
    }

    function setEngine(btn) {
      document.querySelectorAll(".eng").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      engine = btn.dataset.eng;
    }

    function shortLabel(url) {
      try { return new URL(url).hostname.replace(/^www\./, ""); } catch (_) { return "Tab"; }
    }

    function buildTargetUrl(raw) {
      const val = (raw || "").trim();
      if (!val) return "";
      const isUrl = /^https?:\/\//i.test(val) || /^[a-z0-9-]+(\.[a-z0-9-]+)+(\/.*)?$/i.test(val);
      if (isUrl) return /^https?:\/\//i.test(val) ? val : "https://" + val;
      if (engine === "wiki") return "https://en.wikipedia.org/wiki/Special:Search?search=" + encodeURIComponent(val);
      if (engine === "ddg") return "https://duckduckgo.com/?q=" + encodeURIComponent(val);
      if (engine === "yt") return "https://www.youtube.com/results?search_query=" + encodeURIComponent(val);
      return "https://www.google.com/search?q=" + encodeURIComponent(val);
    }

    function renderTabs() {
      tabBar.innerHTML = "";
      tabs.forEach(t => {
        const el = document.createElement("div");
        el.className = "tab-item" + (t.id === activeTabId ? " active" : "");
        el.onclick = () => switchTab(t.id);
        const lbl = document.createElement("span");
        lbl.className = "tab-label";
        lbl.textContent = t.title;
        const close = document.createElement("button");
        close.type = "button";
        close.className = "tab-close";
        close.innerHTML = "&times;";
        close.onclick = (e) => { e.stopPropagation(); closeTab(t.id); };
        el.appendChild(lbl);
        el.appendChild(close);
        tabBar.appendChild(el);
      });
      const addBtn = document.createElement("button");
      addBtn.type = "button";
      addBtn.className = "tab-add";
      addBtn.textContent = "+";
      addBtn.onclick = () => createTab("https://en.wikipedia.org", "Wikipedia");
      tabBar.appendChild(addBtn);
    }

    function createTab(url, title) {
      const id = "tab-" + (tabCounter++);
      const frame = document.createElement("iframe");
      frame.id = "frame-" + id;
      frame.src = url;
      frame.setAttribute("sandbox", "allow-scripts allow-same-origin allow-forms allow-popups");
      framesWrap.appendChild(frame);
      tabs.push({ id, url, title: title || shortLabel(url), frame });
      switchTab(id);
    }

    function switchTab(id) {
      activeTabId = id;
      tabs.forEach(t => {
        const isCurrent = t.id === id;
        t.frame.classList.toggle("active", isCurrent);
        if (isCurrent) urlLabel.textContent = t.url;
      });
      renderTabs();
    }

    function closeTab(id) {
      if (tabs.length <= 1) return;
      const idx = tabs.findIndex(t => t.id === id);
      if (idx === -1) return;
      tabs[idx].frame.remove();
      tabs.splice(idx, 1);
      if (activeTabId === id) switchTab(tabs[Math.max(0, idx - 1)].id);
      else renderTabs();
    }

    function launchSearch(e) {
      e.preventDefault();
      const target = buildTargetUrl(inputEl.value);
      if (!target) return;
      const current = tabs.find(t => t.id === activeTabId);
      if (!current) { createTab(target); return; }
      current.url = target;
      current.title = shortLabel(target);
      current.frame.src = target;
      urlLabel.textContent = target;
      renderTabs();
    }

    function openInNewTab() {
      createTab(buildTargetUrl(inputEl.value) || "https://en.wikipedia.org");
    }

    function openExternal() {
      const current = tabs.find(t => t.id === activeTabId);
      if (current && current.url) window.open(current.url, "_blank", "noopener");
    }

    renderBookmarks();
    createTab("https://en.wikipedia.org", "Wikipedia");
  </script>
<script id='jarvis-music-enhancer'>(function(){if(!location.pathname.startsWith('/music'))return;const init=()=>{if(document.getElementById('jm-extras'))return;const box=document.createElement('div');box.id='jm-extras';box.style.cssText='max-width:720px;margin:14px auto 96px;padding:14px;border-radius:22px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(20px);color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,sans-serif;display:flex;flex-direction:column;gap:10px;';box.innerHTML='<div style="display:flex;align-items:center;gap:8px;font-size:.78rem;"><span id="jm-cur">00:00</span><input id="jm-scrub" type="range" min="0" max="100" value="0" style="flex:1;accent-color:#0a84ff;"/><span id="jm-dur">00:00</span></div><div style="display:flex;flex-wrap:wrap;gap:6px;align-items:center;"><button id="jm-fav-btn" type="button">&#10084;&#65039; Favorite</button><select id="jm-sleep" style="padding:6px 10px;border-radius:999px;"><option value="0">Sleep Timer: Off</option><option value="15">15 min</option><option value="30">30 min</option><option value="60">60 min</option></select><span id="jm-sleep-lbl" style="font-size:.74rem;opacity:.7;"></span></div><div style="font-size:.8rem;"><strong>Favorites:</strong> <span id="jm-favs-list" style="opacity:.8;">None yet</span></div>';document.body.appendChild(box);const audio=document.querySelector('audio');const fmt=s=>{s=Math.floor(s||0);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');};const renderFavs=()=>{const favs=JSON.parse(localStorage.getItem('jarvis_favs')||'[]');document.getElementById('jm-favs-list').textContent=favs.length?favs.slice(0,8).join(' • '):'None yet';};renderFavs();document.getElementById('jm-fav-btn').onclick=async()=>{try{const r=await fetch('/music/state');const st=await r.json();const t=st.now_playing;if(!t)return;const favs=JSON.parse(localStorage.getItem('jarvis_favs')||'[]');if(!favs.includes(t)){favs.unshift(t);localStorage.setItem('jarvis_favs',JSON.stringify(favs.slice(0,50)));renderFavs();}}catch(_){}};let sleepId=null;document.getElementById('jm-sleep').onchange=e=>{clearTimeout(sleepId);const m=parseInt(e.target.value,10);const lbl=document.getElementById('jm-sleep-lbl');if(!m){lbl.textContent='';return;}lbl.textContent='Stops in '+m+'m';sleepId=setTimeout(()=>{if(audio)audio.pause();fetch('/music/control',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'pause'})}).catch(()=>{});lbl.textContent='Sleep timer done';},m*60000);};if(audio){const scrub=document.getElementById('jm-scrub');audio.addEventListener('timeupdate',()=>{if(!audio.duration)return;scrub.value=String((audio.currentTime/audio.duration)*100);document.getElementById('jm-cur').textContent=fmt(audio.currentTime);document.getElementById('jm-dur').textContent=fmt(audio.duration);});scrub.addEventListener('input',()=>{if(audio.duration)audio.currentTime=(parseFloat(scrub.value)/100)*audio.duration;});}if('mediaSession' in navigator){navigator.mediaSession.setActionHandler('play',()=>{if(audio)audio.play();});navigator.mediaSession.setActionHandler('pause',()=>{if(audio)audio.pause();});navigator.mediaSession.setActionHandler('nexttrack',()=>{fetch('/music/control',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'next'})}).catch(()=>{});});}};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();</script><script id='jarvis-ios-dock'>(function(){const pages=['/','/music','/console','/notes','/watch','/tesla'];const init=()=>{if(!document.getElementById('jarvis-mobile-pad')){const st=document.createElement('style');st.id='jarvis-mobile-pad';st.textContent='body{padding-bottom:calc(88px + env(safe-area-inset-bottom,0px))!important;-webkit-overflow-scrolling:touch;touch-action:pan-y;}#jarvis-global-dock a:active{transform:scale(0.92);}';document.head.appendChild(st);}const old=document.getElementById('jarvis-global-dock');if(old)old.remove();const p=location.pathname;const dock=document.createElement('nav');dock.id='jarvis-global-dock';dock.style.cssText='position:fixed;bottom:max(10px,env(safe-area-inset-bottom,10px));left:50%;transform:translateX(-50%);z-index:9999;display:flex;justify-content:space-around;align-items:center;width:calc(100vw - 20px);max-width:460px;padding:6px;border-radius:26px;background:rgba(18,22,32,.86);backdrop-filter:blur(28px) saturate(180%);-webkit-backdrop-filter:blur(28px) saturate(180%);border:1px solid rgba(255,255,255,.16);box-shadow:0 12px 32px rgba(0,0,0,.55);font-family:-apple-system,BlinkMacSystemFont,sans-serif;';const items=[['/','&#127968;','Home'],['/music','&#127925;','Music'],['/console','&#128752;','Orbit'],['/notes','&#128221;','Notes'],['/watch','&#8986;','Watch'],['/tesla','&#128663;','Tesla']];items.forEach(([href,ico,lbl])=>{const a=document.createElement('a');a.href=href;const active=href==='/'?p==='/':p.startsWith(href);a.style.cssText='flex:1;text-decoration:none;color:'+(active?'#fff':'rgba(235,235,245,.66)')+';background:'+(active?'rgba(10,132,255,.9)':'transparent')+';padding:7px 4px;border-radius:20px;font-size:.66rem;font-weight:600;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:48px;transition:transform .1s ease;';a.innerHTML='<span style="font-size:1.15rem;line-height:1;">'+ico+'</span><span>'+lbl+'</span>';dock.appendChild(a);});document.body.appendChild(dock);document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a)return;const href=a.getAttribute('href');if(!href||href.startsWith('http')||href.startsWith('mailto:')||href.startsWith('#')||a.target==='_blank')return;if(window.navigator.standalone||window.matchMedia('(display-mode: standalone)').matches){e.preventDefault();window.location.href=href;}},false);let tx=0,ty=0;document.addEventListener('touchstart',e=>{if(e.target.closest('input,textarea,select,iframe,.tab-bar'))return;tx=e.changedTouches[0].screenX;ty=e.changedTouches[0].screenY;},{passive:true});document.addEventListener('touchend',e=>{if(e.target.closest('input,textarea,select,iframe,.tab-bar'))return;const dx=e.changedTouches[0].screenX-tx;const dy=e.changedTouches[0].screenY-ty;if(Math.abs(dx)<85||Math.abs(dy)>55)return;const idx=pages.findIndex(x=>x==='/'?p==='/':p.startsWith(x));if(idx===-1)return;if(dx<0&&idx<pages.length-1)window.location.href=pages[idx+1];else if(dx>0&&idx>0)window.location.href=pages[idx-1];},{passive:true});if(p.startsWith('/music')&&!document.getElementById('jm-queue-box')){const qbox=document.createElement('div');qbox.id='jm-queue-box';qbox.style.cssText='max-width:720px;margin:12px auto 24px;padding:14px;border-radius:22px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(20px);color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,sans-serif;display:flex;flex-direction:column;gap:8px;';qbox.innerHTML='<div style="display:flex;justify-content:space-between;align-items:center;"><strong style="font-size:.88rem;">&#127926; Up-Next Queue</strong><button id="jm-q-clear" type="button" style="font-size:.72rem;padding:4px 10px;">Clear</button></div><div style="display:flex;gap:6px;"><input id="jm-q-inp" type="text" placeholder="Queue a song or artist..." style="flex:1;padding:8px 12px;border-radius:14px;"/><button id="jm-q-add" type="button" style="background:#0a84ff;border-radius:14px;padding:8px 14px;">+ Add</button></div><div id="jm-q-list" style="display:flex;flex-direction:column;gap:6px;font-size:.82rem;"></div>';document.body.appendChild(qbox);const getQ=()=>{try{return JSON.parse(localStorage.getItem('jarvis_music_queue')||'[]');}catch(_){return [];}};const saveQ=l=>{localStorage.setItem('jarvis_music_queue',JSON.stringify(l));renderQ();};const renderQ=()=>{const l=getQ();const el=document.getElementById('jm-q-list');el.innerHTML='';if(!l.length){el.innerHTML='<span style="opacity:.6;">Queue is empty. Add songs above!</span>';return;}l.forEach((s,i)=>{const row=document.createElement('div');row.style.cssText='display:flex;justify-content:space-between;align-items:center;padding:6px 10px;border-radius:12px;background:rgba(255,255,255,.07);';row.innerHTML='<span>'+(i+1)+'. '+s+'</span>';const rm=document.createElement('button');rm.type='button';rm.textContent='Remove';rm.style.cssText='font-size:.7rem;padding:3px 8px;';rm.onclick=()=>{l.splice(i,1);saveQ(l);};row.appendChild(rm);el.appendChild(row);});};document.getElementById('jm-q-add').onclick=()=>{const v=document.getElementById('jm-q-inp').value.trim();if(!v)return;const l=getQ();l.push(v);saveQ(l);document.getElementById('jm-q-inp').value='';fetch('/music/control',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'queue',query:v})}).catch(()=>{});};document.getElementById('jm-q-clear').onclick=()=>saveQ([]);renderQ();}};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();</script></body>
</html>"""
    return HTMLResponse(html)

@app.get("/manifest.json")
async def jarvis_pwa_manifest():
    from fastapi.responses import JSONResponse
    icon_svg = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0%25' stop-color='%230a84ff'/%3E%3Cstop offset='100%25' stop-color='%235e5ce6'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='512' height='512' rx='112' fill='url(%23g)'/%3E%3Ctext x='50%25' y='56%25' dominant-baseline='middle' text-anchor='middle' fill='white' font-size='260' font-family='-apple-system,sans-serif' font-weight='700'%3EJ%3C/text%3E%3C/svg%3E"
    return JSONResponse({
        "name": "JARVIS iOS",
        "short_name": "JARVIS",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0b101b",
        "theme_color": "#0b101b",
        "icons": [
            {"src": icon_svg, "sizes": "512x512", "type": "image/svg+xml", "purpose": "any maskable"}
        ]
    })

@app.get("/notes")
async def jarvis_notes_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>JARVIS Notes</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      min-height: 100vh;
      background: radial-gradient(circle at 18% 12%, #1c2538 0%, #0b101b 48%, #000000 100%);
      color: #f5f5f7;
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", sans-serif;
      padding: 18px 14px 100px;
      display: flex;
      flex-direction: column;
      align-items: center;
    }
    .wrap { width: 100%; max-width: 680px; display: flex; flex-direction: column; gap: 14px; }
    .hdr { display: flex; justify-content: space-between; align-items: center; }
    .title { font-size: 1.45rem; font-weight: 700; letter-spacing: -0.4px; }
    .card {
      background: rgba(255,255,255,0.09);
      backdrop-filter: blur(22px);
      -webkit-backdrop-filter: blur(22px);
      border: 1px solid rgba(255,255,255,0.16);
      border-radius: 22px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    input, textarea {
      width: 100%;
      background: rgba(118,118,128,0.28);
      border: 1px solid rgba(255,255,255,0.14);
      border-radius: 14px;
      padding: 10px 13px;
      color: #fff;
      font-size: 0.92rem;
      outline: none;
      font-family: inherit;
    }
    textarea { min-height: 76px; resize: vertical; }
    input::placeholder, textarea::placeholder { color: rgba(235,235,245,0.58); }
    button.primary {
      background: #ff9f0a;
      color: #000;
      border: none;
      border-radius: 999px;
      padding: 9px 18px;
      font-weight: 700;
      font-size: 0.88rem;
      cursor: pointer;
      align-self: flex-end;
    }
    button.primary:active { transform: scale(0.95); }
    .note-list { display: flex; flex-direction: column; gap: 10px; }
    .note-item {
      background: rgba(255,255,255,0.08);
      border: 1px solid rgba(255,255,255,0.13);
      border-radius: 18px;
      padding: 12px 14px;
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
    }
    .note-text { font-size: 0.9rem; line-height: 1.4; white-space: pre-wrap; word-break: break-word; flex: 1; }
    .note-meta { font-size: 0.7rem; color: rgba(235,235,245,0.55); margin-top: 4px; }
    .del-btn {
      background: rgba(255,69,58,0.18);
      border: 1px solid rgba(255,69,58,0.4);
      color: #ff453a;
      border-radius: 999px;
      padding: 4px 10px;
      font-size: 0.74rem;
      font-weight: 600;
      cursor: pointer;
    }
    .empty { text-align: center; color: rgba(235,235,245,0.55); font-size: 0.85rem; padding: 18px 0; }
  </style>
<link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <div class="hdr">
      <div class="title">&#128221; Notes</div>
      <span id="note-count" style="font-size:0.8rem;color:rgba(235,235,245,0.65);">0 notes</span>
    </div>

    <div class="card">
      <input type="text" id="note-search" placeholder="Search notes..." oninput="renderNotes()" />
    </div>

    <div class="card">
      <textarea id="note-input" placeholder="Write a new note or reminder..."></textarea>
      <button type="button" class="primary" onclick="addNote()">+ Save Note</button>
    </div>

    <div class="note-list" id="note-list"></div>
  </div>

  <script>
    let notesCache = [];

    function getLocalNotes() {
      try { return JSON.parse(localStorage.getItem("jarvis_notes_local") || "[]"); }
      catch (_) { return []; }
    }

    function saveLocalNotes(list) {
      localStorage.setItem("jarvis_notes_local", JSON.stringify(list));
    }

    async function loadNotes() {
      try {
        const r = await fetch("/api/notes");
        if (r.ok) {
          const data = await r.json();
          const arr = Array.isArray(data) ? data : (data.notes || []);
          notesCache = arr.map((n, i) => typeof n === "string" ? { id: String(i), text: n, time: "" } : { id: String(n.id ?? i), text: n.text || "", time: n.time || n.created_at || "" });
          saveLocalNotes(notesCache);
        } else {
          notesCache = getLocalNotes();
        }
      } catch (_) {
        notesCache = getLocalNotes();
      }
      renderNotes();
    }

    function renderNotes() {
      const q = (document.getElementById("note-search").value || "").toLowerCase();
      const filtered = notesCache.filter(n => (n.text || "").toLowerCase().includes(q));
      document.getElementById("note-count").textContent = filtered.length + (filtered.length === 1 ? " note" : " notes");
      const listEl = document.getElementById("note-list");
      listEl.innerHTML = "";
      if (!filtered.length) {
        listEl.innerHTML = '<div class="empty">No notes yet. Add one above!</div>';
        return;
      }
      filtered.forEach((n, idx) => {
        const item = document.createElement("div");
        item.className = "note-item";
        const body = document.createElement("div");
        body.style.flex = "1";
        const txt = document.createElement("div");
        txt.className = "note-text";
        txt.textContent = n.text;
        body.appendChild(txt);
        if (n.time) {
          const meta = document.createElement("div");
          meta.className = "note-meta";
          meta.textContent = n.time;
          body.appendChild(meta);
        }
        const del = document.createElement("button");
        del.className = "del-btn";
        del.textContent = "Delete";
        del.onclick = () => deleteNote(idx, n);
        item.appendChild(body);
        item.appendChild(del);
        listEl.appendChild(item);
      });
    }

    async function addNote() {
      const inp = document.getElementById("note-input");
      const text = inp.value.trim();
      if (!text) return;
      const entry = { id: String(Date.now()), text, time: new Date().toLocaleString([], { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" }) };
      notesCache.unshift(entry);
      saveLocalNotes(notesCache);
      inp.value = "";
      renderNotes();
      fetch("/api/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "add", text })
      }).catch(() => {});
    }

    async function deleteNote(idx, note) {
      notesCache = notesCache.filter(x => x.id !== note.id);
      saveLocalNotes(notesCache);
      renderNotes();
      fetch("/api/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "delete", text: note.text, id: note.id })
      }).catch(() => {});
    }

    loadNotes();
  </script>
<script id='jarvis-ios-dock'>(function(){const pages=['/','/music','/console','/notes','/watch','/tesla'];const init=()=>{if(!document.getElementById('jarvis-mobile-pad')){const st=document.createElement('style');st.id='jarvis-mobile-pad';st.textContent='body{padding-bottom:calc(88px + env(safe-area-inset-bottom,0px))!important;-webkit-overflow-scrolling:touch;touch-action:pan-y;}#jarvis-global-dock a:active{transform:scale(0.92);}';document.head.appendChild(st);}const old=document.getElementById('jarvis-global-dock');if(old)old.remove();const p=location.pathname;const dock=document.createElement('nav');dock.id='jarvis-global-dock';dock.style.cssText='position:fixed;bottom:max(10px,env(safe-area-inset-bottom,10px));left:50%;transform:translateX(-50%);z-index:9999;display:flex;justify-content:space-around;align-items:center;width:calc(100vw - 20px);max-width:460px;padding:6px;border-radius:26px;background:rgba(18,22,32,.86);backdrop-filter:blur(28px) saturate(180%);-webkit-backdrop-filter:blur(28px) saturate(180%);border:1px solid rgba(255,255,255,.16);box-shadow:0 12px 32px rgba(0,0,0,.55);font-family:-apple-system,BlinkMacSystemFont,sans-serif;';const items=[['/','&#127968;','Home'],['/music','&#127925;','Music'],['/console','&#128752;','Orbit'],['/notes','&#128221;','Notes'],['/watch','&#8986;','Watch'],['/tesla','&#128663;','Tesla']];items.forEach(([href,ico,lbl])=>{const a=document.createElement('a');a.href=href;const active=href==='/'?p==='/':p.startsWith(href);a.style.cssText='flex:1;text-decoration:none;color:'+(active?'#fff':'rgba(235,235,245,.66)')+';background:'+(active?'rgba(10,132,255,.9)':'transparent')+';padding:7px 4px;border-radius:20px;font-size:.66rem;font-weight:600;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:48px;transition:transform .1s ease;';a.innerHTML='<span style="font-size:1.15rem;line-height:1;">'+ico+'</span><span>'+lbl+'</span>';dock.appendChild(a);});document.body.appendChild(dock);document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a)return;const href=a.getAttribute('href');if(!href||href.startsWith('http')||href.startsWith('mailto:')||href.startsWith('#')||a.target==='_blank')return;if(window.navigator.standalone||window.matchMedia('(display-mode: standalone)').matches){e.preventDefault();window.location.href=href;}},false);let tx=0,ty=0;document.addEventListener('touchstart',e=>{if(e.target.closest('input,textarea,select,iframe,.tab-bar'))return;tx=e.changedTouches[0].screenX;ty=e.changedTouches[0].screenY;},{passive:true});document.addEventListener('touchend',e=>{if(e.target.closest('input,textarea,select,iframe,.tab-bar'))return;const dx=e.changedTouches[0].screenX-tx;const dy=e.changedTouches[0].screenY-ty;if(Math.abs(dx)<85||Math.abs(dy)>55)return;const idx=pages.findIndex(x=>x==='/'?p==='/':p.startsWith(x));if(idx===-1)return;if(dx<0&&idx<pages.length-1)window.location.href=pages[idx+1];else if(dx>0&&idx>0)window.location.href=pages[idx-1];},{passive:true});if(p.startsWith('/music')&&!document.getElementById('jm-queue-box')){const qbox=document.createElement('div');qbox.id='jm-queue-box';qbox.style.cssText='max-width:720px;margin:12px auto 24px;padding:14px;border-radius:22px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(20px);color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,sans-serif;display:flex;flex-direction:column;gap:8px;';qbox.innerHTML='<div style="display:flex;justify-content:space-between;align-items:center;"><strong style="font-size:.88rem;">&#127926; Up-Next Queue</strong><button id="jm-q-clear" type="button" style="font-size:.72rem;padding:4px 10px;">Clear</button></div><div style="display:flex;gap:6px;"><input id="jm-q-inp" type="text" placeholder="Queue a song or artist..." style="flex:1;padding:8px 12px;border-radius:14px;"/><button id="jm-q-add" type="button" style="background:#0a84ff;border-radius:14px;padding:8px 14px;">+ Add</button></div><div id="jm-q-list" style="display:flex;flex-direction:column;gap:6px;font-size:.82rem;"></div>';document.body.appendChild(qbox);const getQ=()=>{try{return JSON.parse(localStorage.getItem('jarvis_music_queue')||'[]');}catch(_){return [];}};const saveQ=l=>{localStorage.setItem('jarvis_music_queue',JSON.stringify(l));renderQ();};const renderQ=()=>{const l=getQ();const el=document.getElementById('jm-q-list');el.innerHTML='';if(!l.length){el.innerHTML='<span style="opacity:.6;">Queue is empty. Add songs above!</span>';return;}l.forEach((s,i)=>{const row=document.createElement('div');row.style.cssText='display:flex;justify-content:space-between;align-items:center;padding:6px 10px;border-radius:12px;background:rgba(255,255,255,.07);';row.innerHTML='<span>'+(i+1)+'. '+s+'</span>';const rm=document.createElement('button');rm.type='button';rm.textContent='Remove';rm.style.cssText='font-size:.7rem;padding:3px 8px;';rm.onclick=()=>{l.splice(i,1);saveQ(l);};row.appendChild(rm);el.appendChild(row);});};document.getElementById('jm-q-add').onclick=()=>{const v=document.getElementById('jm-q-inp').value.trim();if(!v)return;const l=getQ();l.push(v);saveQ(l);document.getElementById('jm-q-inp').value='';fetch('/music/control',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'queue',query:v})}).catch(()=>{});};document.getElementById('jm-q-clear').onclick=()=>saveQ([]);renderQ();}};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();</script></body>
</html>"""
    return HTMLResponse(html)

@app.get("/tesla")
async def jarvis_tesla_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>JARVIS — Tesla Mode</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
    body {
      min-height: 100vh;
      background: radial-gradient(circle at 15% 15%, #182235 0%, #090d16 52%, #000000 100%);
      color: #f5f5f7;
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", sans-serif;
      padding: 20px 24px 104px;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }
    .top-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 12px 20px;
      border-radius: 22px;
      background: rgba(255,255,255,0.08);
      border: 1px solid rgba(255,255,255,0.14);
      backdrop-filter: blur(22px);
    }
    .brand { display: flex; align-items: center; gap: 10px; font-size: 1.3rem; font-weight: 700; letter-spacing: -0.3px; }
    .dot { width: 10px; height: 10px; border-radius: 50%; background: #30d158; box-shadow: 0 0 10px #30d158; }
    .clock-box { text-align: right; }
    .clock { font-size: 1.6rem; font-weight: 700; font-variant-numeric: tabular-nums; line-height: 1; }
    .date { font-size: 0.78rem; color: rgba(235,235,245,0.65); margin-top: 3px; }
    .main-grid {
      display: grid;
      grid-template-columns: 1.4fr 1fr;
      gap: 18px;
      flex: 1;
    }
    @media (max-width: 780px) { .main-grid { grid-template-columns: 1fr; } }
    .tiles {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 14px;
    }
    .tile {
      text-decoration: none;
      color: #fff;
      background: rgba(255,255,255,0.09);
      border: 1px solid rgba(255,255,255,0.15);
      border-radius: 26px;
      padding: 24px 18px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 10px;
      font-size: 1.15rem;
      font-weight: 700;
      min-height: 140px;
      transition: transform 0.12s ease, background 0.15s ease;
    }
    .tile:active { transform: scale(0.96); background: rgba(255,255,255,0.18); }
    .ico { font-size: 2.3rem; }
    .sub { font-size: 0.8rem; font-weight: 500; color: rgba(235,235,245,0.68); }
    .media-card {
      background: rgba(255,255,255,0.09);
      border: 1px solid rgba(255,255,255,0.15);
      border-radius: 26px;
      padding: 24px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 18px;
    }
    .media-title { font-size: 0.82rem; font-weight: 700; letter-spacing: 0.8px; text-transform: uppercase; color: rgba(235,235,245,0.6); }
    .now-playing { font-size: 1.35rem; font-weight: 700; line-height: 1.3; }
    .controls { display: flex; gap: 12px; }
    .ctrl-btn {
      flex: 1;
      border: none;
      border-radius: 18px;
      padding: 18px 12px;
      font-size: 1.1rem;
      font-weight: 700;
      color: #fff;
      background: rgba(255,255,255,0.14);
      cursor: pointer;
    }
    .ctrl-btn.primary { background: #0a84ff; }
    .ctrl-btn:active { transform: scale(0.95); }
    .hint { font-size: 0.78rem; color: rgba(235,235,245,0.58); text-align: center; }
  </style>
</head>
<body>
  <div class="top-bar">
    <div class="brand"><span class="dot"></span> JARVIS &bull; Tesla Mode</div>
    <div class="clock-box">
      <div class="clock" id="t-clock">--:--</div>
      <div class="date" id="t-date">Loading...</div>
    </div>
  </div>

  <div class="main-grid">
    <div class="tiles">
      <a class="tile" href="/music">
        <span class="ico">&#127925;</span>
        <span>Music</span>
        <span class="sub">Queue &amp; Player</span>
      </a>
      <a class="tile" href="/console">
        <span class="ico">&#128752;</span>
        <span>Orbit</span>
        <span class="sub">Multi-Tab Browser</span>
      </a>
      <a class="tile" href="/notes">
        <span class="ico">&#128221;</span>
        <span>Notes</span>
        <span class="sub">Saved Entries</span>
      </a>
      <a class="tile" href="/watch">
        <span class="ico">&#8986;</span>
        <span>Watch</span>
        <span class="sub">Quick Controls</span>
      </a>
    </div>

    <div class="media-card">
      <div>
        <div class="media-title">Now Playing</div>
        <div class="now-playing" id="t-now">Nothing playing</div>
      </div>
      <div class="controls">
        <button class="ctrl-btn primary" id="t-play-btn" onclick="tToggle()">&#9654;&#65039; Play</button>
        <button class="ctrl-btn" onclick="tSkip()">&#9197; Skip</button>
      </div>
      <div class="hint">Best used while parked (e.g. Supercharging).</div>
    </div>
  </div>

  <script>
    let tPlaying = false;
    function updateClock() {
      const now = new Date();
      document.getElementById("t-clock").textContent = now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
      document.getElementById("t-date").textContent = now.toLocaleDateString([], { weekday: "long", month: "short", day: "numeric" });
    }
    updateClock();
    setInterval(updateClock, 10000);

    async function tSync() {
      try {
        const r = await fetch("/music/state");
        const st = await r.json();
        tPlaying = !!st.playing;
        document.getElementById("t-now").textContent = st.now_playing || "Nothing playing";
        document.getElementById("t-play-btn").innerHTML = tPlaying ? "&#9208;&#65039; Pause" : "&#9654;&#65039; Play";
      } catch (_) {}
    }

    async function tToggle() {
      const action = tPlaying ? "pause" : "resume";
      await fetch("/music/control", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action })
      }).catch(() => {});
      setTimeout(tSync, 300);
    }

    async function tSkip() {
      await fetch("/music/control", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "next" })
      }).catch(() => {});
      setTimeout(tSync, 500);
    }

    tSync();
    setInterval(tSync, 4000);
  </script>
</body>
</html>"""
    return HTMLResponse(html)

@app.get("/watch")
async def jarvis_watch_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>JARVIS iOS</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
    body {
      min-height: 100vh;
      background: radial-gradient(circle at 20% 10%, #1e293b 0%, #090d16 55%, #000000 100%);
      color: #ffffff;
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", sans-serif;
      padding: 14px 12px 24px;
      display: flex;
      flex-direction: column;
      align-items: center;
    }
    .phone-frame {
      width: 100%;
      max-width: 340px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .dynamic-island {
      width: 96px;
      height: 24px;
      background: #000;
      border-radius: 999px;
      margin: 0 auto 2px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      box-shadow: 0 2px 10px rgba(0,0,0,0.6);
      border: 1px solid rgba(255,255,255,0.08);
    }
    .island-dot { width: 7px; height: 7px; border-radius: 50%; background: #30d158; box-shadow: 0 0 8px #30d158; }
    .island-txt { font-size: 0.62rem; font-weight: 700; letter-spacing: 0.8px; color: #e2e8f0; }
    .clock-wrap { text-align: center; padding: 2px 0; }
    .clock { font-size: 2.5rem; font-weight: 700; letter-spacing: -1px; line-height: 1; }
    .date { font-size: 0.8rem; color: rgba(255,255,255,0.65); margin-top: 4px; font-weight: 500; }
    .status-pill {
      background: rgba(255,255,255,0.1);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      border: 1px solid rgba(255,255,255,0.14);
      border-radius: 999px;
      padding: 7px 14px;
      font-size: 0.78rem;
      color: rgba(255,255,255,0.92);
      text-align: center;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
    }
    .tile {
      background: rgba(255,255,255,0.11);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid rgba(255,255,255,0.15);
      border-radius: 22px;
      padding: 14px 10px;
      color: #fff;
      text-decoration: none;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 5px;
      min-height: 82px;
      transition: transform 0.12s ease, background 0.15s ease;
    }
    .tile:active { transform: scale(0.94); background: rgba(255,255,255,0.2); }
    .tile .icon-bg {
      width: 36px;
      height: 36px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.1rem;
    }
    .bg-blue { background: #0a84ff; }
    .bg-pink { background: #ff375f; }
    .bg-orange { background: #ff9f0a; }
    .bg-green { background: #30d158; }
    .bg-purple { background: #bf5af2; }
    .bg-red { background: #ff453a; }
    .lbl { font-size: 0.82rem; font-weight: 600; }
    .sub { font-size: 0.68rem; color: rgba(255,255,255,0.65); font-variant-numeric: tabular-nums; }
    .vol-bar {
      display: flex;
      gap: 8px;
      background: rgba(255,255,255,0.1);
      backdrop-filter: blur(18px);
      border: 1px solid rgba(255,255,255,0.14);
      border-radius: 18px;
      padding: 8px;
      align-items: center;
    }
    .vol-btn {
      flex: 1;
      background: rgba(255,255,255,0.12);
      border: none;
      color: #fff;
      font-weight: 700;
      font-size: 0.9rem;
      padding: 8px 0;
      border-radius: 12px;
      cursor: pointer;
    }
    .vol-btn:active { background: rgba(255,255,255,0.24); }
    .vol-lbl { font-size: 0.72rem; font-weight: 600; color: rgba(255,255,255,0.75); min-width: 44px; text-align: center; }
    .dock {
      display: flex;
      gap: 8px;
      background: rgba(255,255,255,0.1);
      backdrop-filter: blur(22px);
      -webkit-backdrop-filter: blur(22px);
      border: 1px solid rgba(255,255,255,0.14);
      border-radius: 22px;
      padding: 8px;
      margin-top: 2px;
    }
    .dock a {
      flex: 1;
      text-align: center;
      text-decoration: none;
      color: #fff;
      font-size: 0.75rem;
      font-weight: 600;
      padding: 9px 4px;
      border-radius: 14px;
      background: rgba(255,255,255,0.1);
    }
    .dock a:active { background: rgba(255,255,255,0.22); }
  </style>
<link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="phone-frame">
    <div class="dynamic-island">
      <span class="island-dot"></span>
      <span class="island-txt">JARVIS</span>
    </div>

    <div class="clock-wrap">
      <div class="clock" id="w-clock">--:--</div>
      <div class="date" id="w-date">Loading...</div>
    </div>

    <div class="status-pill" id="w-status">Ready, Sir.</div>

    <div class="grid">
      <button class="tile" onclick="wAsk()">
        <div class="icon-bg bg-blue">&#127908;</div>
        <span class="lbl">Ask Jarvis</span>
        <span class="sub">Voice / Chat</span>
      </button>
      <button class="tile" onclick="wMusicToggle()">
        <div class="icon-bg bg-pink">&#127925;</div>
        <span class="lbl" id="w-music-lbl">Music</span>
        <span class="sub" id="w-music-sub">Tap to play</span>
      </button>
      <button class="tile" onclick="wSkip()">
        <div class="icon-bg bg-purple">&#9197;</div>
        <span class="lbl">Skip Track</span>
        <span class="sub">Next song</span>
      </button>
      <button class="tile" onclick="wFav()">
        <div class="icon-bg bg-red">&#10084;&#65039;</div>
        <span class="lbl">Favorite</span>
        <span class="sub" id="w-fav-sub">Save current</span>
      </button>
      <button class="tile" onclick="wTimerToggle()">
        <div class="icon-bg bg-orange">&#9201;</div>
        <span class="lbl">Timer</span>
        <span class="sub" id="w-timer-val">00:00</span>
      </button>
      <button class="tile" onclick="wNote()">
        <div class="icon-bg bg-green">&#128221;</div>
        <span class="lbl">Quick Note</span>
        <span class="sub">Save entry</span>
      </button>
    </div>

    <div class="vol-bar">
      <button class="vol-btn" onclick="wVol(-10)">Vol &minus;</button>
      <span class="vol-lbl" id="w-vol-lbl">80%</span>
      <button class="vol-btn" onclick="wVol(10)">Vol +</button>
    </div>

    <div class="dock">
      <a href="/music">&#127925; Music</a>
      <a href="/console">&#128752; Orbit</a>
      <a href="/">&#127968; Home</a>
    </div>
  </div>

  <audio id="w-audio" preload="none"></audio>

  <script>
    const statusEl = document.getElementById("w-status");
    const musicLbl = document.getElementById("w-music-lbl");
    const musicSub = document.getElementById("w-music-sub");
    const timerEl = document.getElementById("w-timer-val");
    const volLbl = document.getElementById("w-vol-lbl");
    const favSub = document.getElementById("w-fav-sub");
    const audio = document.getElementById("w-audio");
    let timerSec = 0, timerId = null, musicPlaying = false, currentVol = 80, currentTrack = "";

    function updateClock() {
      const now = new Date();
      document.getElementById("w-clock").textContent = now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", hour12: false });
      document.getElementById("w-date").textContent = now.toLocaleDateString([], { weekday: "long", month: "short", day: "numeric" });
    }
    updateClock();
    setInterval(updateClock, 10000);

    async function wSync() {
      try {
        const r = await fetch("/music/state");
        const st = await r.json();
        musicPlaying = !!st.playing;
        currentTrack = st.now_playing || "";
        musicLbl.textContent = musicPlaying ? "Pause" : "Music";
        musicSub.textContent = musicPlaying ? "Playing" : "Paused";
        if (currentTrack) statusEl.textContent = currentTrack;
      } catch (_) {}
    }

    async function wMusicToggle() {
      const action = musicPlaying ? "pause" : "resume";
      const r = await fetch("/music/control", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action })
      });
      const st = await r.json();
      musicPlaying = !!st.playing;
      musicLbl.textContent = musicPlaying ? "Pause" : "Music";
      musicSub.textContent = musicPlaying ? "Playing" : "Paused";
      statusEl.textContent = musicPlaying ? (st.now_playing || "Playing") : "Paused";
    }

    async function wSkip() {
      try {
        await fetch("/music/control", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ action: "next" })
        });
        statusEl.textContent = "Skipped to next track";
        setTimeout(wSync, 600);
      } catch (_) {
        statusEl.textContent = "Skip failed";
      }
    }

    function wVol(delta) {
      currentVol = Math.max(0, Math.min(100, currentVol + delta));
      volLbl.textContent = currentVol + "%";
      audio.volume = currentVol / 100;
      localStorage.setItem("jarvis_vol", String(currentVol));
      statusEl.textContent = "Volume: " + currentVol + "%";
      fetch("/music/control", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "volume", value: currentVol })
      }).catch(() => {});
    }

    function wFav() {
      if (!currentTrack) { statusEl.textContent = "No track playing"; return; }
      const favs = JSON.parse(localStorage.getItem("jarvis_favs") || "[]");
      if (!favs.includes(currentTrack)) {
        favs.unshift(currentTrack);
        localStorage.setItem("jarvis_favs", JSON.stringify(favs.slice(0, 50)));
        favSub.textContent = "Saved!";
        statusEl.textContent = "Favorited: " + currentTrack;
      } else {
        statusEl.textContent = "Already in Favorites";
      }
      setTimeout(() => { favSub.textContent = "Save current"; }, 2000);
    }

    async function wAsk() {
      const q = prompt("Ask JARVIS:");
      if (!q || !q.trim()) return;
      statusEl.textContent = "Thinking...";
      audio.src = "/speak?text=" + encodeURIComponent("Checking on " + q.trim());
      audio.play().catch(() => {});
      window.location.href = "/?q=" + encodeURIComponent(q.trim());
    }

    async function wNote() {
      const text = prompt("Quick note:");
      if (!text || !text.trim()) return;
      await fetch("/api/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "add", text: text.trim() })
      });
      statusEl.textContent = "Note saved!";
    }

    function wTimerToggle() {
      if (timerId) {
        clearInterval(timerId);
        timerId = null;
        statusEl.textContent = "Timer paused";
      } else {
        statusEl.textContent = "Timer running";
        timerId = setInterval(() => {
          timerSec++;
          const m = String(Math.floor(timerSec / 60)).padStart(2, "0");
          const s = String(timerSec % 60).padStart(2, "0");
          timerEl.textContent = m + ":" + s;
        }, 1000);
      }
    }

    const savedVol = parseInt(localStorage.getItem("jarvis_vol") || "80", 10);
    if (!isNaN(savedVol)) { currentVol = savedVol; volLbl.textContent = currentVol + "%"; }

    wSync();
    setInterval(wSync, 4000);
  </script>
<script id='jarvis-music-enhancer'>(function(){if(!location.pathname.startsWith('/music'))return;const init=()=>{if(document.getElementById('jm-extras'))return;const box=document.createElement('div');box.id='jm-extras';box.style.cssText='max-width:720px;margin:14px auto 96px;padding:14px;border-radius:22px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(20px);color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,sans-serif;display:flex;flex-direction:column;gap:10px;';box.innerHTML='<div style="display:flex;align-items:center;gap:8px;font-size:.78rem;"><span id="jm-cur">00:00</span><input id="jm-scrub" type="range" min="0" max="100" value="0" style="flex:1;accent-color:#0a84ff;"/><span id="jm-dur">00:00</span></div><div style="display:flex;flex-wrap:wrap;gap:6px;align-items:center;"><button id="jm-fav-btn" type="button">&#10084;&#65039; Favorite</button><select id="jm-sleep" style="padding:6px 10px;border-radius:999px;"><option value="0">Sleep Timer: Off</option><option value="15">15 min</option><option value="30">30 min</option><option value="60">60 min</option></select><span id="jm-sleep-lbl" style="font-size:.74rem;opacity:.7;"></span></div><div style="font-size:.8rem;"><strong>Favorites:</strong> <span id="jm-favs-list" style="opacity:.8;">None yet</span></div>';document.body.appendChild(box);const audio=document.querySelector('audio');const fmt=s=>{s=Math.floor(s||0);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');};const renderFavs=()=>{const favs=JSON.parse(localStorage.getItem('jarvis_favs')||'[]');document.getElementById('jm-favs-list').textContent=favs.length?favs.slice(0,8).join(' • '):'None yet';};renderFavs();document.getElementById('jm-fav-btn').onclick=async()=>{try{const r=await fetch('/music/state');const st=await r.json();const t=st.now_playing;if(!t)return;const favs=JSON.parse(localStorage.getItem('jarvis_favs')||'[]');if(!favs.includes(t)){favs.unshift(t);localStorage.setItem('jarvis_favs',JSON.stringify(favs.slice(0,50)));renderFavs();}}catch(_){}};let sleepId=null;document.getElementById('jm-sleep').onchange=e=>{clearTimeout(sleepId);const m=parseInt(e.target.value,10);const lbl=document.getElementById('jm-sleep-lbl');if(!m){lbl.textContent='';return;}lbl.textContent='Stops in '+m+'m';sleepId=setTimeout(()=>{if(audio)audio.pause();fetch('/music/control',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'pause'})}).catch(()=>{});lbl.textContent='Sleep timer done';},m*60000);};if(audio){const scrub=document.getElementById('jm-scrub');audio.addEventListener('timeupdate',()=>{if(!audio.duration)return;scrub.value=String((audio.currentTime/audio.duration)*100);document.getElementById('jm-cur').textContent=fmt(audio.currentTime);document.getElementById('jm-dur').textContent=fmt(audio.duration);});scrub.addEventListener('input',()=>{if(audio.duration)audio.currentTime=(parseFloat(scrub.value)/100)*audio.duration;});}if('mediaSession' in navigator){navigator.mediaSession.setActionHandler('play',()=>{if(audio)audio.play();});navigator.mediaSession.setActionHandler('pause',()=>{if(audio)audio.pause();});navigator.mediaSession.setActionHandler('nexttrack',()=>{fetch('/music/control',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'next'})}).catch(()=>{});});}};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();</script><script id='jarvis-ios-dock'>(function(){const pages=['/','/music','/console','/notes','/watch','/tesla'];const init=()=>{if(!document.getElementById('jarvis-mobile-pad')){const st=document.createElement('style');st.id='jarvis-mobile-pad';st.textContent='body{padding-bottom:calc(88px + env(safe-area-inset-bottom,0px))!important;-webkit-overflow-scrolling:touch;touch-action:pan-y;}#jarvis-global-dock a:active{transform:scale(0.92);}';document.head.appendChild(st);}const old=document.getElementById('jarvis-global-dock');if(old)old.remove();const p=location.pathname;const dock=document.createElement('nav');dock.id='jarvis-global-dock';dock.style.cssText='position:fixed;bottom:max(10px,env(safe-area-inset-bottom,10px));left:50%;transform:translateX(-50%);z-index:9999;display:flex;justify-content:space-around;align-items:center;width:calc(100vw - 20px);max-width:460px;padding:6px;border-radius:26px;background:rgba(18,22,32,.86);backdrop-filter:blur(28px) saturate(180%);-webkit-backdrop-filter:blur(28px) saturate(180%);border:1px solid rgba(255,255,255,.16);box-shadow:0 12px 32px rgba(0,0,0,.55);font-family:-apple-system,BlinkMacSystemFont,sans-serif;';const items=[['/','&#127968;','Home'],['/music','&#127925;','Music'],['/console','&#128752;','Orbit'],['/notes','&#128221;','Notes'],['/watch','&#8986;','Watch'],['/tesla','&#128663;','Tesla']];items.forEach(([href,ico,lbl])=>{const a=document.createElement('a');a.href=href;const active=href==='/'?p==='/':p.startsWith(href);a.style.cssText='flex:1;text-decoration:none;color:'+(active?'#fff':'rgba(235,235,245,.66)')+';background:'+(active?'rgba(10,132,255,.9)':'transparent')+';padding:7px 4px;border-radius:20px;font-size:.66rem;font-weight:600;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:48px;transition:transform .1s ease;';a.innerHTML='<span style="font-size:1.15rem;line-height:1;">'+ico+'</span><span>'+lbl+'</span>';dock.appendChild(a);});document.body.appendChild(dock);document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a)return;const href=a.getAttribute('href');if(!href||href.startsWith('http')||href.startsWith('mailto:')||href.startsWith('#')||a.target==='_blank')return;if(window.navigator.standalone||window.matchMedia('(display-mode: standalone)').matches){e.preventDefault();window.location.href=href;}},false);let tx=0,ty=0;document.addEventListener('touchstart',e=>{if(e.target.closest('input,textarea,select,iframe,.tab-bar'))return;tx=e.changedTouches[0].screenX;ty=e.changedTouches[0].screenY;},{passive:true});document.addEventListener('touchend',e=>{if(e.target.closest('input,textarea,select,iframe,.tab-bar'))return;const dx=e.changedTouches[0].screenX-tx;const dy=e.changedTouches[0].screenY-ty;if(Math.abs(dx)<85||Math.abs(dy)>55)return;const idx=pages.findIndex(x=>x==='/'?p==='/':p.startsWith(x));if(idx===-1)return;if(dx<0&&idx<pages.length-1)window.location.href=pages[idx+1];else if(dx>0&&idx>0)window.location.href=pages[idx-1];},{passive:true});if(p.startsWith('/music')&&!document.getElementById('jm-queue-box')){const qbox=document.createElement('div');qbox.id='jm-queue-box';qbox.style.cssText='max-width:720px;margin:12px auto 24px;padding:14px;border-radius:22px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(20px);color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,sans-serif;display:flex;flex-direction:column;gap:8px;';qbox.innerHTML='<div style="display:flex;justify-content:space-between;align-items:center;"><strong style="font-size:.88rem;">&#127926; Up-Next Queue</strong><button id="jm-q-clear" type="button" style="font-size:.72rem;padding:4px 10px;">Clear</button></div><div style="display:flex;gap:6px;"><input id="jm-q-inp" type="text" placeholder="Queue a song or artist..." style="flex:1;padding:8px 12px;border-radius:14px;"/><button id="jm-q-add" type="button" style="background:#0a84ff;border-radius:14px;padding:8px 14px;">+ Add</button></div><div id="jm-q-list" style="display:flex;flex-direction:column;gap:6px;font-size:.82rem;"></div>';document.body.appendChild(qbox);const getQ=()=>{try{return JSON.parse(localStorage.getItem('jarvis_music_queue')||'[]');}catch(_){return [];}};const saveQ=l=>{localStorage.setItem('jarvis_music_queue',JSON.stringify(l));renderQ();};const renderQ=()=>{const l=getQ();const el=document.getElementById('jm-q-list');el.innerHTML='';if(!l.length){el.innerHTML='<span style="opacity:.6;">Queue is empty. Add songs above!</span>';return;}l.forEach((s,i)=>{const row=document.createElement('div');row.style.cssText='display:flex;justify-content:space-between;align-items:center;padding:6px 10px;border-radius:12px;background:rgba(255,255,255,.07);';row.innerHTML='<span>'+(i+1)+'. '+s+'</span>';const rm=document.createElement('button');rm.type='button';rm.textContent='Remove';rm.style.cssText='font-size:.7rem;padding:3px 8px;';rm.onclick=()=>{l.splice(i,1);saveQ(l);};row.appendChild(rm);el.appendChild(row);});};document.getElementById('jm-q-add').onclick=()=>{const v=document.getElementById('jm-q-inp').value.trim();if(!v)return;const l=getQ();l.push(v);saveQ(l);document.getElementById('jm-q-inp').value='';fetch('/music/control',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'queue',query:v})}).catch(()=>{});};document.getElementById('jm-q-clear').onclick=()=>saveQ([]);renderQ();}};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();</script></body>
</html>"""
    return HTMLResponse(html)

@app.get("/music")
async def jarvis_music_hub_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>jarvis // MUSIC &amp; PLAYLISTS</title>
  <style>
    :root {
      --bg: #040914;
      --panel: rgba(14, 24, 44, 0.82);
      --border: rgba(255, 255, 255, 0.16);
      --accent: #fa2d48;
      --cyan: #00f3ff;
      --text: #f8fafc;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", sans-serif;
      background:
        radial-gradient(circle at 18% 12%, rgba(250, 45, 72, 0.24), transparent 44%),
        radial-gradient(circle at 82% 20%, rgba(0, 243, 255, 0.16), transparent 46%),
        linear-gradient(180deg, #091224 0%, #030712 100%);
      color: var(--text);
      min-height: 100vh;
      padding-bottom: 64px;
    }
    .wrap { max-width: 1080px; margin: 0 auto; padding: 24px 18px; display: flex; flex-direction: column; gap: 18px; }

    .top-bar {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      flex-wrap: wrap;
      gap: 12px;
      border-bottom: 1px solid var(--border);
      padding-bottom: 12px;
    }
    .kicker { font-size: 0.74rem; font-weight: 800; letter-spacing: 1.5px; color: var(--accent); text-transform: uppercase; }
    .title { font-size: 2rem; font-weight: 800; letter-spacing: -0.4px; }

    .user-box { display: flex; gap: 8px; align-items: center; }
    .inp {
      background: rgba(2, 6, 16, 0.82);
      border: 1px solid var(--border);
      color: #ffffff;
      padding: 10px 14px;
      border-radius: 12px;
      font-size: 0.9rem;
      outline: none;
    }
    .inp:focus { border-color: var(--cyan); }

    /* Apple Music Spotlight Search Bar */
    .search-panel {
      background: rgba(15, 25, 46, 0.85);
      border: 1px solid rgba(0, 243, 255, 0.28);
      border-radius: 18px;
      padding: 14px 16px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .search-row {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      align-items: center;
    }
    .search-inp {
      flex: 1;
      min-width: 220px;
      background: rgba(2, 6, 16, 0.9);
      border: 1px solid rgba(255, 255, 255, 0.22);
      color: #ffffff;
      padding: 11px 15px;
      border-radius: 14px;
      font-size: 0.96rem;
      outline: none;
    }
    .search-inp:focus {
      border-color: var(--cyan);
      box-shadow: 0 0 0 3px rgba(0, 243, 255, 0.16);
    }

    .pill-btn {
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid var(--border);
      color: #ffffff;
      padding: 8px 15px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.15s;
      text-transform: capitalize;
    }
    .pill-btn:hover { background: rgba(255, 255, 255, 0.2); }
    .pill-btn.active { background: var(--accent); border-color: var(--accent); }
    .pill-btn.cyan { background: var(--cyan); color: #03101f; border-color: var(--cyan); }

    .grid-main {
      display: grid;
      grid-template-columns: 1.05fr 0.95fr;
      gap: 20px;
    }
    @media (max-width: 860px) { .grid-main { grid-template-columns: 1fr; } }

    .card {
      background: var(--panel);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
      border: 1px solid var(--border);
      border-radius: 24px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      box-shadow: 0 20px 48px rgba(0, 0, 0, 0.5);
    }

    .yt-frame-wrap {
      width: 100%;
      aspect-ratio: 16 / 9;
      background: #02050c;
      border: 1px solid var(--border);
      border-radius: 16px;
      overflow: hidden;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .yt-frame-wrap iframe { width: 100%; height: 100%; border: none; }

    .transport {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }
    .t-btn {
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid var(--border);
      color: #ffffff;
      padding: 10px 16px;
      border-radius: 999px;
      font-size: 0.84rem;
      font-weight: 700;
      cursor: pointer;
    }
    .t-btn:hover { background: rgba(255, 255, 255, 0.22); }
    .t-btn.primary { background: var(--accent); border-color: var(--accent); }

    .track-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
      max-height: 440px;
      overflow-y: auto;
    }
    .track-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 10px 13px;
      border-radius: 14px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid transparent;
      cursor: pointer;
      transition: all 0.14s;
    }
    .track-row:hover { background: rgba(255, 255, 255, 0.11); }
    .track-row.active {
      background: rgba(250, 45, 72, 0.18);
      border-color: rgba(250, 45, 72, 0.55);
    }
    .pl-badge {
      font-size: 0.68rem;
      font-weight: 800;
      text-transform: uppercase;
      padding: 2px 8px;
      border-radius: 999px;
      background: rgba(0, 243, 255, 0.14);
      color: var(--cyan);
      white-space: nowrap;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="wrap">
    <div class="top-bar">
      <div>
        <div class="kicker">jarvis // jarvis AUDIO &amp; PLAYLIST ENGINE</div>
        <div class="title">Music &amp; Playlists</div>
      </div>
      <div class="user-box">
        <input class="inp" id="user-name" value="James Cosley" placeholder="Your name..." onchange="refreshPlaylists()" />
        <button class="pill-btn" onclick="refreshPlaylists()">Sync</button>
      </div>
    </div>

    <!-- Instant Music Search + Quick Play / Save Bar -->
    <div class="search-panel">
      <div class="search-row">
        <input
          class="search-inp"
          id="music-search"
          placeholder="Search songs, artists (Forrest Frank, Josiah Queen...), or type any song to play..."
          oninput="onSearchInput()"
          onkeydown="if(event.key==='Enter') playSearchQuery()"
        />
        <button class="pill-btn cyan" onclick="playSearchQuery()" title="Play whatever you typed right now">&#9654; Play Search</button>
        <button class="pill-btn active" onclick="saveSearchToPlaylist()" title="Save typed song into active playlist">+ Save to Playlist</button>
        <button class="pill-btn" id="clear-search-btn" style="display:none;" onclick="clearSearch()">Clear</button>
      </div>
      <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center;">
        <span style="font-size:0.72rem; color:var(--muted); font-weight:700; text-transform:uppercase; letter-spacing:1px;">Quick Filter:</span>
        <button class="pill-btn" style="padding:4px 11px; font-size:0.75rem;" onclick="quickFilter('Forrest Frank')">Forrest Frank</button>
        <button class="pill-btn" style="padding:4px 11px; font-size:0.75rem;" onclick="quickFilter('Josiah Queen')">Josiah Queen</button>
        <button class="pill-btn" style="padding:4px 11px; font-size:0.75rem;" onclick="quickFilter('Brandon Lake')">Brandon Lake</button>
        <button class="pill-btn" style="padding:4px 11px; font-size:0.75rem;" onclick="quickFilter('Dude Perfect')">Dude Perfect</button>
        <button class="pill-btn" style="padding:4px 11px; font-size:0.75rem;" onclick="clearSearch()">Show All</button>
      </div>
    </div>

    <!-- Playlist Selector Pills -->
    <div id="jarvis-quick-add-song" style="display:flex; gap:8px; flex-wrap:wrap; align-items:center; margin-bottom:10px;">
        <select id="jarvis-add-pl-select" style="background:#0F172A; color:#E2E8F0; border:1px solid rgba(56,189,248,0.35); border-radius:8px; padding:6px 10px; font-size:0.82rem;">
          <option value="Worship">Worship</option>
          <option value="Favorites">Favorites</option>
          <option value="Focus">Focus</option>
        </select>
        <input id="jarvis-add-song-title" type="text" placeholder="Song title..." style="flex:1; min-width:140px; background:#0F172A; color:#E2E8F0; border:1px solid rgba(56,189,248,0.35); border-radius:8px; padding:6px 10px; font-size:0.82rem;" />
        <input id="jarvis-add-song-url" type="text" placeholder="YouTube URL or artist search..." style="flex:1.4; min-width:180px; background:#0F172A; color:#E2E8F0; border:1px solid rgba(56,189,248,0.35); border-radius:8px; padding:6px 10px; font-size:0.82rem;" />
        <button class="t-btn" type="button" onclick="jarvisQuickSaveSong()">+ Save Song</button>
      </div>
      <div style="display:flex; gap:8px; flex-wrap:wrap;" id="playlist-bar"></div>

    <div class="grid-main">
      <!-- Left: Now Playing & YouTube / Stream Player -->
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:10px;">
          <div>
            <div id="now-pl-label" style="font-size:0.72rem; font-weight:800; letter-spacing:1.3px; color:var(--cyan); text-transform:uppercase;">READY</div>
            <div id="now-song-title" style="font-size:1.25rem; font-weight:800; margin-top:2px;">Select a playlist or search a song</div>
          </div>
          <a id="yt-external-link" href="#" target="_blank" class="pill-btn" style="display:none; text-decoration:none;">Open on YouTube &#8599;</a>
        </div>

        <div class="yt-frame-wrap" id="player-stage">
          <div style="color:var(--muted); font-size:0.9rem; text-align:center; padding:20px;">
            Tap <strong>Worship</strong>, search above, or click any song to start playback
          </div>
        </div>

        <div id="jarvis-web-visualizer" style="display:flex; align-items:flex-end; gap:3px; height:22px; margin:10px 0 2px 0; padding:0 2px;" title="Live Audio Visualizer"></div>
        <div id="jarvis-scrubber-wrap" style="margin:6px 0 6px 0; user-select:none;">
          <div style="display:flex; justify-content:space-between; font-size:0.75rem; color:#94A3B8; margin-bottom:4px; font-variant-numeric:tabular-nums;">
            <span id="jarvis-time-cur">0:00</span>
            <span id="jarvis-time-dur">0:00</span>
          </div>
          <div id="jarvis-progress-track" onclick="jarvisScrubClick(event)" title="Click anywhere to seek" style="height:8px; width:100%; background:rgba(148,163,184,0.22); border-radius:999px; cursor:pointer; overflow:hidden; position:relative;">
            <div id="jarvis-progress-fill" style="height:100%; width:0%; background:linear-gradient(90deg, #38BDF8, #0284C7); border-radius:999px; transition:width 0.25s linear;"></div>
          </div>
        </div>
        <div class="transport">
          <button class="t-btn" onclick="queueAction('prev')">&#9198; Prev</button>
          <button class="t-btn primary" onclick="playCurrentPlaylist(0)">&#9654; Play Playlist</button>
          <button class="t-btn" onclick="queueAction('shuffle')">&#128256; Shuffle</button>
          <button class="t-btn" onclick="queueAction('next')">Next &#9197;</button>
          <button class="t-btn" type="button" onclick="jarvisSeek(-15)">&#9194; -15s</button>
          <button class="t-btn" type="button" onclick="jarvisTogglePause()">&#9199; Pause / Play</button>
          <button class="t-btn" type="button" onclick="jarvisSeek(15)">&#9193; +15s</button>
          <button class="t-btn" onclick="queueAction('stop')">&#9632; Stop</button>
          <button class="t-btn" id="jarvis-autonext-btn" type="button" onclick="jarvisToggleAutoNext()">&#128257; Auto-Next: ON</button>
          <button class="t-btn" id="jarvis-repeat-btn" type="button" onclick="jarvisToggleRepeat()">&#128258; Repeat: OFF</button>
        </div>
      </div>

      <!-- Right: Active Playlist or Search Results + Add Song / Create Playlist -->
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <div id="list-header" style="font-size:0.84rem; font-weight:800; letter-spacing:1.3px; color:var(--muted); text-transform:uppercase;">Tracks</div>
          <span id="track-count" style="font-size:0.78rem; color:var(--cyan);">0 songs</span>
        </div>

        <div class="track-list" id="track-list"></div>

        <!-- Add Song to Active Playlist -->
        <div style="display:flex; gap:8px; margin-top:6px;">
          <input class="inp" id="add-song-inp" style="flex:1;" placeholder="Add song to active playlist (Artist - Song)..." />
          <button class="pill-btn active" onclick="addSongToSelected()">+ Add Song</button>
        </div>

        <!-- Create Personal Playlist -->
        <div style="display:flex; gap:8px;">
          <input class="inp" id="new-pl-inp" style="flex:1;" placeholder="Create new personal playlist..." />
          <button class="pill-btn" onclick="createNewUserPlaylist()">+ New Playlist</button>
        </div>
      </div>
    </div>
  </div>

  <script>
    let allPlaylists = {};
    let selectedPl = "worship";
    let activeIdx = -1;
    let searchTerm = "";

    function esc(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    function onSearchInput() {
      searchTerm = document.getElementById("music-search").value.trim();
      document.getElementById("clear-search-btn").style.display = searchTerm ? "inline-block" : "none";
      renderTracks();
    }

    function quickFilter(term) {
      const inp = document.getElementById("music-search");
      inp.value = term;
      onSearchInput();
    }

    function clearSearch() {
      const inp = document.getElementById("music-search");
      inp.value = "";
      onSearchInput();
    }

    function playSearchQuery() {
      const q = document.getElementById("music-search").value.trim();
      if (!q) return;
      applyPlaybackResponse({ song: q }, q);
      document.getElementById("now-pl-label").textContent = "DIRECT SEARCH PLAYBACK";
    }

    async function saveSearchToPlaylist() {
      const song = document.getElementById("music-search").value.trim();
      const user = document.getElementById("user-name").value.trim();
      if (!song || !selectedPl) return;
      await fetch("/playlists/play", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "add_song", playlist: selectedPl, song, user })
      });
      await refreshPlaylists();
    }

    async function refreshPlaylists() {
      const user = document.getElementById("user-name").value.trim();
      const res = await fetch("/playlists?user=" + encodeURIComponent(user));
      const d = await res.json();
      allPlaylists = d.playlists || {};
      if (!allPlaylists[selectedPl]) {
        selectedPl = allPlaylists["worship"] ? "worship" : (Object.keys(allPlaylists)[0] || "");
      }
      if (d.active_playlist && allPlaylists[d.active_playlist]) {
        selectedPl = d.active_playlist;
        activeIdx = typeof d.active_index === "number" ? d.active_index : -1;
      }
      renderPlaylistPills();
      renderTracks();
    }

    function renderPlaylistPills() {
      const bar = document.getElementById("playlist-bar");
      const names = Object.keys(allPlaylists);
      bar.innerHTML = names.map(name => `
        <button class="pill-btn ${name === selectedPl && !searchTerm ? 'active' : ''}" onclick="selectPlaylist('${esc(name)}')">
          ${esc(name)} (${(allPlaylists[name] || []).length})
        </button>
      `).join("");
    }

    function selectPlaylist(name) {
      selectedPl = name;
      activeIdx = -1;
      if (searchTerm) {
        clearSearch();
      } else {
        renderPlaylistPills();
        renderTracks();
      }
    }

    function renderTracks() {
      const listEl = document.getElementById("track-list");
      const q = searchTerm.toLowerCase();

      if (q) {
        // Search across ALL playlists (deduplicated while showing source playlist badge)
        const results = [];
        const seen = new Set();
        Object.entries(allPlaylists).forEach(([plName, tracks]) => {
          if (plName === "all") return;
          (tracks || []).forEach((song, idx) => {
            if (song.toLowerCase().includes(q) && !seen.has(song.toLowerCase())) {
              seen.add(song.toLowerCase());
              results.push({ song, plName, idx });
            }
          });
        });

        document.getElementById("list-header").textContent = `SEARCH RESULTS FOR "${searchTerm}"`;
        document.getElementById("track-count").textContent = results.length + " saved matches";

        if (!results.length) {
          listEl.innerHTML = `
            <div style="padding:18px; text-align:center; color:var(--muted); font-size:0.9rem;">
              No saved match in your playlists for "<strong>${esc(searchTerm)}</strong>".<br/>
              Click <strong>Play Search</strong> above to stream it immediately on YouTube!
            </div>
          `;
          return;
        }

        listEl.innerHTML = results.map((item, i) => `
          <div class="track-row" onclick="playFromSearch('${esc(item.plName)}', ${item.idx})">
            <div style="display:flex; align-items:center; gap:10px; min-width:0;">
              <span style="color:var(--cyan); font-weight:800; width:22px;">${i + 1}</span>
              <span style="font-weight:600; font-size:0.9rem; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">${esc(item.song)}</span>
            </div>
            <div style="display:flex; align-items:center; gap:8px;">
              <span class="pl-badge">${esc(item.plName)}</span>
              <span style="font-size:0.76rem; color:var(--accent); font-weight:700;">&#9654;</span>
            </div>
          </div>
        `).join("");
        return;
      }

      const tracks = allPlaylists[selectedPl] || [];
      const editable = selectedPl && selectedPl !== "all";
      document.getElementById("list-header").textContent = selectedPl ? (selectedPl + " Playlist") : "Tracks";
      document.getElementById("track-count").textContent = tracks.length + " songs";
      listEl.innerHTML = tracks.map((song, idx) => `
        <div class="track-row ${idx === activeIdx ? 'active' : ''}"
             ${editable ? `draggable="true" ondragstart="onTrackDragStart(event, ${idx})" ondragover="onTrackDragOver(event)" ondragleave="onTrackDragLeave(event)" ondrop="onTrackDrop(event, ${idx})"` : ''}
             onclick="playTrackAt(${idx})">
          <div style="display:flex; align-items:center; gap:10px; min-width:0;">
            ${editable ? `<span title="Drag to reorder" style="cursor:grab; color:var(--muted); font-size:0.95rem; user-select:none;">&#9776;</span>` : ''}
            <span style="color:var(--cyan); font-weight:800; width:22px;">${idx + 1}</span>
            <span style="font-weight:600; font-size:0.9rem; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">${esc(song)}</span>
          </div>
          <div style="display:flex; align-items:center; gap:10px; flex-shrink:0;">
            <span style="font-size:0.76rem; color:var(--accent); font-weight:700;">&#9654; Play</span>
            ${editable ? `<button type="button" title="Delete song" onclick="deleteTrackAt(event, ${idx})" style="background:rgba(248,113,113,0.14); border:1px solid rgba(248,113,113,0.35); color:#f87171; border-radius:6px; padding:2px 7px; font-size:0.75rem; font-weight:700; cursor:pointer;">&#10005;</button>` : ''}
          </div>
        </div>
      `).join("");
    }

    let _dragTrackIdx = -1;
    function onTrackDragStart(ev, idx) {
      _dragTrackIdx = idx;
      ev.dataTransfer.effectAllowed = "move";
    }
    function onTrackDragOver(ev) {
      ev.preventDefault();
      ev.currentTarget.style.borderTop = "2px solid var(--cyan)";
    }
    function onTrackDragLeave(ev) {
      ev.currentTarget.style.borderTop = "";
    }
    async function onTrackDrop(ev, targetIdx) {
      ev.preventDefault();
      ev.currentTarget.style.borderTop = "";
      if (_dragTrackIdx < 0 || _dragTrackIdx === targetIdx) return;
      const arr = allPlaylists[selectedPl] || [];
      const [moved] = arr.splice(_dragTrackIdx, 1);
      arr.splice(targetIdx, 0, moved);
      if (activeIdx === _dragTrackIdx) activeIdx = targetIdx;
      renderTracks();
      const user = document.getElementById("user-name").value.trim();
      await fetch("/playlists/play", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "reorder_songs", playlist: selectedPl, from_index: _dragTrackIdx, to_index: targetIdx, user })
      });
      _dragTrackIdx = -1;
    }

    async function deleteTrackAt(ev, idx) {
      ev.stopPropagation();
      const user = document.getElementById("user-name").value.trim();
      const res = await fetch("/playlists/play", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "remove_song", playlist: selectedPl, index: idx, user })
      });
      const d = await res.json();
      if (d.ok) {
        (allPlaylists[selectedPl] || []).splice(idx, 1);
        if (activeIdx === idx) activeIdx = -1;
        else if (activeIdx > idx) activeIdx--;
        renderPlaylistPills();
        renderTracks();
      }
    }

    async function playFromSearch(plName, idx) {
      selectedPl = plName;
      renderPlaylistPills();
      await playTrackAt(idx);
    }

    function applyPlaybackResponse(d, fallbackSong) {
      const song = d.song || fallbackSong || "";
      if (song) {
        document.getElementById("now-pl-label").textContent = "NOW PLAYING ? " + (selectedPl || "").toUpperCase();
        document.getElementById("now-song-title").textContent = song;
        const ytSearchUrl = "https://www.youtube.com/results?search_query=" + encodeURIComponent(song);
        const ext = document.getElementById("yt-external-link");
        ext.href = d.url || ytSearchUrl;
        ext.style.display = "inline-block";

        const stage = document.getElementById("player-stage");
        const triggerVlcFallback = async (reasonMsg) => {
          if (window._jarvisFallbackTriggered) return;
          window._jarvisFallbackTriggered = true;
          try {
            if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.destroy === "function") {
              window._jarvisYtPlayer.destroy();
              window._jarvisYtPlayer = null;
            }
          } catch (e) {}
          stage.innerHTML = `<div style="padding:22px; text-align:center; color:#38BDF8;">
            <div style="font-weight:700; margin-bottom:4px;">&#127911; Streaming via J.A.R.V.I.S. Audio Engine (VLC)</div>
            <div style="font-size:0.82rem; color:var(--muted);">${esc(reasonMsg || "YouTube embed unavailable ? switched to backup audio with Auto-Next active.")}</div>
          </div>`;
          const user = document.getElementById("user-name").value.trim();
          await fetch("/playlists/play", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ action: "fallback_vlc", playlist: selectedPl, index: activeIdx, song, user })
          }).catch(() => {});
          window._jarvisVlcFallbackActive = true;
        };

        const mountVid = (vid) => {
          if (!vid) {
            triggerVlcFallback("No embeddable YouTube stream found ? playing via J.A.R.V.I.S. Audio Engine.");
            return;
          }
          window._jarvisVlcFallbackActive = false;
          stage.innerHTML = `<div id="jarvis-yt-player" style="width:100%; height:100%; min-height:220px;"></div>`;
          const initPlayer = () => {
            try {
              if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.destroy === "function") {
                window._jarvisYtPlayer.destroy();
              }
            } catch (e) {}
            let ytConfirmedPlaying = false;
            window._jarvisYtPlayer = new YT.Player("jarvis-yt-player", {
              width: "100%",
              height: "240",
              videoId: vid,
              playerVars: { autoplay: 1, rel: 0, playsinline: 1, enablejsapi: 1, origin: window.location.origin },
              events: {
                onReady: (ev) => {
                  try {
                    ev.target.playVideo();
                    setTimeout(() => {
                      try {
                        const st = ev.target.getPlayerState();
                        if (st === -1 || st === 2 || st === 5) {
                          ev.target.mute();
                          ev.target.playVideo();
                          setTimeout(() => { try { ev.target.unMute(); } catch (e) {} }, 600);
                        }
                      } catch (e) {}
                    }, 900);
                  } catch (e) {}
                  setTimeout(() => {
                    try {
                      const st = ev.target.getPlayerState();
                      if (!ytConfirmedPlaying && st !== 1 && st !== 3) {
                        triggerVlcFallback("YouTube stream blocked or unavailable ? switched to J.A.R.V.I.S. Audio Engine.");
                      }
                    } catch (e) {}
                  }, 4500);
                },
                onError: () => {
                  triggerVlcFallback("Video unavailable on YouTube ? switched to J.A.R.V.I.S. Audio Engine.");
                },
                onStateChange: (ev) => {
                  if (ev.data === 1) {
                    ytConfirmedPlaying = true;
                  }
                  if (ev.data === 0) {
                    if (window._jarvisRepeatSong) {
                      try {
                        ev.target.seekTo(0, true);
                        ev.target.playVideo();
                      } catch (e) {
                        playTrackAt(typeof activeIdx === "number" && activeIdx >= 0 ? activeIdx : 0);
                      }
                    } else if (window._jarvisAutoNext !== false) {
                      queueAction("next");
                    }
                  }
                }
              }
            });
          };
          if (window.YT && window.YT.Player) {
            initPlayer();
          } else {
            window.onYouTubeIframeAPIReady = initPlayer;
            if (!document.getElementById("yt-iframe-api-script")) {
              const s = document.createElement("script");
              s.id = "yt-iframe-api-script";
              s.src = "https://www.youtube.com/iframe_api";
              document.head.appendChild(s);
            }
          }
        };
        if (d.video_id) {
          mountVid(d.video_id);
        } else {
          stage.innerHTML = `<div style="color:var(--muted); font-size:0.9rem;">Finding playable stream...</div>`;
          fetch("/api/yt_resolve?q=" + encodeURIComponent(song))
            .then(r => r.json())
            .then(r => mountVid(r.video_id))
            .catch(() => mountVid(""));
        }
      }
      if (typeof d.index === "number") activeIdx = d.index;
      if (!searchTerm) renderTracks();
    }

    async function playTrackAt(idx) {
      const tracks = allPlaylists[selectedPl] || [];
      const song = tracks[idx] || "";
      activeIdx = idx;
      if (!searchTerm) renderTracks();
      const user = document.getElementById("user-name").value.trim();
      window._jarvisFallbackTriggered = false;
      const res = await fetch("/playlists/play", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "play", playlist: selectedPl, index: idx, user, browser_yt: true })
      });
      const d = await res.json();
      applyPlaybackResponse(d, song);
    }

    async function playCurrentPlaylist(idx = 0) {
      await playTrackAt(idx);
    }

    async function queueAction(act) {
      const user = document.getElementById("user-name").value.trim();
      const tracks = allPlaylists[selectedPl] || [];

      if (act === "stop") {
        try {
          if (window._jarvisYtPlayer && typeof window._jarvisYtPlayer.stopVideo === "function") {
            window._jarvisYtPlayer.stopVideo();
          }
        } catch (e) {}
        document.getElementById("player-stage").innerHTML = `<div style="color:var(--muted);">Playback stopped.</div>`;
        document.getElementById("now-pl-label").textContent = "STOPPED";
        await fetch("/playlists/play", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ action: "stop", playlist: selectedPl, user })
        }).catch(() => {});
        return;
      }

      if (tracks.length > 0 && (act === "next" || act === "prev" || act === "shuffle")) {
        let targetIdx = 0;
        const cur = typeof activeIdx === "number" && activeIdx >= 0 ? activeIdx : 0;
        if (act === "next") {
          targetIdx = (cur + 1) % tracks.length;
        } else if (act === "prev") {
          targetIdx = (cur - 1 + tracks.length) % tracks.length;
        } else if (act === "shuffle") {
          targetIdx = tracks.length > 1 ? Math.floor(Math.random() * tracks.length) : 0;
          if (tracks.length > 1 && targetIdx === cur) {
            targetIdx = (cur + 1) % tracks.length;
          }
        }
        await playTrackAt(targetIdx);
        return;
      }

      const res = await fetch("/playlists/play", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: act, playlist: selectedPl, index: activeIdx, user })
      });
      const d = await res.json();
      applyPlaybackResponse(d, d.song || "");
    }

    async function addSongToSelected() {
      const song = document.getElementById("add-song-inp").value.trim();
      const user = document.getElementById("user-name").value.trim();
      if (!song || !selectedPl) return;
      await fetch("/playlists/play", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "add_song", playlist: selectedPl, song, user })
      });
      document.getElementById("add-song-inp").value = "";
      await refreshPlaylists();
    }

    async function createNewUserPlaylist() {
      const name = document.getElementById("new-pl-inp").value.trim();
      const user = document.getElementById("user-name").value.trim();
      if (!name) return;
      await fetch("/playlists/play", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "create_playlist", playlist: name, user })
      });
      document.getElementById("new-pl-inp").value = "";
      selectedPl = name.toLowerCase();
      await refreshPlaylists();
    }

    refreshPlaylists();
  </script>
<!-- JARVIS Browser Audio Player Bar -->
<div id="jarvis-player-bar" style="position:fixed;bottom:0;left:0;right:0;z-index:9999;background:rgba(9,18,36,0.94);backdrop-filter:blur(14px);border-top:1px solid rgba(0,243,255,0.28);padding:10px 18px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;">
  <div style="display:flex;align-items:center;gap:10px;min-width:180px;flex:1;">
    <span style="width:10px;height:10px;border-radius:50%;background:#00f3ff;box-shadow:0 0 8px #00f3ff;display:inline-block;" id="jp-dot"></span>
    <div style="overflow:hidden;">
      <div style="font-size:0.68rem;letter-spacing:1.2px;color:#00f3ff;font-weight:700;text-transform:uppercase;">Now Playing</div>
      <div id="jp-title" style="font-size:0.9rem;color:#f8fafc;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:260px;">Nothing queued</div>
    </div>
  </div>
  <div style="display:flex;align-items:center;gap:8px;flex:1;justify-content:center;">
    <input id="jp-query" type="text" placeholder="Search song to play..." style="background:rgba(2,6,16,0.9);border:1px solid rgba(255,255,255,0.2);color:#fff;padding:7px 12px;border-radius:10px;font-size:0.85rem;width:190px;outline:none;" />
    <button id="jp-play-btn" style="background:#fa2d48;color:#fff;border:none;padding:7px 14px;border-radius:10px;font-weight:700;font-size:0.85rem;cursor:pointer;">Play</button>
    <button id="jp-stop-btn" style="background:rgba(255,255,255,0.12);color:#fff;border:1px solid rgba(255,255,255,0.2);padding:7px 12px;border-radius:10px;font-size:0.85rem;cursor:pointer;">Stop</button>
  </div>
  <div style="display:flex;align-items:center;gap:8px;">
    <span style="font-size:0.75rem;color:#94a3b8;">Vol</span>
    <input id="jp-vol" type="range" min="0" max="100" value="80" style="width:90px;accent-color:#00f3ff;cursor:pointer;" />
  </div>
  <audio id="jp-audio" preload="none"></audio>
</div>
<script>
(function() {
  const audio = document.getElementById("jp-audio");
  const titleEl = document.getElementById("jp-title");
  const queryEl = document.getElementById("jp-query");
  const playBtn = document.getElementById("jp-play-btn");
  const stopBtn = document.getElementById("jp-stop-btn");
  const volEl = document.getElementById("jp-vol");
  let lastUrl = "";

  audio.volume = 0.8;
  let proxyRetried = false;
  audio.addEventListener("error", () => {
    if (!proxyRetried && audio.src && !audio.src.includes("/music/proxy")) {
      proxyRetried = true;
      titleEl.textContent = (titleEl.textContent || "Track") + " (retrying via proxy...)";
      audio.src = "/music/proxy?t=" + Date.now();
      audio.play().catch(() => { playBtn.textContent = "Play"; });
    }
  });

  async function syncState() {
    try {
      const res = await fetch("/music/state");
      if (!res.ok) return;
      const st = await res.json();
      if (st.now_playing) titleEl.textContent = st.now_playing;
      if (st.stream_url && st.stream_url !== lastUrl) {
        lastUrl = st.stream_url;
        audio.src = st.stream_url;
        if (st.playing) {
          audio.play().catch(() => { playBtn.textContent = "Play"; });
          playBtn.textContent = "Pause";
        }
      }
      if (!st.playing && !audio.paused) {
        audio.pause();
        playBtn.textContent = "Play";
      }
    } catch (_) {}
  }

  async function playQuery() {
    const q = queryEl.value.trim();
    if (!q) {
      if (audio.src) {
        if (audio.paused) {
          await audio.play().catch(() => {});
          playBtn.textContent = "Pause";
          fetch("/music/control", { method: "POST", headers: {"Content-Type":"application/json"}, body: JSON.stringify({action:"resume"}) });
        } else {
          audio.pause();
          playBtn.textContent = "Play";
          fetch("/music/control", { method: "POST", headers: {"Content-Type":"application/json"}, body: JSON.stringify({action:"pause"}) });
        }
      }
      return;
    }
    titleEl.textContent = "Loading " + q + "...";
    playBtn.textContent = "...";
    try {
      const res = await fetch("/music/control", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ action: "play", query: q })
      });
      const data = await res.json();
      if (data.ok && data.stream_url) {
        lastUrl = data.stream_url;
        titleEl.textContent = data.now_playing || q;
        audio.src = data.stream_url;
        await audio.play().catch(() => {});
        playBtn.textContent = "Pause";
        queryEl.value = "";
      } else {
        titleEl.textContent = "Error: " + (data.error || "Could not load track");
        playBtn.textContent = "Play";
      }
    } catch (err) {
      titleEl.textContent = "Network error loading track";
      playBtn.textContent = "Play";
    }
  }

  playBtn.addEventListener("click", playQuery);
  queryEl.addEventListener("keydown", (e) => { if (e.key === "Enter") playQuery(); });
  stopBtn.addEventListener("click", () => {
    audio.pause();
    audio.src = "";
    lastUrl = "";
    titleEl.textContent = "Stopped";
    playBtn.textContent = "Play";
    fetch("/music/control", { method: "POST", headers: {"Content-Type":"application/json"}, body: JSON.stringify({action:"stop"}) });
  });
  volEl.addEventListener("input", () => {
    audio.volume = volEl.value / 100;
  });

  syncState();
  setInterval(syncState, 2500);
})();
</script>

</html>"""
    return HTMLResponse(html)

@app.get("/comms", response_class=HTMLResponse)
async def comms_page():
    return HTMLResponse(content=JARVIS_COMMS_HTML)

@app.post("/comms/group/create")
async def comms_create_group(payload: dict):
    label = str(payload.get("name", "")).strip()[:32]
    creator = str(payload.get("creator", "System")).strip()[:24] or "System"
    if not label:
        return {"ok": False}
    tid = _jarvis_group_thread_id(label)
    store = Jarvis_load_comms_store()
    store["groups"][tid] = label
    store["threads"].setdefault(tid, [])
    if not store["threads"][tid]:
        store["threads"][tid].append({
            "sender": "Jarvis",
            "text": f"Group channel #{label} created by {creator}.",
            "time": datetime.now().strftime("%I:%M %p").lstrip("0"),
        })
    Jarvis_save_comms_store(store)
    return {"ok": True, "target": tid, "label": label}

@app.get("/comms/feed")
async def comms_feed(user: str = "", target: str = "general"):
    now = time.time()
    clean_user = (user or "").strip()[:24]
    store = Jarvis_load_comms_store()

    if clean_user:
        JARVIS_COMMS_ONLINE[clean_user] = now
        if clean_user not in store["users"]:
            store["users"].append(clean_user)
            Jarvis_save_comms_store(store)

    active = [u for u, ts in list(JARVIS_COMMS_ONLINE.items()) if now - ts <= 15.0]
    for u in list(JARVIS_COMMS_ONLINE.keys()):
        if u not in active:
            del JARVIS_COMMS_ONLINE[u]

    clean_target = (target or "general").strip()[:40] or "general"
    groups = store.get("groups", {"general": "General"})

    if clean_target == "general" or clean_target.startswith("grp:") or clean_target in groups:
        thread_id = clean_target
    elif not clean_user:
        thread_id = "general"
    else:
        thread_id = _Jarvis_dm_thread_id(clean_user, clean_target)

    threads = store.get("threads", {})
    counts = {}
    for g_key in groups:
        counts[g_key] = len(threads.get(g_key, []))
    if clean_user:
        for other in store.get("users", []):
            if other != clean_user:
                tid = _Jarvis_dm_thread_id(clean_user, other)
                counts[other] = len(threads.get(tid, []))

    return {
        "online": sorted(active),
        "users": sorted(store.get("users", []), key=lambda x: x.lower()),
        "groups": groups,
        "counts": counts,
        "messages": threads.get(thread_id, []),
    }

if "JARVIS_COMMS_ONLINE" not in globals():
    JARVIS_COMMS_ONLINE = {}

def _Jarvis_dm_thread_id_safe(user_a: str, user_b: str) -> str:
    pair = sorted([user_a.strip().lower(), user_b.strip().lower()])
    return f"dm:{pair[0]}::{pair[1]}"

@app.post("/comms/send")
async def comms_send(payload: dict):
    import traceback as _tb
    try:
        sender = str(payload.get("sender", "Guest")).strip()[:24] or "Guest"
        target = str(payload.get("target", "general")).strip()[:40] or "general"
        text = str(payload.get("text", "")).strip()[:1000]
        if not text:
            return {"ok": False, "error": "Empty message"}

        JARVIS_COMMS_ONLINE[sender] = time.time()
        store = Jarvis_load_comms_store()
        if sender not in store["users"]:
            store["users"].append(sender)

        groups = store.get("groups", {"general": "General"})
        if target == "general" or target.startswith("grp:") or target in groups:
            thread_id = target
        else:
            if target not in store["users"]:
                store["users"].append(target)
            dm_fn = globals().get("_Jarvis_dm_thread_id", _Jarvis_dm_thread_id_safe)
            thread_id = dm_fn(sender, target)

        msg_time = time.strftime("%I:%M %p").lstrip("0")
        store["threads"].setdefault(thread_id, []).append({
            "sender": sender,
            "text": text,
            "time": msg_time,
        })
        Jarvis_save_comms_store(store)
        return {"ok": True}
    except Exception as _err:
        print("COMMS_SEND_ERROR:", _tb.format_exc())
        return {"ok": False, "error": f"{type(_err).__name__}: {_err}"}


JARVIS_CALL_SIGNALS = {}

@app.post("/comms/call/signal")
async def comms_call_signal(payload: dict):
    to_user = str(payload.get("to", "")).strip()[:24]
    from_user = str(payload.get("from", "")).strip()[:24]
    sig_type = str(payload.get("type", "")).strip()
    if not to_user or not from_user or not sig_type:
        return {"ok": False}
    JARVIS_CALL_SIGNALS.setdefault(to_user, []).append({
        "from": from_user,
        "type": sig_type,
        "data": payload.get("data"),
        "mode": payload.get("mode", "audio"),
        "ts": time.time(),
    })
    JARVIS_CALL_SIGNALS[to_user] = JARVIS_CALL_SIGNALS[to_user][-30:]
    return {"ok": True}

@app.get("/comms/call/poll")
async def comms_call_poll(user: str = ""):
    clean_user = (user or "").strip()[:24]
    if not clean_user:
        return {"signals": []}
    now = time.time()
    sigs = [x for x in JARVIS_CALL_SIGNALS.pop(clean_user, []) if now - x.get("ts", 0) < 45]
    return {"signals": sigs}

@app.get("/now-playing")
async def now_playing():
    st = JARVIS_MUSIC_STATE["status"]
    title = JARVIS_MUSIC_STATE["title"]
    vol = JARVIS_MUSIC_STATE["volume"]
    if st == "playing" and title:
        return {"playing": True, "title": title, "display": f"Now Playing: {title} ({vol}%)"}
    if st == "paused" and title:
        return {"playing": False, "title": title, "display": f"Paused: {title} ({vol}%)"}
    return {"playing": False, "title": "", "display": "Nothing playing"}



# === LOCAL WINDOWS PC VOICE & APP COMMANDS ===
import subprocess, webbrowser, datetime, ctypes
try:
    import psutil
except ImportError:
    psutil = None

def _send_win_key(vk_code: int, presses: int = 1):
    for _ in range(presses):
        ctypes.windll.user32.keybd_event(vk_code, 0, 0, 0)
        ctypes.windll.user32.keybd_event(vk_code, 0, 2, 0)

def _jarvis_pc_command(raw_text: str):
    if not raw_text:
        return None
    q = raw_text.lower().strip().rstrip("?.!")

    # 1. Volume controls (VK_VOLUME_MUTE=0xAD, DOWN=0xAE, UP=0xAF)
    if any(k in q for k in ["mute", "unmute"]):
        _send_win_key(0xAD, 1)
        return "Audio mute toggled, sir."
    if "volume up" in q or "turn up the volume" in q or "louder" in q:
        _send_win_key(0xAF, 5)
        return "Volume increased."
    if "volume down" in q or "turn down the volume" in q or "quieter" in q:
        _send_win_key(0xAE, 5)
        return "Volume decreased."

    # 2. System stats & battery
    if any(k in q for k in ["cpu", "ram", "memory", "system stats", "system status", "diagnostics", "battery"]):
        parts = []
        if psutil:
            cpu = psutil.cpu_percent(interval=0.2)
            mem = psutil.virtual_memory()
            parts.append(f"CPU load is at {cpu}% and memory usage is at {mem.percent}% ({round(mem.used / (1024**3), 1)} of {round(mem.total / (1024**3), 1)} GB).")
            batt = psutil.sensors_battery()
            if batt:
                plug = "plugged in" if batt.power_plugged else "on battery"
                parts.append(f"Battery is at {round(batt.percent)}% and {plug}.")
        else:
            parts.append("Telemetry module psutil is initializing.")
        return " ".join(parts)

    # 3. Time & date
    if "what time" in q or "current time" in q:
        return f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}."
    if "what date" in q or "today's date" in q or "what day is it" in q:
        return f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')}."

    # 4. Open apps & websites
    if q.startswith("open ") or q.startswith("launch ") or q.startswith("start "):
        target = q.split(" ", 1)[1].strip()
        apps = {
            "notepad": ("notepad.exe", "Opening Notepad."),
            "calculator": ("calc.exe", "Opening Calculator."),
            "calc": ("calc.exe", "Opening Calculator."),
            "command prompt": ("cmd.exe", "Launching Command Prompt."),
            "cmd": ("cmd.exe", "Launching Command Prompt."),
            "powershell": ("powershell.exe", "Launching PowerShell."),
            "task manager": ("taskmgr.exe", "Opening Task Manager."),
            "explorer": ("explorer.exe", "Opening File Explorer."),
            "file explorer": ("explorer.exe", "Opening File Explorer."),
            "paint": ("mspaint.exe", "Opening Paint."),
            "chrome": ("chrome.exe", "Launching Google Chrome."),
            "google chrome": ("chrome.exe", "Launching Google Chrome."),
            "edge": ("msedge.exe", "Launching Microsoft Edge."),
            "vs code": ("code", "Launching Visual Studio Code."),
            "vscode": ("code", "Launching Visual Studio Code."),
            "spotify": ("spotify:", "Opening Spotify."),
            "discord": ("discord:", "Opening Discord."),
            "settings": ("ms-settings:", "Opening Windows Settings."),
        }
        sites = {
            "youtube": ("https://www.youtube.com", "Opening YouTube."),
            "gmail": ("https://mail.google.com", "Opening Gmail."),
            "github": ("https://github.com", "Opening GitHub."),
            "google": ("https://www.google.com", "Opening Google."),
        }
        for key, (cmd, reply) in apps.items():
            if key in target:
                try:
                    os.startfile(cmd)
                except Exception:
                    subprocess.Popen(cmd, shell=True)
                return reply
        for key, (url, reply) in sites.items():
            if key in target:
                webbrowser.open(url)
                return reply

    return None
def chat(req: ChatRequest):
    _user_msg = getattr(req, "message", None) or getattr(req, "prompt", None) or getattr(req, "text", None) or getattr(req, "query", None) or ""
    _pc_reply = _jarvis_pc_command(_user_msg)
    if _pc_reply:
        return {"reply": _pc_reply, "response": _pc_reply, "text": _pc_reply}
    return jarvis.think(req.text)


# === END LOCAL WINDOWS PC COMMANDS ===

@app.post("/chat")
def chat(req: ChatRequest):
    import traceback as _tb
    try:
        _user_msg = (getattr(req, "message", None) or getattr(req, "prompt", None) or getattr(req, "text", "") or "").strip()
        _ta_hit = jarvis_handle_timer_alarm(_user_msg)
        if _ta_hit:
            return {"ok": True, "reply": _ta_hit["reply"], "response": _ta_hit["reply"]}
        _m_mr_add = re.match(r"^(?:add|include)\s+(.+?)\s+(?:to|in)\s+(?:my\s+)?morning\s+routine$", _user_msg, re.I)
        if _m_mr_add:
            _item = _m_mr_add.group(1).strip()
            _cfg = Jarvis_load_mr_config()
            if "." in _item and not _item.lower().endswith(".exe"):
                _url = _item if _item.startswith(("http://", "https://")) else "https://" + _item
                if _url not in _cfg["urls"]:
                    _cfg["urls"].append(_url)
                Jarvis_save_mr_config(_cfg)
                _rep = f"Added {_url} to your Morning Routine."
            else:
                _known = {
                    "discord": os.path.expandvars(r"%LOCALAPPDATA%\Discord\Update.exe"),
                    "spotify": os.path.expandvars(r"%APPDATA%\Spotify\Spotify.exe"),
                    "notepad": r"C:\Windows\System32\notepad.exe",
                }
                _exe = _known.get(_item.lower(), _item)
                _cfg["apps"].append({"label": _item.title(), "path": _exe})
                Jarvis_save_mr_config(_cfg)
                _rep = f"Added {_item.title()} to your Morning Routine."
            return {"ok": True, "reply": _rep, "response": _rep}

        _m_mr_rm = re.match(r"^(?:remove|delete)\s+(.+?)\s+from\s+(?:my\s+)?morning\s+routine$", _user_msg, re.I)
        if _m_mr_rm:
            _target = _m_mr_rm.group(1).strip().lower()
            _cfg = Jarvis_load_mr_config()
            _cfg["urls"] = [u for u in _cfg["urls"] if _target not in u.lower()]
            _cfg["apps"] = [a for a in _cfg["apps"] if _target not in a.get("label", "").lower()]
            Jarvis_save_mr_config(_cfg)
            _rep = f"Removed '{_target}' from your Morning Routine."
            return {"ok": True, "reply": _rep, "response": _rep}

        if re.search(r"\b(?:show|list|what(?:'s| is) in)\s+(?:my\s+)?morning\s+routine\b", _user_msg, re.I):
            _cfg = Jarvis_load_mr_config()
            _apps = ", ".join(a.get("label", "") for a in _cfg.get("apps", [])) or "None"
            _urls = ", ".join(_cfg.get("urls", [])) or "None"
            _rep = f"Morning Routine ? Apps: {_apps} | URLs: {_urls} | Default Playlist: {_cfg.get('default_playlist', 'worship')}"
            return {"ok": True, "reply": _rep, "response": _rep}

        _m_note = re.match(r"^(?:note|journal|log\s+note|save\s+note|voice\s+note)[:\s-]+(.+)$", _user_msg, re.I)
        if _m_note:
            _saved = Jarvis_add_note(_m_note.group(1))
            _rep = f"Saved journal note ({_saved.get('timestamp', 'now')}): {_saved.get('text', '')}"
            return {"ok": True, "reply": _rep, "response": _rep}

        if re.search(r"\b(?:show|read|list|open)\s+(?:my\s+)?(?:daily\s+)?(?:notes|journal)\b", _user_msg, re.I):
            _all_n = Jarvis_load_notes()[:5]
            if not _all_n:
                _rep = "Your journal log is empty. Say 'Note: your message' to save one."
            else:
                _lines = [f"[{n.get('timestamp','')}] {n.get('text','')}" for n in _all_n]
                _rep = "Recent Journal Notes:\n" + "\n".join(_lines)
            return {"ok": True, "reply": _rep, "response": _rep}

        if re.search(r"\b(?:weather|forecast|temperature)\b", _user_msg, re.I) and len(_user_msg) < 60:
            _wx = Jarvis_fetch_ramona_weather()
            _rep = f"Ramona, CA Weather: {_wx.get('summary', 'Unavailable')}."
            return {"ok": True, "reply": _rep, "response": _rep}

        _pl_hit = jarvis_handle_user_playlist_command(_user_msg, getattr(req, "user", "") or "")
        if _pl_hit:
            _np = JARVIS_QUEUE_STATE.get("playlist_name", "")
            return {
                "ok": True,
                "reply": _pl_hit,
                "response": _pl_hit,
                "now_playing": _np,
                "music_volume": getattr(jarvis, "music_volume", 80),
            }
        _vlc_hit = jarvis_handle_music_vlc(_user_msg)
        if _vlc_hit:
            return {"ok": True, "reply": _vlc_hit["reply"], "response": _vlc_hit["reply"]}
        _sys_hit = jarvis_handle_system_command(_user_msg)
        if _sys_hit:
            return {"ok": True, "reply": _sys_hit["reply"], "response": _sys_hit["reply"]}

        reply = jarvis.think(_user_msg)
        if isinstance(reply, dict):
            return reply
        _hud_state = getattr(jarvis, "hud_state", None) or {}
        return {
            "reply": str(reply),
            "theme": getattr(jarvis, "theme", "cyan"),
            "timer_end": getattr(jarvis, "timer_end", 0),
            "timer_name": getattr(jarvis, "timer_name", ""),
            "alarms": getattr(jarvis, "active_alarms", []),
            "now_playing": _hud_state.get("now_playing", ""),
            "music_volume": getattr(jarvis, "music_volume", 80),
        }
    except Exception as _chat_err:
        print("CHAT_ENDPOINT_ERROR:", _tb.format_exc())
        return {
            "reply": f"System notice: {type(_chat_err).__name__}: {_chat_err}",
            "theme": getattr(jarvis, "theme", "cyan"),
            "timer_end": 0,
            "timer_name": "",
            "alarms": [],
            "now_playing": "",
            "music_volume": 80,
        }



class JarvisHUD(ctk.CTk):
    def __init__ (self, Jarvis_bot):
        super().__init__()
        self.jarvis = Jarvis_bot
        self.jarvis.hud = self
        self.hide_timer = None
        self.protocol("WM_DELETE_WINDOW", self.hide_to_tray)
        self.setup_tray_icon()
        if "--minimized" in sys.argv:
            self.after(100, self.hide_to_tray)
        self.themes = {
            "ocean": "#061428", "forest": "#061812", "midnight": "#0E0C1E",
            "ember": "#1C0E0A", "slate": "#0B111C", "cyber": "#140724"
        }
        self.current_theme_name = "slate"
        self.title("Jarvis")
        self.geometry("540x680")
        self.after(0, lambda: self.state("zoomed"))

        self.overlay = ctk.CTkFrame(self, fg_color="transparent")
        self.overlay.pack(fill="both", expand=True)
        self.set_daily_background()        
        header = ctk.CTkFrame(self.overlay, fg_color="#0D1424")
        header.pack(fill="x", padx=16, pady=(16, 8))
        title_label = ctk.CTkLabel(header, text="Jarvis", text_color="#38BDF8")
        title_label.pack(side="left", padx=16, pady=12)
        self.status_label = ctk.CTkLabel(header, text="â— INITIALIZING", text_color="#94A3B8")
        self.status_label.pack(side="right", padx=16, pady=(16,8))
        self.telemetry_label = ctk.CTkLabel(header, text="CPU: 0% | RAM: 0% | BAT: --", text_color="#64748B")
        self.telemetry_label.pack(side="right", padx=16, pady=(16,8))
        
        timer_card = ctk.CTkFrame(self.overlay, fg_color="#0D1424")
        timer_card.pack(fill="x", padx=16, pady=6)
        self.timer_label = ctk.CTkLabel(timer_card, text="No active timer", text_color="#64748B")       
        self.timer_label.pack(pady=10)
        
        self.alarms_label = ctk.CTkLabel(self.overlay, text="No active alarms", text_color="#94A3B8")
        self.alarms_label.pack(pady=5)
        music_card = ctk.CTkFrame(self.overlay, fg_color="#0D1424")
        music_card.pack(fill="x", padx=16, pady=4)
        self.now_playing_label = ctk.CTkLabel(
            music_card,
            text="ðŸŽµ Nothing playing",
            text_color="#64748B"
        )
        self.now_playing_label.pack(pady=8)

        quick_bar = ctk.CTkFrame(self.overlay, fg_color="transparent")
        quick_bar.pack(fill="x", padx=16, pady=(2, 6))
        actions = [("ðŸ“… Schedule", "what's today's schedule"),
                   ("â›… Weather", "what's the weather"),
                   ("ðŸž Sourdough", "sourdough recipe"),
                   ("ðŸŽ¨ Theme", "change background"),
                   ("ðŸ”‡ Mute", "mute"),
                   ("ðŸ’» Reload", "RELOAD_HUD"),
                   ("â†© Undo", "undo upgrade")
                   ]
        for label, cmd in actions:
            ctk.CTkButton(quick_bar,
                        text=label,
                        height=30,
                        fg_color="#111C33",
                        text_color="#38BDF8",
                        command=lambda c=cmd: self.run_quick_action(c),
                          ).pack(side="left", expand=True, fill="x", padx=3)
        ctk.CTkButton(quick_bar,
            text="âœ‹ Never Mind",
            height=30,
            fg_color="#3b1219",
            text_color="#F87171",
            command=self.never_mind).pack(side="left", expand=True,fill="x", padx=3)
        self.chat_box = ctk.CTkTextbox(self.overlay, fg_color="#0B1120", text_color="#E2E8F0", wrap="word")
        self.chat_box.pack(fill="both", expand=True, padx=16, pady=8)
        self.chat_box.configure(state="disabled")     
        input_bar = ctk.CTkFrame(self.overlay, fg_color="transparent")
        input_bar.pack(fill="x", padx=16, pady=(4, 16))   
        self.entry = ctk.CTkEntry(input_bar, placeholder_text="Type a command...", fg_color="#CBD3E8")
        self.entry.pack(side="left", fill="x", expand=True, padx=(0,8))
        send_button = ctk.CTkButton(input_bar, text="Send", width=75, command=self.send_typed)
        send_button.pack(side="right")
        self.entry.bind("<Return>", self.send_typed)
        orig_speak = self.jarvis.speak
        def wrapped_speak(*args, **kwargs):
            self.after(0, self.show_hud)
            return orig_speak(*args, **kwargs)
        self.jarvis.speak = wrapped_speak
        def ui_speak(text):
            if not getattr(self.jarvis, "cancel_speech", False):
                self.jarvis.cancel_speech = False
                self.append_chat("jarvis", text)
                orig_speak(text)
        self.jarvis.speak = ui_speak
        threading.Thread(target=self.init_startup, daemon=True).start()
        self.update_ui_elements()        

    def set_daily_background(self):
        theme_names = list(self.themes.keys())
        self.current_theme_name = random.choice([t for t in theme_names if t != self.current_theme_name])
        hex_color = self.themes[self.current_theme_name]
        self.configure(fg_color=hex_color)
        self.overlay.configure(fg_color=hex_color)
    def _create_tray_image(self):
        img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        draw.ellipse((4, 4, 60, 60), fill="#0D1424", outline="#38BDF8", width=5)
        draw.ellipse((20, 20, 44, 44), fill="#38BDF8")
        return img

    def setup_tray_icon(self):
        menu = pystray.Menu(
            pystray.MenuItem("Show Jarvis", lambda icon, item: self.after(0, self.show_hud), default=True),
            pystray.MenuItem("Hide to Tray", lambda icon, item: self.after(0, self.hide_to_tray)),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Quit", lambda icon, item: self.after(0, self.quit_app))

        )
        self.tray_icon = pystray.Icon("Jarvis", self._create_tray_image(), "Jarvis", menu)
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def show_hud(self):
        self.deiconify()
        self.state("zoomed")
        self.lift()
        self.focus_force()
        self.reset_hide_timer()
    def update_now_playing(self, text, active=True):
        color = "#38BDF8" if active else "#64748B"
        self.after(0, lambda: self.now_playing_label.configure(text=text, text_color=color))

    def hide_to_tray(self):
        if self.hide_timer:
            self.after_cancel(self.hide_timer)
            self.hide_timer = None
        self.withdraw()

    def reset_hide_timer(self, delay_ms=15000):
        if self.hide_timer:
            self.after_cancel(self.hide_timer)
        self.hide_timer = self.after(delay_ms, self.hide_to_tray)

    def quit_app(self):
        if hasattr(self, "tray_icon"):
            self.tray_icon.stop()
        self.destroy()
        def quit_app(self):
            self.jarvis.stop_music()
            if hasattr(self, "tray_icon"):
                self.tray_icon.stop()
        self.destroy()
        sys.exit(0)
        sys.exit(0)
    def init_startup(self):
        self.voice_loop()

    def never_mind(self):
        self.jarvis.cancel_speech = True
        sd.stop()
        self.jarvis.chat_history = self.jarvis.chat_history[:-2]
        self.append_chat("jarvis", "Understood, cancelling")
        self.set_status("â— LISTENING", "#22C55E")

    def send_typed(self, event=None):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, "end")
        self.append_chat("You", text)

        def _task():
            self.set_status("â— THINKING", "#A855F7")
            reply = self.jarvis.think(text)
            self.jarvis.speak(reply)
        threading.Thread(target=_task, daemon=True).start()

    def run_quick_action(self, command_text):
        if command_text == "RELOAD_HUD":
            os.execv(sys.executable, [sys.executable] + sys.argv)
            return
        self.append_chat("You", command_text)
        def _task():
            self.set_status("â— THINKING", "#A855F7")
            reply = self.jarvis.think(command_text)
            self.jarvis.speak(reply)
        threading.Thread(target=_task, daemon=True).start()


    def voice_loop(self):
        awake = True
        self.set_status("â— LISTENING", "#22C55E")
        try:
            self.jarvis.speak("Online and ready.")
        except Exception as e:
            print(f"[STARTUP SPEAK ERROR] {e}")
        while True:
            self.jarvis.cancel_speech = False
            if awake:
                self.set_status("â— LISTENING", "#22C55E")
            else:
                self.set_status("â— STANDING BY", "#F59E0B")

            heard = self.jarvis.listen(awake)
            if not heard:
                continue

            self.append_chat("You", heard)

            cmd = heard.lower().strip()

            if not awake:
                if cmd in ("vision", "jarvis"):
                    awake = True
                    self.jarvis.speak("At your service.")
                continue

            if "quit" in cmd or "dismiss" in cmd or "go to sleep" in cmd:
                self.jarvis.speak("Standing by in the tray.")
                self.after(0, self.hide_to_tray)
                continue

            if "sleep" in cmd:
                awake = False
                if hasattr(self.jarvis, "chat_history"):
                    self.jarvis.chat_history.clear()
                self.jarvis.speak("Standing by.")
                continue

            if cmd.startswith("play "):
                song = cmd.replace("play ", "", 1).strip()
                self.jarvis.speak(f"Searching for {song}.")
                self.update_now_playing(f"ðŸŽµ Loading: {song}...", active=True)
                def _start_track(q=song):
                    try:
                        title = self.jarvis.play_music(q)
                        self.update_now_playing(f"ðŸŽµ Now Playing: {title} ({self.jarvis.music_volume}%)", active=True)
                        self.jarvis.speak(f"Now playing {title}.")
                    except Exception:
                        self.update_now_playing("ðŸŽµ Nothing playing", active=False)
                        self.jarvis.speak("I couldn't load that track.")
                threading.Thread(target=_start_track, daemon=True).start()
                continue

            if "music volume" in cmd or "song volume" in cmd:
                match = re.search(r"\b(\d{1,3})\b", cmd)
                if match:
                    vol = self.jarvis.set_music_volume(int(match.group(1)))
                    current_text = self.now_playing_label.cget("text")
                    if "Now Playing:" in current_text:
                        base_title = current_text.rsplit(" (", 1)[0]
                        self.update_now_playing(f"{base_title} ({vol}%)", active=True)
                    self.jarvis.speak(f"Music volume set to {vol} percent.")
                continue

            if "pause music" in cmd or cmd == "pause":
                if self.jarvis.pause_music():
                    current_text = self.now_playing_label.cget("text").replace("Now Playing:", "Paused:")
                    self.update_now_playing(current_text, active=False)
                    self.jarvis.speak("Music paused.")
                continue

            if "resume music" in cmd or "unpause" in cmd or cmd == "resume":
                if self.jarvis.resume_music():
                    current_text = self.now_playing_label.cget("text").replace("Paused:", "Now Playing:")
                    self.update_now_playing(current_text, active=True)
                    self.jarvis.speak("Resuming music.")
                continue

            if "stop music" in cmd or "stop playing" in cmd:
                self.jarvis.stop_music()
                self.update_now_playing("ðŸŽµ Nothing playing", active=False)
                self.jarvis.speak("Music stopped.")
                continue

            self.set_status("â— THINKING", "#080808")
            reply = self.jarvis.think(heard)
            self.jarvis.speak(reply)

    def set_status(self, text, color):
        self.after(0, lambda: self.status_label.configure(text=text, text_color=color))

    def append_chat(self, sender, message):
        def _write():
            self.chat_box.configure(state="normal")
            self.chat_box.insert("end", f"{sender}: {message}\n\n")
            self.chat_box.see("end")
            self.chat_box.configure(state="disabled")
        self.after(0, _write)
            
    def update_ui_elements(self):
        now = time.time()
        if now - getattr(self, "_last_telemetry", 0) >= 2.0:
            self._last_telemetry = now
            cpu = psutil.cpu_percent(interval=None)
            ram = psutil.virtual_memory().percent
            batt = psutil.sensors_battery()
            batt_str = f"{batt.percent}%" if batt else "N/A"
            self.telemetry_label.configure(text=f"CPU: {cpu}% | RAM: {ram}% | BAT: {batt_str}")

        if self.jarvis.active_timer and self.jarvis.active_timer.is_alive() and self.jarvis.timer_end:
             remaining = max(int(self.jarvis.timer_end - time.time()),0)
             mins, secs = divmod(remaining, 60)
             self.timer_label.configure(text=f"â± {mins:02d}:{secs:02d}", text_color="#38BDF8")
        else:
            self.timer_label.configure(text=f"No active timer", text_color="#64748B")
        
        if self.jarvis.active_alarms:
            alarm_text = "Alarm: " + ", ".join([f"{a['name']} at {a['time']}" for a in self.jarvis.active_alarms])
            self.alarms_label.configure(text=alarm_text)
        else:
            self.alarms_label.configure(text="No active alarms")
        self.after(500, self.update_ui_elements)







# app initialized above








@app.get("/forge")
@app.get("/forge/")
@app.get("/app-forge")
@app.get("/builder")
async def app_forge_page():
    from fastapi.responses import HTMLResponse
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PAGE FORGE // VISION AI</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", sans-serif;
      background: radial-gradient(circle at 18% 12%, rgba(0, 243, 255, 0.14), transparent 42%),
                  radial-gradient(circle at 82% 85%, rgba(236, 72, 153, 0.12), transparent 45%), #040914;
      color: #f8fafc;
      min-height: 100vh;
      padding: 20px 18px 36px;
    }
    .topbar {
      max-width: 1220px;
      margin: 0 auto 18px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }
    .nav-links { display: flex; gap: 10px; flex-wrap: wrap; }
    .nav-links a {
      text-decoration: none;
      color: #cbd5e1;
      background: rgba(15, 23, 42, 0.85);
      border: 1px solid rgba(255, 255, 255, 0.14);
      padding: 8px 14px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 700;
    }
    .nav-links a:hover { border-color: #00f3ff; color: #00f3ff; }
    .grid {
      max-width: 1220px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: 390px 1fr;
      gap: 18px;
    }
    @media (max-width: 920px) { .grid { grid-template-columns: 1fr; } }
    .card {
      background: rgba(14, 24, 44, 0.86);
      border: 1px solid rgba(255, 255, 255, 0.15);
      border-radius: 22px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 13px;
    }
    label { font-size: 0.75rem; font-weight: 700; letter-spacing: 0.8px; color: #94a3b8; text-transform: uppercase; }
    input, textarea, select {
      width: 100%;
      background: rgba(2, 6, 16, 0.9);
      border: 1px solid rgba(255, 255, 255, 0.2);
      color: #f8fafc;
      padding: 11px 13px;
      border-radius: 13px;
      font-size: 0.92rem;
      font-family: inherit;
      outline: none;
    }
    input:focus, textarea:focus, select:focus { border-color: #00f3ff; }
    textarea { min-height: 92px; resize: vertical; }
    .row2 { display: grid; grid-template-columns: 1fr 90px; gap: 10px; }
    .btn {
      border: none;
      padding: 12px 16px;
      border-radius: 13px;
      font-weight: 800;
      font-size: 0.9rem;
      cursor: pointer;
    }
    .btn-primary { background: linear-gradient(135deg, #00f3ff, #38bdf8); color: #03101f; }
    .btn-save { background: linear-gradient(135deg, #ec4899, #be185d); color: #fff; }
    .btn-ghost { background: rgba(255, 255, 255, 0.08); color: #e2e8f0; border: 1px solid rgba(255, 255, 255, 0.16); }
    .btn:disabled { opacity: 0.55; cursor: not-allowed; }
    iframe {
      width: 100%;
      height: 580px;
      border: 1px solid rgba(255, 255, 255, 0.16);
      border-radius: 18px;
      background: #0b1120;
    }
    .saved-list { display: flex; flex-direction: column; gap: 8px; max-height: 220px; overflow-y: auto; }
    .saved-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      background: rgba(2, 6, 16, 0.7);
      border: 1px solid rgba(255, 255, 255, 0.1);
      padding: 9px 12px;
      border-radius: 12px;
      font-size: 0.85rem;
    }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <div class="topbar">
    <div>
      <div style="font-size:0.74rem; font-weight:800; letter-spacing:1.4px; color:#00f3ff;">AUTONOMOUS APP STUDIO</div>
      <h1 style="font-size:1.65rem;">Page Forge</h1>
    </div>
    <div class="nav-links">
      <a href="/">Home</a>
      <a href="/store">App Store</a>
      <a href="/workbench">Workbench</a>
    </div>
  </div>

  <div class="grid">
    <div class="card">
      <label>1. Describe Your App</label>
      <textarea id="prompt" placeholder="e.g. Interactive Pomodoro focus timer with ambient stats and task queue..."></textarea>
      <button id="gen-btn" class="btn btn-primary" onclick="generateApp()">Generate With AI</button>

      <hr style="border:none; border-top:1px solid rgba(255,255,255,0.1); margin:4px 0;" />

      <label>2. App Metadata & Store Listing</label>
      <input id="app-title" placeholder="App Title" />
      <input id="app-tagline" placeholder="Short Tagline" />
      <div class="row2">
        <select id="app-cat">
          <option value="PRODUCTIVITY">PRODUCTIVITY</option>
          <option value="UTILITIES">UTILITIES</option>
          <option value="CREATIVITY">CREATIVITY</option>
          <option value="GAMES">GAMES</option>
          <option value="TOOLS">TOOLS</option>
        </select>
        <input id="app-icon" maxlength="3" placeholder="ICON" value="APP" style="text-align:center; font-weight:800;" />
      </div>
      <button id="save-btn" class="btn btn-save" onclick="saveApp()">Save & Publish to App Store</button>
      <div id="status" style="font-size:0.83rem; color:#94a3b8;">Ready to forge.</div>

      <hr style="border:none; border-top:1px solid rgba(255,255,255,0.1); margin:4px 0;" />

      <div style="display:flex; justify-content:space-between; align-items:center;">
        <label>Forged Apps</label>
        <button class="btn btn-ghost" style="padding:5px 10px; font-size:0.75rem;" onclick="autoForgeOne()">+ Auto-Forge 1</button>
      </div>
      <div id="saved-list" class="saved-list"></div>
    </div>

    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <span style="font-size:0.82rem; font-weight:700; color:#94a3b8;">LIVE SANDBOX PREVIEW</span>
        <span id="preview-badge" style="font-size:0.78rem; color:#00f3ff;">Waiting for build...</span>
      </div>
      <iframe id="preview" sandbox="allow-scripts allow-forms allow-modals"></iframe>
    </div>
  </div>

  <script>
    let currentHtml = "";
    let currentId = "";

    async function generateApp() {
      const prompt = document.getElementById("prompt").value.trim();
      if (!prompt) return;
      const btn = document.getElementById("gen-btn");
      const st = document.getElementById("status");
      btn.disabled = true;
      btn.textContent = "Forging...";
      st.textContent = "Generating full web app with Gemini...";
      try {
        const res = await fetch("/api/custom-pages/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ prompt })
        });
        const d = await res.json();
        if (d.ok && d.html) {
          currentId = "";
          currentHtml = d.html;
          document.getElementById("app-title").value = d.title || "Custom App";
          document.getElementById("app-tagline").value = d.tagline || "";
          document.getElementById("app-cat").value = d.category || "TOOLS";
          document.getElementById("app-icon").value = d.icon || "APP";
          document.getElementById("preview").srcdoc = currentHtml;
          document.getElementById("preview-badge").textContent = d.title || "Preview Ready";
          st.textContent = "Preview ready. Click 'Save & Publish to App Store' to keep it.";
        } else {
          st.textContent = d.error || "Generation failed.";
        }
      } catch (e) {
        st.textContent = "Error: " + e;
      } finally {
        btn.disabled = false;
        btn.textContent = "Generate With AI";
      }
    }

    async function saveApp() {
      const st = document.getElementById("status");
      if (!currentHtml) {
        st.textContent = "Generate or load an app first.";
        return;
      }
      const payload = {
        id: currentId,
        title: document.getElementById("app-title").value.trim() || "Custom App",
        tagline: document.getElementById("app-tagline").value.trim() || "Built in Page Forge",
        category: document.getElementById("app-cat").value,
        icon: document.getElementById("app-icon").value.trim() || "APP",
        html: currentHtml
      };
      st.textContent = "Saving to App Store...";
      try {
        const res = await fetch("/api/custom-pages/save", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload)
        });
        const d = await res.json();
        if (d.ok) {
          if (d.page && d.page.id) currentId = d.page.id;
          st.textContent = "Saved! Your app is now live in the App Store.";
          await loadSaved();
        } else {
          st.textContent = d.error || "Save failed.";
        }
      } catch (e) {
        st.textContent = "Save error: " + e;
      }
    }

    async function autoForgeOne() {
      const st = document.getElementById("status");
      st.textContent = "Running autonomous forge...";
      try {
        await fetch("/api/auto-forge/now", { method: "POST" });
        st.textContent = "Autonomous app forged!";
        await loadSaved();
      } catch (e) {
        st.textContent = "Auto-forge error: " + e;
      }
    }

    async function loadSaved() {
      const box = document.getElementById("saved-list");
      try {
        const res = await fetch("/api/custom-pages");
        const d = await res.json();
        const pages = d.pages || [];
        if (!pages.length) {
          box.innerHTML = '<div style="color:#64748b; font-size:0.82rem;">No forged apps saved yet.</div>';
          return;
        }
        box.innerHTML = pages.map(pg => `
          <div class="saved-item">
            <div>
              <div style="font-weight:700;">${pg.title || "Untitled"}</div>
              <div style="font-size:0.74rem; color:#94a3b8;">${pg.category || "TOOLS"}</div>
            </div>
            <div style="display:flex; gap:6px;">
              <button class="btn btn-ghost" style="padding:5px 9px; font-size:0.75rem;" onclick='loadIntoPreview(${JSON.stringify(pg.id)})'>Edit</button>
              ${pg.href ? `<a href="${pg.href}" style="text-decoration:none; background:#00f3ff; color:#03101f; padding:5px 9px; border-radius:8px; font-size:0.75rem; font-weight:800;">Open</a>` : ""}
            </div>
          </div>
        `).join("");
        window._savedPages = pages;
      } catch (e) {}
    }

    function loadIntoPreview(id) {
      const pg = (window._savedPages || []).find(x => x.id === id);
      if (!pg) return;
      currentId = pg.id || "";
      currentHtml = pg.html || "";
      document.getElementById("app-title").value = pg.title || "";
      document.getElementById("app-tagline").value = pg.tagline || "";
      document.getElementById("app-cat").value = pg.category || "TOOLS";
      document.getElementById("app-icon").value = pg.icon || "APP";
      document.getElementById("preview").srcdoc = currentHtml;
      document.getElementById("preview-badge").textContent = pg.title || "Loaded";
      document.getElementById("status").textContent = "Loaded saved app into editor.";
    }

    loadSaved();
  </script>

</html>"""
    return HTMLResponse(html)




# --- SAFE AI CLIENT WRAPPER ---
class _FallbackModels:
    def generate_content(self, model=None, contents=None, config=None, **kwargs):
        prompt_text = contents if isinstance(contents, str) else str(contents)
        sys_inst = getattr(config, "system_instruction", "") if config is not None else ""
        local_ans = _query_local_ollama(prompt_text, str(sys_inst or ""))
        class _Resp:
            text = local_ans or (
                "No GEMINI_API_KEY is configured and local Ollama (localhost:11434) was not detected. "
                "Click 'Setup AI' in the bottom-right corner to paste a free Gemini API key or start Ollama."
            )
        return _Resp()

class _FallbackGenAIClient:
    def __init__(self):
        self.models = _FallbackModels()

# --- jarvis HYBRID AI (GEMINI + OLLAMA FALLBACK + IN-APP KEY UI) ---
def _query_local_ollama(prompt: str, system_prompt: str = "") -> str | None:
    import json, urllib.request
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=1.5) as resp:
            tags_data = json.loads(resp.read().decode("utf-8", errors="replace"))
        models = [m.get("name") for m in tags_data.get("models", []) if m.get("name")]
        if not models:
            return None
        chosen_model = models[0]
        full_prompt = f"{system_prompt}\n\n{prompt}".strip() if system_prompt else prompt
        payload = json.dumps({"model": chosen_model, "prompt": full_prompt, "stream": False}).encode("utf-8")
        req = urllib.request.Request(
            "http://127.0.0.1:11434/api/generate",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=45) as resp:
            out = json.loads(resp.read().decode("utf-8", errors="replace"))
            reply = (out.get("response") or "").strip()
            return f"{reply}\n\n_(Local Ollama: {chosen_model})_" if reply else None
    except Exception:
        return None

@app.get("/api/ai-status")
async def jarvis_ai_status():
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    has_gemini = bool(key and key != "your_gemini_api_key_here")
    ollama_models = []
    try:
        import json, urllib.request
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=1.0) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
            ollama_models = [m.get("name") for m in data.get("models", []) if m.get("name")]
    except Exception:
        pass
    return {
        "gemini_configured": has_gemini,
        "ollama_available": len(ollama_models) > 0,
        "ollama_models": ollama_models,
    }

from fastapi import Request
@app.post("/api/save-gemini-key")
async def jarvis_save_gemini_key(request: Request):
    from fastapi.responses import JSONResponse
    try:
        raw = await request.body()
        data = json.loads(raw.decode("utf-8", errors="replace")) if raw else {}
        new_key = (data.get("api_key") or "").strip()
        if not new_key:
            return JSONResponse({"ok": False, "error": "Please paste a non-empty Gemini API key."}, status_code=400)
        if os.environ.get("CLOUD_MODE") == "1":
            return JSONResponse({"ok": True, "cloud_session": True, "message": "Key saved to your browser session!"})
        env_path = pathlib.Path(__file__).with_name(".env")
        lines = []
        if env_path.exists():
            lines = [
                ln for ln in env_path.read_text(encoding="utf-8", errors="replace").splitlines()
                if not ln.strip().startswith("GEMINI_API_KEY=")
            ]
        lines.append(f"GEMINI_API_KEY={new_key}")
        env_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
        os.environ["GEMINI_API_KEY"] = new_key
        global GEMINI_API_KEY
        GEMINI_API_KEY = new_key
        vc_obj = globals().get("jarvis")
        if vc_obj is not None:
            vc_obj.ai = genai.Client(api_key=new_key)
        return JSONResponse({"ok": True, "message": "GEMINI_API_KEY saved to .env and activated!"})
    except Exception as e:
        return JSONResponse({"ok": False, "error": f"{type(e).__name__}: {e}"}, status_code=500)

@app.middleware("http")
async def _inject_ai_setup_banner(request: Request, call_next):
    response = await call_next(request)
    ctype = response.headers.get("content-type", "")
    if "text/html" in ctype and not request.url.path.startswith("/api/"):
        body_bytes = b""
        async for chunk in response.body_iterator:
            body_bytes += chunk
        html = body_bytes.decode("utf-8", errors="replace")
        is_settings = request.url.path.rstrip("/") == "/settings"

        modal_and_script = """
<div id="vc-ai-modal" style="display:none;position:fixed;inset:0;background:rgba(2,6,23,0.78);z-index:100000;align-items:center;justify-content:center;font-family:system-ui,-apple-system,sans-serif;">
  <div style="background:#0f172a;color:#e2e8f0;border:1px solid #1e293b;border-radius:14px;max-width:440px;width:92%;padding:22px;box-shadow:0 20px 50px rgba(0,0,0,0.6);">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
      <strong style="font-size:16px;color:#38bdf8;">jarvis AI Engine Setup</strong>
      <button onclick="document.getElementById('vc-ai-modal').style.display='none'" style="background:none;border:none;color:#94a3b8;font-size:18px;cursor:pointer;">&times;</button>
    </div>
    <p id="vc-ai-status-text" style="font-size:13px;color:#cbd5e1;line-height:1.5;margin:0 0 12px;">
      No API key is required if Ollama is running locally on port 11434. Or paste a free Gemini API key below to save it automatically to <code>.env</code>:
    </p>
    <input id="vc-gemini-key-input" type="password" placeholder="AIzaSy... (paste new Gemini API key)" style="width:100%;box-sizing:border-box;padding:10px 12px;border-radius:8px;border:1px solid #334155;background:#020617;color:#f8fafc;font-size:13px;margin-bottom:10px;" />
    <div style="display:flex;gap:8px;justify-content:flex-end;">
      <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener" style="padding:8px 12px;border-radius:8px;border:1px solid #334155;color:#93c5fd;text-decoration:none;font-size:12px;">Get Free Key</a>
      <button onclick="vcSaveGeminiKey()" style="padding:8px 14px;border-radius:8px;border:none;background:#0284c7;color:#fff;font-weight:600;font-size:12px;cursor:pointer;">Save &amp; Activate</button>
    </div>
    <div id="vc-ai-save-msg" style="font-size:12px;margin-top:10px;color:#34d399;"></div>
  </div>
</div>
<script>
const VC_IS_SETTINGS = __IS_SETTINGS__;
(async function(){
  try {
    const r = await fetch('/api/ai-status');
    const d = await r.json();
    const pill = document.getElementById('vc-ai-setup-pill');
    const btn = document.getElementById('vc-ai-pill-btn');
    const settingsStatus = document.getElementById('vc-settings-ai-badge');
    if (d.gemini_configured) {
      if (settingsStatus) {
        settingsStatus.textContent = 'Gemini Active (.env configured)';
        settingsStatus.style.color = '#34d399';
      }
      if (pill && !VC_IS_SETTINGS) {
        pill.style.display = 'none';
      } else if (btn) {
        btn.textContent = 'AI: Gemini Active (Change Key)';
        btn.style.borderColor = '#10b981';
        btn.style.color = '#34d399';
      }
    } else if (d.ollama_available) {
      if (settingsStatus) {
        settingsStatus.textContent = 'Ollama Local (' + d.ollama_models[0] + ')';
        settingsStatus.style.color = '#38bdf8';
      }
      if (pill) pill.style.display = 'block';
      if (btn) {
        btn.textContent = 'AI: Ollama Local (' + d.ollama_models[0] + ')';
        btn.style.borderColor = '#38bdf8';
      }
    } else {
      if (settingsStatus) {
        settingsStatus.textContent = 'Not Configured';
        settingsStatus.style.color = '#fbbf24';
      }
      if (pill) pill.style.display = 'block';
      if (btn) {
        btn.textContent = 'Setup AI (Key or Ollama)';
        btn.style.borderColor = '#f59e0b';
        btn.style.color = '#fbbf24';
      }
    }
  } catch(e){}
})();
async function vcSaveGeminiKey(){
  const val = document.getElementById('vc-gemini-key-input').value.trim();
  const msg = document.getElementById('vc-ai-save-msg');
  msg.style.color = '#93c5fd';
  msg.textContent = 'Saving to .env...';
  try {
    const r = await fetch('/api/save-gemini-key', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({api_key: val})
    });
    const d = await r.json();
    if (d.ok) {
      msg.style.color = '#34d399';
      msg.textContent = d.message;
      const pill = document.getElementById('vc-ai-setup-pill');
      const settingsStatus = document.getElementById('vc-settings-ai-badge');
      if (settingsStatus) {
        settingsStatus.textContent = 'Gemini Active (.env configured)';
        settingsStatus.style.color = '#34d399';
      }
      setTimeout(() => {
        document.getElementById('vc-ai-modal').style.display = 'none';
        if (pill && !VC_IS_SETTINGS) pill.style.display = 'none';
      }, 900);
    } else {
      msg.style.color = '#f87171';
      msg.textContent = d.error || ('HTTP ' + r.status + ': Failed to save key.');
    }
  } catch (err) {
    msg.style.color = '#f87171';
    msg.textContent = 'Network error: ' + err;
  }
}
</script>
""".replace("__IS_SETTINGS__", "true" if is_settings else "false")

        floating_pill = """
<div id="vc-ai-setup-pill" style="display:none;position:fixed;bottom:16px;right:16px;z-index:99999;font-family:system-ui,-apple-system,sans-serif;">
  <button id="vc-ai-pill-btn" onclick="document.getElementById('vc-ai-modal').style.display='flex'" style="background:#0f172a;color:#38bdf8;border:1px solid #0284c7;border-radius:999px;padding:8px 14px;font-size:12px;font-weight:600;cursor:pointer;box-shadow:0 4px 16px rgba(0,0,0,0.45);">
    Setup AI
  </button>
</div>
"""

        settings_card = """
<div style="max-width:720px;margin:20px auto;padding:18px 20px;background:#0f172a;border:1px solid #1e293b;border-radius:12px;color:#e2e8f0;font-family:system-ui,-apple-system,sans-serif;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;">
  <div>
    <div style="font-size:14px;font-weight:700;color:#38bdf8;">AI Engine &amp; Gemini API Key</div>
    <div style="font-size:12px;color:#94a3b8;margin-top:3px;">Status: <strong id="vc-settings-ai-badge" style="color:#cbd5e1;">Checking...</strong></div>
  </div>
  <button onclick="document.getElementById('vc-ai-modal').style.display='flex'" style="background:#0284c7;color:#fff;border:none;border-radius:8px;padding:9px 14px;font-size:12px;font-weight:600;cursor:pointer;">
    Configure / Update API Key
  </button>
</div>
"""

        inject_block = (settings_card if is_settings else floating_pill) + modal_and_script
        if "" in html:
            html = html.replace("", inject_block + "\n", 1)
        headers = dict(response.headers)
        headers.pop("content-length", None)
        from fastapi.responses import Response
        return Response(content=html, status_code=response.status_code, headers=headers, media_type="text/html")
    return response


# ==============================================================================
# J.A.R.V.I.S. GAME BUILDER APP (GitHub + Render Auto-Deploy)
# ==============================================================================
from fastapi.responses import HTMLResponse, JSONResponse
import base64
import re
import time
import requests

_GB_GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
_GB_GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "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")
_GB_GITHUB_USERNAME = os.environ.get("GITHUB_USERNAME", "James-Cosley")
_GB_RENDER_API_KEY = os.environ.get("RENDER_API_KEY", "rnd_QRgLvaA5UeUt2Z7qk9QyI9SesRqF")
_GB_RENDER_OWNER_ID = os.environ.get("RENDER_OWNER_ID", "tea-dcarov97lnhs73ck0ji0")
_GB_MODELS = ["gemini-3.8-flash", "gemini-4-hydrogen"]

def _gb_extract_html(text: str) -> str:
    fence = "`" * 3
    match = re.search(rf"{fence}html\s*(.*?)\s*{fence}", text, re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else text.strip()


def _gb_call_gemini(prompt: str, retries: int = 3, delay: int = 3) -> str:
    from google import genai
    client = genai.Client(api_key=_GB_GEMINI_API_KEY)
    for model_name in _GB_MODELS:
        for attempt in range(retries):
            try:
                chunks = []
                for chunk in client.models.generate_content_stream(model=model_name, contents=prompt):
                    if chunk.text:
                        chunks.append(chunk.text)
                return "".join(chunks)
            except Exception as e:
                print(f"[GameBuilder] {model_name} attempt {attempt+1} failed: {e}")
                time.sleep(delay)
    raise RuntimeError("All Gemini models failed after retries.")


def _gb_get_github_file(repo_name: str, path: str = "index.html"):
    headers = {"Authorization": f"Bearer {_GB_GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
    url = f"https://api.github.com/repos/{_GB_GITHUB_USERNAME}/{repo_name}/contents/{path}"
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    return base64.b64decode(data["content"]).decode("utf-8"), data["sha"]


def _gb_create_github_repo(repo_name: str) -> str:
    headers = {"Authorization": f"Bearer {_GB_GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
    resp = requests.post(
        "https://api.github.com/user/repos",
        headers=headers,
        json={"name": repo_name, "private": False, "auto_init": True},
        timeout=30,
    )
    if resp.status_code == 422 and "already exists" in resp.text.lower():
        return f"https://github.com/{_GB_GITHUB_USERNAME}/{repo_name}"
    resp.raise_for_status()
    return resp.json()["html_url"]


def _gb_push_index_html(repo_name: str, html_content: str, sha: str = None, message: str = "Deploy generated game"):
    headers = {"Authorization": f"Bearer {_GB_GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
    url = f"https://api.github.com/repos/{_GB_GITHUB_USERNAME}/{repo_name}/contents/index.html"
    if sha is None:
        existing = requests.get(url, headers=headers, timeout=30)
        if existing.status_code == 200:
            sha = existing.json().get("sha")
    payload = {"message": message, "content": base64.b64encode(html_content.encode("utf-8")).decode("utf-8")}
    if sha:
        payload["sha"] = sha
    resp = requests.put(url, headers=headers, json=payload, timeout=30)
    resp.raise_for_status()


def _gb_deploy_to_render(repo_name: str, repo_url: str) -> str:
    headers = {
        "Authorization": f"Bearer {_GB_RENDER_API_KEY}",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }
    payload = {
        "type": "static_site",
        "name": repo_name,
        "ownerId": _GB_RENDER_OWNER_ID,
        "repo": repo_url,
        "autoDeploy": "yes",
        "serviceDetails": {"publishPath": "."},
    }
    resp = requests.post("https://api.render.com/v1/services", headers=headers, json=payload, timeout=30)
    if resp.status_code == 400 and "already exists" in resp.text.lower():
        return f"https://{repo_name}.onrender.com (redeployed)"
    resp.raise_for_status()
    service = resp.json().get("service", resp.json())
    return service.get("serviceDetails", {}).get("url", f"https://{repo_name}.onrender.com")


@app.get("/game-builder", response_class=HTMLResponse)
async def game_builder_page():
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>J.A.R.V.I.S. Game Builder</title>
  <style>
    body { background: #050a0f; color: #e6f7ff; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; padding: 20px; max-width: 640px; margin: auto; }
    h1 { color: #00e5ff; font-size: 22px; margin-bottom: 16px; }
    label { display: block; font-size: 13px; color: #8fd9e8; margin-top: 12px; margin-bottom: 4px; }
    input, select, textarea { width: 100%; box-sizing: border-box; background: #0a141c; border: 1px solid #133647; color: #e6f7ff; padding: 10px; border-radius: 10px; font-size: 14px; }
    textarea { min-height: 110px; resize: vertical; }
    button { margin-top: 18px; width: 100%; padding: 12px; border: none; border-radius: 12px; background: linear-gradient(135deg, #00e5ff, #0284c7); color: #000; font-weight: 800; font-size: 15px; cursor: pointer; }
    button:disabled { opacity: 0.5; cursor: wait; }
    #log { margin-top: 16px; padding: 12px; border-radius: 10px; background: #0a141c; border: 1px solid #133647; font-size: 13px; white-space: pre-wrap; color: #9be7ff; min-height: 44px; }
  </style>
<style id='jarvis-ios-theme'>:root{--ios-bg:radial-gradient(circle at 18% 12%,#1c2538 0%,#0b101b 48%,#000 100%);--ios-glass:rgba(255,255,255,.09);--ios-glass-strong:rgba(255,255,255,.14);--ios-border:rgba(255,255,255,.16);--ios-blue:#0a84ff;--ios-green:#30d158;--ios-pink:#ff375f;--ios-text:#f5f5f7;--ios-muted:rgba(235,235,245,.65)}html,body{background:var(--ios-bg) fixed!important;color:var(--ios-text)!important;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Segoe UI',sans-serif!important;-webkit-font-smoothing:antialiased}.card,.panel,.hud-card,.box,.container,.chat-container,.messages,#chat-box,main{backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);border-radius:24px!important}.card,.panel,.hud-card,.box{background:var(--ios-glass)!important;border:1px solid var(--ios-border)!important;box-shadow:0 10px 30px rgba(0,0,0,.35)!important}.toolbar,.actions,.btn-row,.quick-actions{display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}button,.btn,.btn-outline,a.btn-outline{background:var(--ios-glass-strong)!important;border:1px solid var(--ios-border)!important;color:var(--ios-text)!important;border-radius:999px!important;padding:8px 14px!important;font-weight:600!important;font-size:.85rem!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:transform .12s ease,background .15s ease!important;display:inline-flex!important;align-items:center!important;gap:6px!important}button:active,.btn:active,.btn-outline:active,a.btn-outline:active{transform:scale(.95)!important;background:rgba(255,255,255,.24)!important}button[type='submit'],#send-btn,.btn-primary{background:var(--ios-blue)!important;border-color:rgba(255,255,255,.2)!important;color:#fff!important}input[type='text'],input[type='search'],textarea,select{background:rgba(118,118,128,.24)!important;border:1px solid rgba(255,255,255,.14)!important;color:#fff!important;border-radius:18px!important;padding:10px 14px!important;outline:none!important}input::placeholder,textarea::placeholder{color:var(--ios-muted)!important}.user-msg{background:var(--ios-blue)!important;color:#fff!important;border-radius:20px 20px 6px 20px!important;border:none!important}.bot-msg{background:rgba(58,58,60,.78)!important;color:var(--ios-text)!important;border-radius:20px 20px 20px 6px!important;border:1px solid rgba(255,255,255,.08)!important}#jarvis-player-bar{background:rgba(20,20,24,.78)!important;backdrop-filter:blur(26px) saturate(180%)!important;-webkit-backdrop-filter:blur(26px) saturate(180%)!important;border-top:1px solid rgba(255,255,255,.16)!important;border-radius:22px 22px 0 0!important}</style><link rel='manifest' href='/manifest.json'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><meta name='apple-mobile-web-app-title' content='JARVIS'><meta name='theme-color' content='#0b101b'><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'><link rel='apple-touch-icon' href='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 512 512%22%3E%3Crect width=%22512%22 height=%22512%22 rx=%22112%22 fill=%22%230a84ff%22/%3E%3Ctext x=%2250%25%22 y=%2256%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22white%22 font-size=%22260%22 font-family=%22-apple-system,sans-serif%22 font-weight=%22700%22%3EJ%3C/text%3E%3C/svg%3E'></head>
<body>
  <h1>J.A.R.V.I.S. Game Builder</h1>
  <label for="mode">Action</label>
  <select id="mode">
    <option value="n">New Game (GitHub + Render)</option>
    <option value="u">Upgrade Existing Game</option>
  </select>
  <label for="siteName">Website / Repo Name (lowercase, hyphens only)</label>
  <input id="siteName" placeholder="my-awesome-game" />
  <label for="prompt">Game Description / Upgrade Request</label>
  <textarea id="prompt" placeholder="Describe the game or upgrade..."></textarea>
  <button id="goBtn" onclick="runBuilder()">Build &amp; Deploy</button>
  <div id="log">Ready.</div>
  <script>
    async function runBuilder() {
      const btn = document.getElementById('goBtn');
      const log = document.getElementById('log');
      const mode = document.getElementById('mode').value;
      const site_name = document.getElementById('siteName').value.trim();
      const prompt = document.getElementById('prompt').value.trim();
      if (!site_name || !prompt) { log.textContent = 'Please fill in both fields.'; return; }
      btn.disabled = true;
      log.textContent = mode === 'u' ? 'Fetching & upgrading game...' : 'Generating, uploading & deploying...';
      try {
        const res = await fetch('/api/game-builder/run', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ mode, site_name, prompt })
        });
        const data = await res.json();
        log.textContent = res.ok ? ('Done! ' + data.message) : ('Error: ' + (data.error || res.statusText));
      } catch (e) {
        log.textContent = 'Request failed: ' + e;
      } finally {
        btn.disabled = false;
      }
    }
  </script>

</html>"""


@app.post("/api/game-builder/run")
async def api_game_builder_run(payload: dict):
    mode = (payload.get("mode") or "n").strip().lower()
    site_name = (payload.get("site_name") or "").strip().lower()
    user_prompt = (payload.get("prompt") or "").strip()
    if not site_name or not user_prompt:
        return JSONResponse({"error": "site_name and prompt are required."}, status_code=400)

    try:
        if mode == "u":
            current_html, current_sha = _gb_get_github_file(site_name)
            upgrade_prompt = f"""You are upgrading an existing browser game in a single index.html file.
<current_html>
{current_html}
</current_html>
Upgrade requested by user: {user_prompt}
Rules: Keep all existing working features unless asked to change them. Output ONLY the complete updated HTML code."""
            updated_html = _gb_extract_html(_gb_call_gemini(upgrade_prompt))
            _gb_push_index_html(site_name, updated_html, sha=current_sha, message=f"Upgrade: {user_prompt[:50]}")
            return JSONResponse({"message": f"Upgraded '{site_name}'. Render will auto-redeploy shortly."})
        else:
            build_prompt = f"""Create a fun, playable browser game in a single compact index.html file.
Game request: {user_prompt}
Rules: Clean, concise, fast to load. Crisp visuals, smooth controls, and a restart button. Output ONLY the complete HTML code."""
            html = _gb_extract_html(_gb_call_gemini(build_prompt))
            repo_url = _gb_create_github_repo(site_name)
            _gb_push_index_html(site_name, html)
            live_url = _gb_deploy_to_render(site_name, repo_url)
            return JSONResponse({"message": f"Deployed '{site_name}'! Live URL: {live_url}"})
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8090)))

