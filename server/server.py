from websocket_server import WebsocketServer
from listener import Listener
from commands import Commands
from ai_engine import AIEngine
from tts import TTS
import json

class Server:
    def __init__(self):
        self.server = WebsocketServer(host='0.0.0.0', port=9001)
        self.server.set_fn_new_client(self.new_client)
        self.server.set_fn_message_received(self.message_received)
        self.clients = []
        self.listener = Listener(self)
        self.ai_engine = AIEngine()
        self.tts = TTS()
        self.commands = Commands(self, self.ai_engine, self.tts)

    def new_client(self, client, server):
        self.clients.append(client)
        print("New client connected")

    def message_received(self, client, server, message):
        data = json.loads(message)
        if data.get('event') == 'start_listening':
            self.listener.start_listening()
        elif data.get('event') == 'stop_listening':
            self.listener.stop_listening()
        elif data.get('event') == 'tts_request':
            self.tts.speak(data['text'])

    def broadcast(self, data):
        for client in self.clients:
            self.server.send_message(client, json.dumps(data))

    def run(self):
        self.server.run_forever()

if __name__ == "__main__":
    server = Server()
    server.run()
