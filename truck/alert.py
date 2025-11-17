# alert.py

import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def voice_alert(message):
    print(f"[🔊 VOICE ALERT] {message}")
    engine.say(message)
    engine.runAndWait()

def check_and_alert(track_id, dock, elapsed, moved, alerted_ids):
    WAIT_TIME = 120
    if not moved and elapsed > WAIT_TIME and track_id not in alerted_ids:
        message = f"Truck {track_id} has been idle for {int(elapsed)} seconds at {dock}"
        print(f"🚨 {message}")
        voice_alert(message)
        alerted_ids.add(track_id)
