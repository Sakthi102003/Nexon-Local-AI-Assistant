
import os

# System Config
WAKE_WORD = "nexon"
ASSISTANT_NAME = "Nexon"
USER_NAME = "Sakthi"  # Default, can be updated via memory

# AI Brain Config
LLM_MODEL = "mistral"
VISION_MODEL = "mistral" # Ensure you run 'ollama pull llava'
USE_CLOUD_FALLBACK = True
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Voice Config
SPEECH_TIMEOUT = 5
VOICE_RATE = 175
VOICE_VOLUME = 1.0

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEMORY_DB_PATH = os.path.join(BASE_DIR, "memory", "nexon_memory.db")
LOG_FILE_PATH = os.path.join(BASE_DIR, "nexon.log")

EXIT_COMMANDS = ["exit", "quit", "shutdown", "stop listening", "bye"]
