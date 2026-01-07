# Voice AI Assistant

A voice-controlled AI system with Python backend and Electron frontend.

## Installation

1. Install Python 3.10+
2. Install Node.js
3. `pip install -r requirements.txt`
4. Download Vosk models:
   - English: https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip
   - Bangla: https://alphacephei.com/vosk/models/vosk-model-bn-0.22.zip
   - Extract to server/model/en and server/model/bn
5. For Google STT: Place auth JSON in project root
6. For AI: Add API keys in ai_engine.py

## Running

- Backend: `python server/server.py`
- Frontend: `npm start` in ui_app/

## Troubleshooting

- Mic permission: Grant in OS
- Model loading: Check paths
- Google STT: Check auth JSON
- WebSocket: Ensure backend running
