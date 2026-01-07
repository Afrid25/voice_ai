import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
import time
import speech_recognition as sr
from websocket import create_connection, WebSocketConnectionClosedException
from utils.helpers import detect_language, speak

SERVER_IP = '192.168.1.100'  # Change to laptop's IP
PORT = 9001

def listen_and_send(ws):
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening on mobile...")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio, language='en-US,bn-BD')
            lang = detect_language(text)
            print(f"Recognized on mobile: {text} ({lang})")
            # Send to server
            ws.send(json.dumps({'text': text}))
            # Receive response
            response_data = json.loads(ws.recv())
            response = response_data.get('response', 'No response')
            speak(response, lang)
    except sr.UnknownValueError:
        print("Could not understand audio on mobile")
    except sr.RequestError as e:
        print(f"Request error: {e}")
    except Exception as e:
        print(f"Error: {e}")

def main():
    while True:
        try:
            ws = create_connection(f"ws://{SERVER_IP}:{PORT}")
            print("Connected to server")
            while True:
                listen_and_send(ws)
        except WebSocketConnectionClosedException:
            print("Connection lost, reconnecting...")
            time.sleep(5)  # Wait before reconnect
        except Exception as e:
            print(f"Connection error: {e}")
            time.sleep(5)

if __name__ == "__main__":
    main()
