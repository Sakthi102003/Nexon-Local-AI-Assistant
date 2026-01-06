
const socket = io();

// Elements
const reactorCore = document.getElementById('reactor-core');
const statusText = document.getElementById('status-text');
const chatLog = document.getElementById('chat-log');
const toggleBtn = document.getElementById('toggle-btn');
const cpuVal = document.getElementById('cpu-val');
const ramVal = document.getElementById('ram-val');

let isListening = true;

// Socket Events
socket.on('connect', () => {
    addLog("system", "Connected to Neural Interface.");
    socket.emit('toggle_listening', { active: true });
});

socket.on('status_update', (data) => {
    statusText.innerText = data.status;
    statusText.style.color = data.color || '#00f3ff';

    if (data.pulse) {
        reactorCore.classList.add('pulse');
    } else {
        reactorCore.classList.remove('pulse');
    }
});

socket.on('user_speech', (data) => {
    addLog("user", data.text);
});

socket.on('nexon_response', (data) => {
    addLog("nexon", data.text);
});

// Controls
toggleBtn.addEventListener('click', () => {
    isListening = !isListening;
    toggleBtn.innerText = isListening ? "PAUSE LISTENING" : "RESUME LISTENING";
    socket.emit('toggle_listening', { active: isListening });
});

// Helper
function addLog(type, text) {
    const entry = document.createElement('div');
    entry.classList.add('log-entry', type);
    entry.innerText = text;
    chatLog.appendChild(entry);
    chatLog.scrollTop = chatLog.scrollHeight;
}

// Dummy Stats Update (Real stats would need another socket event)
setInterval(() => {
    // Just a visual randomizer for "hacker" feel if real data isn't pushed constantly
    // In a real app, we'd listen for 'system_stats' event
    // cpuVal.innerText = Math.floor(Math.random() * 30 + 10) + "%";
    // ramVal.innerText = Math.floor(Math.random() * 40 + 20) + "%";
}, 2000);
