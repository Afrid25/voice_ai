import asyncio
import edge_tts
import pyttsx3
import os

class TTS:
    def __init__(self):
        self.engine = pyttsx3.init()

    async def speak_edge(self, text, lang='en'):
        voice = 'en-US-AriaNeural' if lang == 'en' else 'bn-IN-TanishaaNeural'
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save("temp.mp3")
        if os.name == 'nt':
            os.system("start temp.mp3")
        else:
            os.system("xdg-open temp.mp3")
        os.remove("temp.mp3")

    def speak_pyttsx3(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def speak(self, text, lang='en'):
        try:
            asyncio.run(self.speak_edge(text, lang))
        except Exception as e:
            print(f"Edge-TTS failed: {e}, using pyttsx3")
            self.speak_pyttsx3(text)
