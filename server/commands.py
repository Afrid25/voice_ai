import os
import subprocess
import pyautogui
import platform
import webbrowser

class Commands:
    def __init__(self, server, ai_engine, tts):
        self.server = server
        self.ai_engine = ai_engine
        self.tts = tts

    def process(self, text):
        text_lower = text.lower()
        if 'open' in text_lower:
            if 'chrome' in text_lower:
                if platform.system() == 'Windows':
                    os.startfile('chrome')
                else:
                    subprocess.run(['google-chrome'])
                self.server.broadcast({"event": "command_triggered", "command": "open chrome"})
                self.tts.speak("Chrome opened")
            elif 'youtube' in text_lower:
                webbrowser.open('https://youtube.com')
                self.tts.speak("YouTube opened")
        elif 'search' in text_lower:
            query = text_lower.replace('search', '').strip()
            webbrowser.open(f'https://google.com/search?q={query}')
            self.tts.speak(f"Searching for {query}")
        elif 'volume up' in text_lower:
            pyautogui.press('volumeup')
            self.tts.speak("Volume up")
        elif 'volume down' in text_lower:
            pyautogui.press('volumedown')
            self.tts.speak("Volume down")
        elif 'mute' in text_lower:
            pyautogui.press('volumemute')
            self.tts.speak("Muted")
        elif 'play' in text_lower:
            pyautogui.press('playpause')
            self.tts.speak("Playing")
        elif 'pause' in text_lower:
            pyautogui.press('playpause')
            self.tts.speak("Paused")
        elif 'shutdown' in text_lower:
            if platform.system() == 'Windows':
                os.system('shutdown /s /t 1')
        elif 'restart' in text_lower:
            if platform.system() == 'Windows':
                os.system('shutdown /r /t 1')
        elif 'sleep' in text_lower:
            if platform.system() == 'Windows':
                os.system('rundll32.exe powrprof.dll,SetSuspendState 0,1,0')
        else:
            # Not a command, send to AI
            response = self.ai_engine.generate_response(text)
            self.server.broadcast({"event": "ai_response", "response": response})
            self.tts.speak(response)
