import asyncio
import edge_tts
import pyttsx3
from langdetect import detect
import os
import glob

# Language detection using langdetect
def detect_language(text):
    try:
        lang = detect(text)
        if lang == 'bn':
            return 'bn'
        else:
            return 'en'
    except:
        # Fallback to regex
        import re
        if re.search(r'[\u0980-\u09FF]', text):
            return 'bn'
        else:
            return 'en'

# Text-to-Speech function using edge-tts for better support
async def speak_async(text, lang='en'):
    voice = 'bn-BD-NabanitaNeural' if lang == 'bn' else 'en-US-AriaNeural'
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save("temp_audio.mp3")
    # Play the audio
    import playsound
    playsound.playsound("temp_audio.mp3", True)
    os.remove("temp_audio.mp3")

def speak(text, lang='en'):
    # Run async function
    try:
        asyncio.run(speak_async(text, lang))
    except Exception as e:
        print(f"Edge-TTS failed: {e}, using pyttsx3")
        speak_pyttsx3(text, lang)

# Fallback TTS with pyttsx3
def speak_pyttsx3(text, lang='en'):
    try:
        import pythoncom
        pythoncom.CoInitialize()  # Fix for COM errors in threads
    except ImportError:
        pass  # pythoncom not available
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        if lang == 'bn':
            for voice in voices:
                if 'bangla' in voice.name.lower() or 'bengali' in voice.name.lower():
                    engine.setProperty('voice', voice.id)
                    break
            else:
                engine.setProperty('voice', voices[1].id if len(voices) > 1 else voices[0].id)
        else:
            engine.setProperty('voice', voices[0].id)
        engine.setProperty('rate', 180)
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"pyttsx3 failed: {e}")

# Utility to check if running on Windows
import platform
def is_windows():
    return platform.system() == 'Windows'
