
import speech_recognition as sr
from config import WAKE_WORD, SPEECH_TIMEOUT
from utils.logger import log

class Listener:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        with self.microphone as source:
            log.info("Calibrating microphone for ambient noise...")
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
            log.info("Calibration complete.")

    def listen(self):
        """Listen for a single phrase and return text."""
        with self.microphone as source:
            try:
                # log.debug("Listening...")
                audio = self.recognizer.listen(source, timeout=SPEECH_TIMEOUT, phrase_time_limit=10)
                text = self.recognizer.recognize_google(audio).lower()
                log.debug(f"Recognized: {text}")
                return text
            except sr.WaitTimeoutError:
                return None
            except sr.UnknownValueError:
                return None
            except sr.RequestError as e:
                log.error(f"Speech service error: {e}")
                return None
            except Exception as e:
                log.error(f"Listener error: {e}")
                return None

listener = Listener()
