
import pyttsx3
from config import VOICE_RATE, VOICE_VOLUME, ASSISTANT_NAME
from utils.logger import log

class Speaker:
    def __init__(self):
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', VOICE_RATE)
            self.engine.setProperty('volume', VOICE_VOLUME)
            
            # Select a voice (optional, try to pick a good one if available)
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if "david" in voice.name.lower(): # Common good Windows voice
                    self.engine.setProperty('voice', voice.id)
                    break
        except Exception as e:
            log.error(f"Failed to initialize TTS engine: {e}")

    def speak(self, text):
        """Speak the text aloud."""
        if not text:
            return
        
        log.info(f"{ASSISTANT_NAME} Speaking: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            log.error(f"TTS Error: {e}")

speaker = Speaker()
