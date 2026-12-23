# === RASPBERRY PI DEVICE EDITION (jarvis_device.py) ===
import subprocess as _pi_sub

def _pi_set_volume(percent: int):
    percent = max(0, min(100, int(percent)))
    for cmd in (["pactl", "set-sink-volume", "@DEFAULT_SINK@", f"{percent}%"],
                ["amixer", "sset", "Master", f"{percent}%"]):
        try:
            _pi_sub.run(cmd, check=True, stdout=_pi_sub.DEVNULL, stderr=_pi_sub.DEVNULL)
            return
        except Exception:
            pass

import io
import numpy as np
import time
import json
from google import genai
from google.genai import types
import gspread
import scipy.io.wavfile as wav
import sounddevice as sd
sd.default.device = None  # Auto-detect Raspberry Pi audio device 
import speech_recognition as sr
import speech_recognition.audio
import threading
import wikipedia
import requests
import webbrowser
import asyncio
import edge_tts
import datetime
import soundfile as sf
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
import customtkinter as ctk
import random
import importlib
import sys
import os
from ddgs import DDGS
import psutil
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import custom_skills
import pathlib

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

sr.AudioData.get_flac_data = _in_memory_flac
speech_recognition.audio.AudioData.get_flac_data = _in_memory_flac



class Jarvis:

    def __init__(self):
        self.Recognizer = sr.Recognizer()
        gc = gspread.service_account(filename="c:/Users/jimco/.vscode/AI/credentials.json")
        self.sheet = gc.open("Running Log").sheet1
        self.active_timer = None
        self.timer_end = None
        self.timer_name = None
        self.active_alarms = []
        self.recipe_step = -1
        self.sourdough_steps = [
            "Would you like me to read the instructions for your sourdough bread, Sir?",
            "The first step is to grab 165g starter, 400g water, 650g flour and 20g salt.",
            "Mix the water and starter, then mix in flour and salt.",
            "Stretch and fold 3 times every 20 to 30 minutes and let it sit overnight.",
            "Good morning, Sir. Preheat the oven to 450 and let the dough sit for 20 minutes to an hour.",
            "Score it and cook it for 30 minutes with the lid on and 25 with it off, Sir."
        ]
        self.spanish_1b_cards = [
            ("La tarea", "Homework"), ("La prueba", "Quiz"), ("Aprender", "To learn"),
            ("Comprender", "To understand"), ("Contestar", "To answer"), ("Preguntar", "To ask")
        ]
        self.ai = genai.Client(api_key="AQ.Ab8RN6I7XFjAC-p3pamMLxJXRaAOraqGEcT3LVIF5ng7iDVV6A")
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
            try:
                self._paused_time_ms = max(0, int(self.music_player.get_time()))
            except Exception:
                self._paused_time_ms = 0
            self.music_player.pause()
            return True
        return False

    def resume_music(self):
        if self.music_player and not self.music_player.is_playing():
            self.music_player.play()
            saved_ms = getattr(self, "_paused_time_ms", None)
            if saved_ms and saved_ms > 0:
                try:
                    import time
                    time.sleep(0.15)
                    cur_ms = self.music_player.get_time()
                    if cur_ms < 500 and saved_ms > 1000:
                        self.music_player.set_time(int(saved_ms))
                except Exception:
                    pass
            return True
        return False

    def toggle_pause_music(self):
        if not self.music_player:
            return "none"
        if self.music_player.is_playing():
            self.pause_music()
            return "paused"
        else:
            self.resume_music()
            return "playing"

    def seek_music(self, delta_seconds):
        if not self.music_player:
            return None
        try:
            cur_ms = max(0, int(self.music_player.get_time()))
            length_ms = int(self.music_player.get_length())
            target_ms = max(0, cur_ms + int(delta_seconds * 1000))
            if length_ms > 0:
                target_ms = min(target_ms, max(0, length_ms - 500))
            self.music_player.set_time(target_ms)
            self._paused_time_ms = target_ms
            return round(target_ms / 1000.0, 1)
        except Exception:
            return None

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
            return f"Opening {app_name}, Sir."
        try:
            subprocess.Popen(f'start "" "{app_name}"', shell=True)
            return f"Opening {app_name}, Sir."
        except Exception:
            return f"Sorry Sir, I couldn't open {app_name}."

    def self_edit_code(self, instruction):
        file_path = os.path.abspath(__file__)
        backup_path = file_path + ".bak"
        with open(file_path, "r", encoding="utf-8") as f:
            current_code = f.read()
            prompt = f"""Upgrage request: {instruction}
            Return ONLY valid raw Python code for the entire Jarvis.py file. Do NOT use markdown backticks.
            Keep all existing features and JarvisHUD intact, and put new triggers inside think() before the final else: block.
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
            return "Upgrade complete, Sir. Restarting now."

    def undo_upgrade(self):
        file_path = os.path.abspath(__file__)
        backup_path = file_path + ".bak"
        if os.path.exists(backup_path):
            shutil.copy2(backup_path, file_path)
            return "Reverting to previous backup, Sir. Restarting now."
        return "No backup file found to undo upgrade, Sir."

        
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
                if not awake and "jarvis" not in text.lower():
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
        _low = (text or "").strip().lower()
        if any(phrase in _low for phrase in [
            "open apps", "open the apps", "open app area", "open the app area",
            "launch apps", "show apps", "open web portal", "open jarvis portal",
            "open playlists", "open playlist deck"
        ]):
            if self.hud and hasattr(self.hud, "open_app_area"):
                self.hud.after(0, self.hud.open_app_area)
            return "Opening the J.A.R.V.I.S. App Area now, Sir."
        if any(phrase in _low for phrase in [
            "close apps", "close app area", "back to main", "main screen", "main hud", "back to comms", "open comms"
        ]):
            if self.hud and hasattr(self.hud, "close_app_area"):
                self.hud.after(0, self.hud.restore_full_comms)
            return "Returning to the main J.A.R.V.I.S. HUD, Sir."
        if "what is the volume" in text.lower():
            return f"The music volume is currently at {self.music_volume} percent, Sir."
        if "what is playing" in text.lower():
            playing = self.hud_state.get("now_playing")
            if playing:
                return f"Currently playing {playing} at {self.music_volume} percent volume, Sir."
            return "Nothing is currently playing, Sir."
        if "change the background" in text.lower() or "switch the background" in text.lower():
             if self.hud:
                self.hud.set_daily_background()
                return "Background updated, Sir."
        if "hello" in text.lower():
            return "Hello Sir, how can I help?"
        elif "system status" in text.lower() or "battery level" in text.lower():
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            batt = psutil.sensors_battery()
            batt_str = f"{batt.percent}%" if batt else "Plugged in or unknown"
            return f"System usage is at {cpu}% CPU and {ram}% RAM. Battery is at {batt_str}, Sir."
        elif "translate" in text.lower():
            prompt = f"Translate the following text to English, or if it is already English, translate it to Spanish: {text}. Return only the translation."
            response = self.ai.models.generate_content(model="gemini-2.0-flash", contents=prompt)
            return response.text.replace("*", "").strip()
        elif "screen vision scale" in text.lower():
            from PIL import ImageGrab
            img = ImageGrab.grab()
            prompt = f"Analyze the following screenshot and return ONLY a single number from 1 to 10 representing the visual complexity or scale of the interface elements present, where 1 is minimal and 10 is very dense. Just return the number."
            response = self.ai.models.generate_content(model="gemini-2.0-flash", contents=[img, prompt])
            return f"The screen vision scale is {response.text.strip()}, Sir."
        elif "look at my screen" in text.lower() or "what is on my screen" in text.lower():
            from PIL import ImageGrab
            img = ImageGrab.grab()
            response = self.ai.models.generate_content(model="gemini-2.0-flash", contents=[img, f"Answer the user's request concisely in 1 to 3 spoken sentences for Sir without markdown symbols: {text}"])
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
                return "Opening your last captured frame, Sir."
            return "No frame capture found yet, Sir."
        elif "spanish flashcard" in text.lower():
            card = random.choice(self.spanish_1b_cards)
            return f"What is the English translation for {card[0]}? (The answer is {card[1]})"
        elif "roll a die" in text.lower():
            result = random.randint(1, 6)
            return f"You rolled a {result}, Sir."
        elif "what is the time" in text.lower():
            now = datetime.datetime.now().strftime("%I:%M %p")
            return f"The current time is {now}, Sir."
        elif "what is the date" in text.lower() or "today's date" in text.lower():            
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            return f"Today's date is {today}, Sir."
        elif "open youtube" in text.lower():
            webbrowser.open("https://youtube.com")
            return "Opening YouTube, Sir."
        elif "who is the best dog" in text.lower():
            return "It is impossible to decide, Sir."
        elif "open windows" in text.lower():
            os.startfile("notepad.exe")
            return "opening windows, Sir."
        elif "search youtube for" in text.lower():
            query = text.lower().split("search youtube for ")[-1] 
            webbrowser.open(f"https://youtube.com/results?search_query={query}")
            return "Alright, Sir."
        elif "gesture hud" in text.lower() or "hologram" in text.lower():
            if any(w in text.lower() for w in ["close", "stop", "exit", "off", "disable"]):
                if self.gesture_proc and self.gesture_proc.poll() is None:
                    self.gesture_proc.terminate()
                    self.gesture_proc = None
                    return "Closing the gesture HUD, Sir."
                return "The gesture HUD is not currently open, Sir."
            else:
                if self.gesture_proc is None or self.gesture_proc.poll() is not None:
                    hud_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gesture_hud.py")
                    python_exe = sys.executable.replace("pythonw.exe", "python.exe")
                    self.gesture_proc = subprocess.Popen([python_exe, hud_script])
                    return "Launching the gesture HUD, Sir."
                return "The gesture HUD is already active, Sir."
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
                if not time_part: return "I couldn't identify the time, Sir."
                time_str = time_part.group()
                name = "alarm"
                if "named" in text: name = text.split("named")[-1].strip()
                self.active_alarms.append({"time": time_str, "name": name})
                return f"Alarm set for {time_str} named {name}, Sir."
            except: return "Failed to set alarm, Sir."
        elif "log run" in text.lower():
            entry = text.lower().split("log run ")[-1]
            parts = entry.replace(",", " comma ").split(" comma ")
            today_str = datetime.datetime.now().strftime("%A %#m/%#d/%Y")
            cell = self.sheet.find(today_str)
            if cell is None:
                return "I couldn't find today's date in the sheet, Sir."
            row = cell.row
            daily_miles = float(parts[0].replace("miles", "").replace("mi", ""))
            effort = parts[1].strip().capitalize()
            workout = parts[2].strip()
            notes = parts[3].strip()
            today = datetime.datetime.now().strftime("%Y-%m-%d")
            self.sheet.update(f"C{row}:F{row}", [[daily_miles, effort, workout, notes]])
            return f"Logged {entry} to your running log, Sir."

        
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
                return "I didn't catch the timer duration, Sir."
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
                self.speak(f"Your {label} is up, Sir.")

            self.timer_name = name
            self.timer_end = time.time() + seconds
            self.active_timer = threading.Timer(seconds, _timer_done)
            self.active_timer.start()
            return f"{name.capitalize()} set for {parts[0]} {unit}, Sir."

        elif "cancel timer" in text.lower() or "stop timer" in text.lower():
            if self.active_timer and self.active_timer.is_alive():
                label = self.timer_name or "timer"
                self.active_timer.cancel()
                self.active_timer = None
                self.timer_end = None
                self.timer_name = None
                return f"Your {label} has been cancelled, Sir."
            return "There is no timer running at the present, Sir."

        elif "check timer" in text.lower() or "how much time" in text.lower():
            if self.active_timer and self.active_timer.is_alive():
                label = self.timer_name or "timer"
                remaining = int(self.timer_end - time.time())
                mins, secs = divmod(max(remaining, 0), 60)
                return f"You have {mins} minutes and {secs} seconds remaining on your {label}, Sir."
            return "There is no timer running at the present, Sir."

        elif "sourdough recipe" in text.lower():
            self.recipe_step = 0
            return self.sourdough_steps[0]


        elif self.recipe_step >= 0 and any(word in text.lower() for word in ["yes", "okay", "next", "good morning", "done"]):
            self.recipe_step += 1
            if self.recipe_step < len(self.sourdough_steps):
                return self.sourdough_steps[self.recipe_step]
            else:
                return "That is the final step, Sir. Enjoy your sourdough!"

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
                app_path = "c:/Users/jimco/.vscode/AI/generated_app.py"
                with open(app_path, "w", encoding="utf-8") as f:
                    f.write(code)

                venv_python = "c:/Users/jimco/.vscode/.venv/Scripts/pythonw.exe"
                subprocess.Popen([venv_python, app_path])
                return "I have built and launched your app, Sir."
            except Exception as e:
                print(f"APP BUILDER ERROR: {e}")
                return "Sorry Sir, I ran into an error building that app."
        elif "volume" in text.lower() and re.search(r"\d+", text):
            level = int(re.search(r"\d+", text).group())
            actual = self.set_volume(level)
            return f"Volume set to {actual} percent, Sir."

        elif "volume up" in text.lower() or "turn it up" in text.lower():
            self.press_media_key(0xAF, times=5)
            return "Turning the volume up, Sir."

        elif "volume down" in text.lower() or "turn it down" in text.lower():
            self.press_media_key(0xAE, times=5)
            return "Turning the volume down, Sir."

        elif "mute" in text.lower() or "unmute" in text.lower():
            self.press_media_key(0xAD)
            return "Audio toggled, Sir."

        elif "pause" in text.lower() or "resume" in text.lower() or "play music" in text.lower():
            self.press_media_key(0xB3)
            return "Done, Sir."

        elif "next song" in text.lower() or "next track" in text.lower() or "skip" in text.lower():
            self.press_media_key(0xB0)
            return "Skipping to the next track, Sir."

        elif "previous song" in text.lower() or "previous track" in text.lower() or "go back" in text.lower():
            self.press_media_key(0xB1)
            return "Going back to the previous track, Sir."
        elif text.lower().startswith("open ") or text.lower().startswith("launch "):
            target = re.split(r"\b(?:open|launch)\b", text.lower(), maxsplit=1)[1].strip()
            return self.open_app(target)
        elif "undo upgrade" in text.lower():
            result = self.undo_upgrade()
            if "Restarting" in result:
                def _restart():
                    if "_lock" in globals():
                        _lock.close()
                    os.execv(sys.executable, [sys.executable] + sys.argv)
                threading.Timer(2.5, _restart).start()
            return result
        elif any(x in text.lower() for x in ["change the background", "change the theme", "switch the background", "next background theme"]):
            if getattr(self, "hud", None):
                self.hud.set_daily_background()
            return "Changing background theme, Sir."
        elif "upgrade yourself" in text.lower() or "add a feature" in text.lower() or "make it where" in text.lower():
            result = self.self_edit_code(text)
            if "Restarting" in result:
                def _restart():
                    if "_lock" in globals():
                        _lock.close()
                    os.execv(sys.executable, [sys.executable] + sys.argv)
                threading.Timer(2.5, _restart).start()
            return result
        elif "dock the hud" in text.lower() or "dock hud" in text.lower() or "corner mode" in text.lower():
            self._sync_hud_state(dock_mode="corner")
            return "Docking the HUD to the lower right corner, Sir."
        elif "center the hud" in text.lower() or "center hud" in text.lower():
            self._sync_hud_state(dock_mode="center")
            return "Centering the HUD display, Sir."
        elif "lock cursor" in text.lower() or "freeze cursor" in text.lower():
            self._sync_hud_state(cursor_locked=True)
            return "Air cursor locked, Sir."
        elif "unlock cursor" in text.lower() or "enable cursor" in text.lower():
            self._sync_hud_state(cursor_locked=False)
            return "Air cursor unlocked, Sir."
        elif "stealth mode" in text.lower() or "crimson mode" in text.lower():
            self._sync_hud_state(theme="stealth")
            return "Engaging stealth crimson HUD palette, Sir."
        elif "gold mode" in text.lower() or "mark 42" in text.lower():
            self._sync_hud_state(theme="gold")
            return "Switching to Mark 42 gold telemetry, Sir."
        elif "cyan mode" in text.lower() or "standard hud" in text.lower():
            self._sync_hud_state(theme="cyan")
            return "Restoring standard Mark 7 cyan interface, Sir."


        else:
            importlib.reload(custom_skills)
            skill_reply = custom_skills.run_skill(self, text)
            if skill_reply:
                return skill_reply
            try:
                available_models = [
                    m.name.replace("models/", "")
                    for m in self.ai.models.list()
                    if "gemini" in m.name and "flash" in m.name and "image" not in m.name
                ]
                history = getattr(self, "chat_history", [])
                history_text = "\n".join(history[-6:])
                prompt = (
                    "You are Jarvis, a concise, helpful British AI assistant. "
                    "Address the user as 'Sir'. Keep your answer brief (1 to 3 sentences) "
                    "and avoid markdown symbols like asterisks or bullet points since this will be read aloud.\n"
                    f"Recent conversation:\n{history_text}\n"
                    f"User: {text}\nJarvis:"
                )
                for model_name in available_models:
                    try:
                        response = self.ai.models.generate_content(
                            model=model_name,
                            contents=prompt,
                        )
                        reply = response.text.replace("*", "").strip()
                        history.append(f"User: {text}")
                        history.append(f"Jarvis: {reply}")
                        self.chat_history = history
                        return reply
                    except Exception:
                        continue
                return "Sorry Sir, my AI servers are temporarily busy."
            except Exception as e:
                print(f"GEMINI FALLBACK ERROR: {e}")
                return f"You said {text}"

            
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
            print(f"Jarvis: {text}")

class JarvisHUD(ctk.CTk):
    def __init__ (self, jarvis_bot):
        super().__init__()
        self.jarvis = jarvis_bot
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
        self.title("J.A.R.V.I.S")
        self.geometry("540x680")
        self.after(0, lambda: self.state("zoomed"))

        self.main_split = ctk.CTkFrame(self, fg_color="transparent")
        self.main_split.pack(fill="both", expand=True)
        self.overlay = ctk.CTkFrame(self.main_split, fg_color="transparent")
        self.overlay.pack(fill="both", expand=True)

        self.portal_host = ctk.CTkFrame(self.main_split, fg_color="#0B111C")
        self.portal_top_bar = ctk.CTkFrame(self.portal_host, fg_color="#0D1424", height=42)
        self.portal_top_bar.pack(fill="x", padx=8, pady=(8, 4))
        ctk.CTkButton(
            self.portal_top_bar,
            text="? Back to Comms",
            width=150,
            height=30,
            fg_color="#0284C7",
            hover_color="#0369A1",
            text_color="#FFFFFF",
            command=self.restore_full_comms
        ).pack(side="left", padx=8, pady=6)
        ctk.CTkLabel(
            self.portal_top_bar,
            text="J.A.R.V.I.S // APP & COMMAND PORTAL (Voice Comms Active)",
            text_color="#38BDF8"
        ).pack(side="left", padx=10)
        self.portal_embed_box = ctk.CTkFrame(self.portal_host, fg_color="#0B111C")
        self.portal_embed_box.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.portal_embed_box.bind("<Configure>", self._lock_embedded_portal_bounds)
        self._portal_proc = None
        self.set_daily_background()        
        header = ctk.CTkFrame(self.overlay, fg_color="#0D1424")
        header.pack(fill="x", padx=16, pady=(16, 8))
        title_label = ctk.CTkLabel(header, text="J.A.R.V.I.S", text_color="#38BDF8")
        title_label.pack(side="left", padx=16, pady=12)
        self.apps_btn = ctk.CTkButton(
            header,
            text="?? Apps",
            width=96,
            height=30,
            fg_color="#0284C7",
            hover_color="#0369A1",
            text_color="#FFFFFF",
            command=self.open_app_area
        )
        self.apps_btn.pack(side="left", padx=6, pady=10)
        self.full_comms_btn = ctk.CTkButton(
            header,
            text="??? Full Comms",
            width=110,
            height=30,
            fg_color="#1E293B",
            hover_color="#334155",
            text_color="#38BDF8",
            command=self.restore_full_comms
        )
        self.full_comms_btn.pack(side="left", padx=4, pady=10)
        self.status_label = ctk.CTkLabel(header, text="● INITIALIZING", text_color="#94A3B8")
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
            text="🎵 Nothing playing",
            text_color="#64748B"
        )
        self.now_playing_label.pack(side="left", padx=14, pady=8)
        transport_row = ctk.CTkFrame(music_card, fg_color="transparent")
        transport_row.pack(side="right", padx=10, pady=6)
        ctk.CTkButton(
            transport_row, text="? -15s", width=68, height=28,
            fg_color="#111C33", text_color="#38BDF8",
            command=lambda: self.run_quick_action("rewind 15 seconds")
        ).pack(side="left", padx=3)
        ctk.CTkButton(
            transport_row, text="? Pause / Play", width=104, height=28,
            fg_color="#0284C7", text_color="#FFFFFF",
            command=lambda: self.run_quick_action("toggle pause music")
        ).pack(side="left", padx=3)
        ctk.CTkButton(
            transport_row, text="? +15s", width=68, height=28,
            fg_color="#111C33", text_color="#38BDF8",
            command=lambda: self.run_quick_action("skip forward 15 seconds")
        ).pack(side="left", padx=3)

        quick_bar = ctk.CTkFrame(self.overlay, fg_color="transparent")
        quick_bar.pack(fill="x", padx=16, pady=(2, 6))
        actions = [("📅 Schedule", "what's today's schedule"),
                   ("⛅ Weather", "what's the weather"),
                   ("🍞 Sourdough", "sourdough recipe"),
                   ("🎨 Theme", "change background"),
                   ("🔇 Mute", "mute"),
                   ("💻 Reload", "RELOAD_HUD"),
                   ("↩ Undo", "undo upgrade")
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
            text="✋ Never Mind",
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
                self.append_chat("Jarvis", text)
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
            pystray.MenuItem("Show J.A.R.V.I.S", lambda icon, item: self.after(0, self.show_hud), default=True),
            pystray.MenuItem("Hide to Tray", lambda icon, item: self.after(0, self.hide_to_tray)),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Quit", lambda icon, item: self.after(0, self.quit_app))

        )
        self.tray_icon = pystray.Icon("Jarvis", self._create_tray_image(), "J.A.R.V.I.S", menu)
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
        if getattr(self, "_portal_proc", None) is not None:
            try:
                self._portal_proc.terminate()
            except Exception:
                pass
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
        self.append_chat("Jarvis", "Understood, cancelling")
        self.set_status("● LISTENING", "#22C55E")

    def send_typed(self, event=None):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, "end")
        self.append_chat("You", text)

        def _task():
            self.set_status("● THINKING", "#A855F7")
            reply = self.jarvis.think(text)
            self.jarvis.speak(reply)
        threading.Thread(target=_task, daemon=True).start()

    def _lock_embedded_portal_bounds(self, event=None):
        try:
            import ctypes
            user32 = ctypes.windll.user32
            parent_hwnd = int(self.portal_embed_box.winfo_id())
            child_hwnd = user32.FindWindowExW(parent_hwnd, 0, None, "JarvisEmbeddedPortal")
            if child_hwnd:
                w = max(400, self.portal_embed_box.winfo_width())
                h = max(300, self.portal_embed_box.winfo_height())
                user32.MoveWindow(child_hwnd, 0, 0, w, h, True)
        except Exception:
            pass

    def restore_full_comms(self):
        if getattr(self, "_portal_proc", None) is not None:
            try:
                self._portal_proc.terminate()
            except Exception:
                pass
            self._portal_proc = None
        if getattr(self, "portal_host", None) is not None:
            self.portal_host.pack_forget()
        self.overlay.pack_forget()
        self.overlay.pack_propagate(True)
        self.overlay.pack(fill="both", expand=True)
        if hasattr(self.jarvis, "hud_state") and isinstance(self.jarvis.hud_state, dict):
            self.jarvis.hud_state["dock_mode"] = "full_comms"

    def open_app_area(self):
        import socket, subprocess, sys, time

        try:
            self.state("zoomed")
        except Exception:
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            self.geometry(f"{sw}x{sh}+0+0")

        # Hide Comms view completely and show full-window Portal view (one or the other)
        self.overlay.pack_forget()
        self.portal_host.pack_forget()
        self.portal_host.pack(fill="both", expand=True)
        self.update_idletasks()

        if hasattr(self.jarvis, "hud_state") and isinstance(self.jarvis.hud_state, dict):
            self.jarvis.hud_state["dock_mode"] = "full_portal"

        # Ensure port 8090 backend is running silently
        port_open = False
        try:
            with socket.create_connection(("127.0.0.1", 8090), timeout=0.4):
                port_open = True
        except Exception:
            pass

        if not port_open:
            web_script = pathlib.Path(r"C:\Users\jimco\.vscode\AI\jarvis_website.py")
            if web_script.exists():
                subprocess.Popen(
                    [sys.executable, str(web_script)],
                    cwd=str(web_script.parent),
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                for _ in range(15):
                    time.sleep(0.4)
                    try:
                        with socket.create_connection(("127.0.0.1", 8090), timeout=0.3):
                            port_open = True
                            break
                    except Exception:
                        pass

        if getattr(self, "_portal_proc", None) is not None:
            try:
                self._portal_proc.terminate()
            except Exception:
                pass

        # Embed borderless pywebview inside full-window self.portal_embed_box
        parent_hwnd = int(self.portal_embed_box.winfo_id())
        host_w = max(800, self.portal_embed_box.winfo_width())
        host_h = max(600, self.portal_embed_box.winfo_height())

        embed_runner = f"""
import ctypes, time, threading, webview

user32 = ctypes.windll.user32
GWL_STYLE = -16
WS_CHILD = 0x40000000
WS_VISIBLE = 0x10000000
WS_POPUP = 0x80000000
WS_CAPTION = 0x00C00000
WS_THICKFRAME = 0x00040000

def _attach():
    hwnd = 0
    for _ in range(60):
        hwnd = user32.FindWindowW(None, "JarvisEmbeddedPortal")
        if hwnd:
            break
        time.sleep(0.1)
    if hwnd:
        style = user32.GetWindowLongW(hwnd, GWL_STYLE)
        style = (style & ~(WS_POPUP | WS_CAPTION | WS_THICKFRAME)) | WS_CHILD | WS_VISIBLE
        user32.SetWindowLongW(hwnd, GWL_STYLE, style)
        user32.SetParent(hwnd, {parent_hwnd})
        user32.MoveWindow(hwnd, 0, 0, {host_w}, {host_h}, True)

threading.Thread(target=_attach, daemon=True).start()
webview.create_window("JarvisEmbeddedPortal", "http://127.0.0.1:8090", frameless=True, easy_drag=False, width={host_w}, height={host_h})
webview.start()
"""
        self._portal_proc = subprocess.Popen(
            [sys.executable, "-c", embed_runner],
            cwd=r"C:\Users\jimco\.vscode\AI",
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    def run_quick_action(self, command_text):
        if command_text == "OPEN_APP_AREA":
            self.open_app_area()
            return

        if command_text == "OPEN_APP_AREA":
            self.open_app_area()
            return
        if command_text == "RELOAD_HUD":
            os.execv(sys.executable, [sys.executable] + sys.argv)
            return
        self.append_chat("You", command_text)
        def _task():
            self.set_status("● THINKING", "#A855F7")
            reply = self.jarvis.think(command_text)
            self.jarvis.speak(reply)
        threading.Thread(target=_task, daemon=True).start()


    def voice_loop(self):
        awake = True
        self.set_status("● LISTENING", "#22C55E")
        try:
            self.jarvis.speak("Online and ready, Sir.")
        except Exception as e:
            print(f"[STARTUP SPEAK ERROR] {e}")
        while True:
            self.jarvis.cancel_speech = False
            if awake:
                self.set_status("● LISTENING", "#22C55E")
            else:
                self.set_status("● STANDING BY", "#F59E0B")

            heard = self.jarvis.listen(awake)
            if not heard:
                continue

            self.append_chat("You", heard)

            cmd = heard.lower().strip()

            if not awake:
                if cmd == "jarvis":
                    awake = True
                    self.jarvis.speak("At your service, Sir.")
                continue

            if "quit" in cmd or "dismiss" in cmd or "go to sleep" in cmd:
                self.jarvis.speak("Standing by in the tray, Sir.")
                self.after(0, self.hide_to_tray)
                continue

            if "sleep" in cmd:
                awake = False
                if hasattr(self.jarvis, "chat_history"):
                    self.jarvis.chat_history.clear()
                self.jarvis.speak("Standing by, Sir.")
                continue

            if cmd.startswith("play "):
                song = cmd.replace("play ", "", 1).strip()
                self.jarvis.speak(f"Searching for {song}, Sir.")
                self.update_now_playing(f"🎵 Loading: {song}...", active=True)
                def _start_track(q=song):
                    try:
                        title = self.jarvis.play_music(q)
                        self.update_now_playing(f"🎵 Now Playing: {title} ({self.jarvis.music_volume}%)", active=True)
                        self.jarvis.speak(f"Now playing {title}.")
                    except Exception:
                        self.update_now_playing("🎵 Nothing playing", active=False)
                        self.jarvis.speak("I couldn't load that track, Sir.")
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
                    self.jarvis.speak(f"Music volume set to {vol} percent, Sir.")
                continue

            if "pause music" in cmd or cmd == "pause":
                if self.jarvis.pause_music():
                    current_text = self.now_playing_label.cget("text").replace("Now Playing:", "Paused:")
                    self.update_now_playing(current_text, active=False)
                    self.jarvis.speak("Music paused, Sir.")
                continue

            if "resume music" in cmd or "unpause" in cmd or cmd == "resume":
                if self.jarvis.resume_music():
                    current_text = self.now_playing_label.cget("text").replace("Paused:", "Now Playing:")
                    self.update_now_playing(current_text, active=True)
                    self.jarvis.speak("Resuming music, Sir.")
                continue

            if "stop music" in cmd or "stop playing" in cmd:
                self.jarvis.stop_music()
                self.update_now_playing("🎵 Nothing playing", active=False)
                self.jarvis.speak("Music stopped, Sir.")
                continue

            self.set_status("● THINKING", "#080808")
            reply = self.jarvis.think(heard)
            self.jarvis.speak(reply)

    def set_status(self, text, color):
        self.after(0, lambda: self.status_label.configure(text=text, text_color=color))

    def _sync_comms_to_portal(self, sender, message):
        import threading, urllib.request, json
        def _push():
            try:
                payload = json.dumps({
                    "sender": sender,
                    "message": message,
                    "now_playing": getattr(self.jarvis, "hud_state", {}).get("now_playing", "")
                }).encode("utf-8")
                req = urllib.request.Request(
                    "http://127.0.0.1:8090/api/comms_sync",
                    data=payload,
                    headers={"Content-Type": "application/json"},
                    method="POST"
                )
                urllib.request.urlopen(req, timeout=0.6).read()
            except Exception:
                pass
        threading.Thread(target=_push, daemon=True).start()

    def append_chat(self, sender, message):
        self._sync_comms_to_portal(sender, message)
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
             self.timer_label.configure(text=f"⏱ {mins:02d}:{secs:02d}", text_color="#38BDF8")
        else:
            self.timer_label.configure(text=f"No active timer", text_color="#64748B")
        
        if self.jarvis.active_alarms:
            alarm_text = "Alarm: " + ", ".join([f"{a['name']} at {a['time']}" for a in self.jarvis.active_alarms])
            self.alarms_label.configure(text=alarm_text)
        else:
            self.alarms_label.configure(text="No active alarms")
        self.after(500, self.update_ui_elements)



if __name__ == "__main__":
    import socket
    try:
        _lock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        _lock.bind(("127.0.0.1", 47291))
    except OSError:
        raise SystemExit
    jarvis = Jarvis()
    app = JarvisHUD(jarvis)
    app.mainloop()