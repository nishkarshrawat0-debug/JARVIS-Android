from offline_brain import think
from phone_control import phone_command
from study_assistant import study_command
from math_assistant import math_command
from science_assistant import science_command
from sst_assistant import sst_command
import os
import json
import datetime
import subprocess
from urllib.parse import quote_plus


MEMORY_FILE = "memory.json"
PERSONAL_FILE = "personal_memory.json"

def speak(text):
    print("\nJARVIS:", text)
    subprocess.run(["termux-tts-speak", text])

def listen():
    print("\nListening... Boliye!")
    try:
        return subprocess.check_output(
            ["termux-speech-to-text"],
            text=True
        ).strip().lower()
    except KeyboardInterrupt:
        raise
    except Exception:
        return ""

def search_google(query):
    url = "https://www.google.com/search?q=" + quote_plus(query)
    subprocess.Popen(["termux-open-url", url])
    return "Google par search khol raha hoon."
def load_personal_memory():
    try:
        with open(PERSONAL_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

personal_memory = load_personal_memory()
def reply(msg):
    msg = msg.lower().strip()

    phone_answer = phone_command(msg)
    if phone_answer:
        return phone_answer
    study_answer = study_command(msg)
    if study_answer:
        return study_answer
    math_answer = math_command(msg)
    if math_answer:
        return math_answer
    science_answer = science_command(msg)
    if science_answer:
        return science_answer
    sst_answer = sst_command(msg)
    if sst_answer:
        return sst_answer
    if "school" in msg or "स्कूल" in msg:
        return "Aapka school Saraswati Vidya Mandir hai."

    if "teacher" in msg or "teachers" in msg or "टीचर" in msg:
        teachers = personal_memory.get("favorite_teachers", [])
        return "Aapke favourite teachers hain: " + ", ".join(teachers)
    if any(x in msg for x in ["meri bahan", "meri bahno", "meri bahanon", "बहन", "बहनों"]):
        sisters = personal_memory.get("sisters", [])
        return "Aapki bahno ke naam hain: " + ", ".join(sisters)

    if any(x in msg for x in ["dosto", "doston", "dost", "दोस्त", "दोस्तों", "दोस्तों के नाम"]):
        friends = [x for x in personal_memory.get("friends", []) if x]
        return "Aapke dosto ke naam hain: " + ", ".join(friends)

    if "mera naam" in msg or "मेरा नाम" in msg:
        return "Aapka naam " + personal_memory.get("name", "abhi pata nahi") + " hai."

    if any(x in msg for x in ["namaste", "hello", "नमस्ते"]):
        return "Hello! Main JARVIS hoon."

    if "search" in msg or "सर्च" in msg or "खोजो" in msg:
        query = msg
        for word in ["jarvis", "google par", "google mein", "search karo", "search", "सर्च करो", "खोजो"]:
            query = query.replace(word, "")
        query = query.strip()
        if query:
            return search_google(query)
        return "Kya search karna hai?"

    if "naam" in msg or "नाम" in msg:
        return "Mera naam JARVIS hai."

    if "time" in msg or "समय" in msg:
        return datetime.datetime.now().strftime("Abhi %I:%M %p hai.")

    if "date" in msg or "तारीख" in msg:
        return datetime.datetime.now().strftime("Aaj %d-%m-%Y hai.")

    if "study" in msg or "padhai" in msg or "पढ़ाई" in msg:
        return "Chaliye padhai shuru karte hain."

    if any(x in msg for x in ["band", "exit", "बंद"]):
        return "Goodbye! JARVIS shutting down."

    return think(msg)   	
history = []

if os.path.exists(MEMORY_FILE):
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            history = json.load(f)
    except:
        history = []

speak("Hello Nishkarsh. JARVIS online.")

try:
    while True:
        user = listen()
        if not user:
            speak("Please repeat.")
            continue

        print("You:", user)
        answer = reply(user)

        history.append({"user": user, "jarvis": answer})

        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2)

        speak(answer)

        if any(x in user for x in ["band", "exit", "बंद"]):
            break

except KeyboardInterrupt:
    print("\nJARVIS safely stopped.")
