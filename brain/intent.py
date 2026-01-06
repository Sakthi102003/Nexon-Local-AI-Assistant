
import re
from brain.llm import brain

class IntentClassifier:
    
    SYSTEM_PATTERNS = [
        (r"open (.+)", "open_app"),
        (r"start (.+)", "open_app"),
        (r"launch (.+)", "open_app"),
        (r"close (.+)", "kill_process"),
        (r"kill (.+)", "kill_process"),
        (r"stop (.+)", "kill_process"),
        (r"cpu usage", "system_stats"),
        (r"ram usage", "system_stats"),
        (r"battery", "system_stats"),
        (r"system status", "system_stats"),
    ]
    
    MEMORY_PATTERNS = [
        (r"remember (that )?(.*)", "write_memory"),
        (r"don't forget (.*)", "write_memory"),
        (r"save note (.*)", "write_memory"),
    ]

    VISION_PATTERNS = [
        (r"what is on (my )?screen", "see_screen"),
        (r"look at (my )?screen", "see_screen"),
        (r"read (my )?screen", "see_screen"),
        (r"what do you see", "see_camera"),
        (r"look at this", "see_camera"),
        (r"watch this", "see_camera"),
        (r"use (your )?camera", "see_camera"),
        (r"use (your )?eyes", "see_camera"),
    ]

    def identify(self, text: str):
        """Identify intent from text."""
        text = text.lower().strip()
        
        # 1. Regex Checks (Fast)
        for pattern, action in self.SYSTEM_PATTERNS:
            match = re.search(pattern, text)
            if match:
                return "system_control", action, match.groups()[0] if match.groups() else None

        for pattern, action in self.MEMORY_PATTERNS:
            match = re.search(pattern, text)
            if match:
                return "memory_update", action, match.groups()[-1]

        for pattern, action in self.VISION_PATTERNS:
            match = re.search(pattern, text)
            if match:
                return "vision", action, None

        # 2. LLM Checks (Fallback/Complex)
        # Use LLM to classify if not obvious
        # For simplicity in this offline-first version, we treat everything else as 'casual_response' 
        # or 'question' which is handled by the Brain via RAG or direct answer.
        
        # If the user asks about stored info ("What did I say about X?"), it is a question, 
        # but needs memory context.
        
        return "casual_response", "chat", text

classifier = IntentClassifier()
