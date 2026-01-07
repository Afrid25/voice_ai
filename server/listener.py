import vosk
import pyaudio
import json
import os
from langdetect import detect
import speech_recognition as sr
import threading

class Listener:
    def __init__(self, server):
        self.server = server
        self.models = {}
        self.load_models()
        self.recognizer = sr.Recognizer()
        self.listening = False

    def load_models(self):
        model_dir = os.path.join(os.path.dirname(__file__), 'model')
        for lang in ['en', 'bn']:
            model_path = os.path.join(model_dir, lang)
            if os.path.exists(model_path):
                try:
                    self.models[lang] = vosk.Model(model_path)
                    print(f"Loaded Vosk model for {lang}")
                except Exception as e:
                    print(f"Failed to load {lang} model: {e}")

    def start_listening(self):
        self.listening = True
        threading.Thread(target=self.listen_loop).start()

    def stop_listening(self):
        self.listening = False

    def listen_loop(self):
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source)
            while self.listening:
                try:
                    audio = self.recognizer.listen(source, timeout=1)
                    text = self.recognize_audio(audio)
                    if text:
                        self.server.broadcast({"event": "stt_result", "text": text})
                except sr.WaitTimeoutError:
                    pass
                except Exception as e:
                    print(f"Listening error: {e}")

    def recognize_audio(self, audio):
        # Try Vosk first
        lang = 'en'  # Default
        if 'en' in self.models:
            rec = vosk.KaldiRecognizer(self.models['en'], 16000)
            data = audio.get_raw_data()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get('text', '').strip()
                if text:
                    lang = detect(text)
                    return text
        # Fallback to Google
        try:
            text = self.recognizer.recognize_google(audio)
            lang = detect(text)
            return text
        except:
            return None
