const WebSocket = require('ws');
const ws = new WebSocket('ws://localhost:9001');

ws.on('open', () => {
    console.log('Connected to server');
});

ws.on('message', (data) => {
    const msg = JSON.parse(data);
    if (msg.event === 'stt_result') {
        addMessage('You: ' + msg.text);
    } else if (msg.event === 'ai_response') {
        addMessage('AI: ' + msg.response);
    }
});

const micBtn = document.getElementById('mic-btn');
let listening = false;

micBtn.addEventListener('click', () => {
    if (!listening) {
        ws.send(JSON.stringify({event: 'start_listening'}));
        micBtn.textContent = '🎤 Stop Listening';
        document.getElementById('status').textContent = 'Active';
    } else {
        ws.send(JSON.stringify({event: 'stop_listening'}));
        micBtn.textContent = '🎤 Start Listening';
        document.getElementById('status').textContent = 'Inactive';
    }
    listening = !listening;
});

function addMessage(text) {
    const msgDiv = document.createElement('div');
    msgDiv.textContent = text;
    document.getElementById('messages').appendChild(msgDiv);
    msgDiv.scrollIntoView();
}

// Mock system stats
setInterval(() => {
    document.getElementById('cpu').textContent = Math.floor(Math.random() * 100) + '%';
    document.getElementById('ram').textContent = Math.floor(Math.random() * 100) + '%';
    document.getElementById('disk').textContent = Math.floor(Math.random() * 100) + '%';
}, 1000);
