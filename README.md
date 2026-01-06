
# NEXON | Local-First AI Assistant

> **A futuristic, privacy-focused AI assistant that lives on your machine.**

NEXON is a powerful desktop assistant inspired by systems like JARVIS. It runs **offline-first** using local LLMs (Ollama), capabilities to control your system, visual perception, and a futuristic "Reactor" style web interface.

![Nexon Banner](https://img.shields.io/badge/Status-Online-00f3ff?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Ollama](https://img.shields.io/badge/AI-Ollama-000000?style=for-the-badge)

## ⚡ Features

*   **🗣️ Voice Interaction**: Continuous listening loop with hotword detection ("Nexon").
*   **🧠 Local Intelligence**: Powered by **Mistral** and **LLaVA** via Ollama. No data leaves your device unless you enable cloud fallback.
*   **👁️ Visual Perception**: Can "see" your screen or webcam feed to answer questions about what it sees.
*   **💾 Long-Term Memory**: Remembers your projects, notes, and preferences using a SQLite database.
*   **💻 System Control**: Open apps, kill processes, and monitor system resources (CPU/RAM/Battery).
*   **🖥️ Dual Interface**: 
    *   **Terminal UI**: Minimalist hacker-style green-on-black text.
    *   **Web UI**: Futuristic "Iron Man" style React-like interface with real-time status pulses.

## 🛠️ Tech Stack

*   **Core**: Python 3.10+
*   **AI Engine**: [Ollama](https://ollama.ai) (Mistral / LLaVA)
*   **Voice**: `SpeechRecognition` (Input) + `pyttsx3` (Offline Output)
*   **Vision**: `OpenCV`, `PyAutoGUI`
*   **Web UI**: `Flask`, `Socket.IO`
*   **Memory**: `SQLite3`

## 🚀 Installation

### 1. Prerequisites
*   **Python 3.10+** installed.
*   **[Ollama](https://ollama.ai)** installed and running.

### 2. Clone the Repository
```bash
git clone https://github.com/yourusername/nexon.git
cd nexon
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
*Note for Windows users: If `PyAudio` fails, install it via `pipwin install pyaudio`.*

### 4. Setup AI Models
Pull the required models in Ollama:
```bash
ollama pull mistral  # For chat logic
ollama pull llava    # For vision (optional)
```
> **💡 System Performance Tip**: 
> *   If you have a **good GPU/System**, use **`llava`** for full vision capabilities.
> *   If you have a **slower system**, you can skip `llava` and use **`mistral`** (edit `config.py` to change `VISION_MODEL`).

## 🎮 Usage

### Start the System
Run the server to launch the full experience (Backend + Web UI):
```bash
python server.py
```
*The Web UI will automatically open at `http://localhost:5000`.*

### Voice Commands

| Category | Example Command |
| :--- | :--- |
| **System** | "Open Chrome", "Kill Calculator", "What is my CPU usage?" |
| **Vision** | "Look at my screen", "What do you see?" (Camera) |
| **Memory** | "Remember that I'm working on the Portfolio", "What project am I doing?" |
| **Chat** | "Explain quantum computing briefly", "Status report" |

## 📂 Project Structure

```
nexon/
├── main.py            # Terminal-only entry point
├── server.py          # Web UI + Backend entry point
├── kernel.py          # Core logic processor
├── config.py          # Configuration (Wake word, Models)
├── brain/             # LLM & Intent classification
├── memory/            # SQLite database management
├── system/            # System control & monitoring
├── vision/            # Computer vision (Screen/Camera)
├── voice/             # STT & TTS modules
└── ui_web/            # Flask Web Interface
```

## 🛡️ Privacy & Security
*   **Offline First**: Default configuration uses strictly local models.
*   **Safe Execution**: Destructive system commands (like format/delete) are blocked.
*   **Open Source**: Fully transparent code.

## 🤝 Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License
[MIT](https://choosealicense.com/licenses/mit/)
