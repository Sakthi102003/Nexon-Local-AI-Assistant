
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import threading
import time
import os
import webbrowser

from config import WAKE_WORD, EXIT_COMMANDS, ASSISTANT_NAME
from voice.listener import listener
from voice.speaker import speaker
from kernel import process_command
from utils.logger import log

# Setup Flask
app_dir = os.path.dirname(os.path.abspath(__file__))
template_dir = os.path.join(app_dir, 'ui_web', 'templates')
static_dir = os.path.join(app_dir, 'ui_web', 'static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Global State
LISTENING_ACTIVE = False
SHUTDOWN_EVENT = threading.Event()

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    log.info("Client connected to Web UI")
    emit('status_update', {'status': 'System Online', 'color': 'cyan'})

@socketio.on('toggle_listening')
def handle_toggle(data):
    global LISTENING_ACTIVE
    if data['active']:
        log.info("UI requested listening start")
        LISTENING_ACTIVE = True
        # Start background thread if not already running
        if threading.active_count() < 2: # Very rough check, better to use a flag
             socketio.start_background_task(target=background_listen_loop)
    else:
        log.info("UI requested listening stop")
        LISTENING_ACTIVE = False
        emit('status_update', {'status': 'Paused', 'color': 'orange'})

def background_listen_loop():
    """Main AI Loop designed for background execution."""
    global LISTENING_ACTIVE
    
    log.info("Starting Background Loop")
    socketio.emit('status_update', {'status': 'Initializing Audio...', 'color': 'yellow'})
    speaker.speak(f"{ASSISTANT_NAME} Interface Ready.")
    
    # Initial trigger
    LISTENING_ACTIVE = True 

    while not SHUTDOWN_EVENT.is_set():
        if not LISTENING_ACTIVE:
            time.sleep(1)
            continue
            
        socketio.emit('status_update', {'status': 'Listening...', 'color': 'green', 'pulse': True})
        
        # Listen
        text = listener.listen()
        
        if text:
            # Wake Word Check (Optional if button triggers, but good for continuous)
            if WAKE_WORD in text:
                command = text.replace(WAKE_WORD, "").strip()
                
                socketio.emit('user_speech', {'text': text})
                
                if not command:
                    socketio.emit('status_update', {'status': 'Awaiting Command...', 'color': 'cyan'})
                    speaker.speak("Yes?")
                    continue
                
                # Processing
                socketio.emit('status_update', {'status': 'Processing...', 'color': 'blue', 'pulse': True})
                response = process_command(command)
                
                # Output
                socketio.emit('nexon_response', {'text': response})
                socketio.emit('status_update', {'status': 'Speaking...', 'color': 'purple', 'pulse': True})
                speaker.speak(response)
                
                socketio.emit('status_update', {'status': 'Idle', 'color': 'cyan', 'pulse': False})

def start_server():
    # Open browser automatically
    webbrowser.open("http://127.0.0.1:5000")
    # Start loop immediately in background for seamless exp
    socketio.start_background_task(target=background_listen_loop)
    socketio.run(app, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    start_server()
