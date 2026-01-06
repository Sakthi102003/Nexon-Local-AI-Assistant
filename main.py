
import sys
import time
from config import WAKE_WORD, EXIT_COMMANDS, ASSISTANT_NAME
from ui.terminal import ui
from voice.listener import listener
from voice.speaker import speaker
from brain.intent import classifier
from brain.llm import brain
from system.commands import sys_control
from system.monitor import get_system_stats
from memory.store import memory
from vision.eyes import eyes
from utils.logger import log

def handle_system_intent(action, target):
    if action == "open_app":
        return sys_control.open_application(target)
    elif action == "kill_process":
        return sys_control.kill_process(target)
    elif action == "system_stats":
        stats = get_system_stats()
        return f"CPU: {stats['cpu']}, RAM: {stats['ram_percent']}, Battery: {stats['battery']}"
    return "System command not recognized."

def handle_memory_intent(action, content):
    if action == "write_memory":
        memory.add_memory("user_note", content)
        return f"I've saved that: {content}"
    return "Memory command unclear."


def handle_vision_intent(action):
    image_path = None
    if action == "see_screen":
        ui.update_status("Capturing Screenshot")
        image_path = eyes.see_screen()
        prompt = "Describe what is on my screen in detail."
    elif action == "see_camera":
        ui.update_status("Accessing Camera")
        image_path = eyes.see_camera()
        prompt = "Describe what you see in this image."
    
    if not image_path:
        return "Failed to capture visual input."
        
    ui.update_status("Analyzing Image")
    system_prompt = "You are Nexon. Analyze the visual input provided. Be concise."
    
    response = brain.think(prompt, system_prompt, image_path=image_path)
    return response

def handle_chat_intent(query):
    # Context Loading (RAG-lite)
    recent_memories = memory.get_memories(limit=3)
    projects = memory.get_projects()
    
    context = "USER CONTEXT:\n"
    for m in recent_memories:
        context += f"- {m['content']}\n"
    
    if projects:
        context += "ACTIVE PROJECTS:\n"
        for p in projects:
            context += f"- {p['name']}: {p['description']}\n"
            
    system_prompt = f"""You are NEXON, an advanced AI assistant. 
    Keep answers short, hacker-style, and practical. 
    Use the provided User Context to answer personal questions."""
    
    full_prompt = f"{context}\n\nUser: {query}\nNexon:"
    
    response = brain.think(full_prompt, system_prompt)
    return response

def process_command(text: str):
    ui.update_status("Processing")
    
    intent_type, action, payload = classifier.identify(text)
    
    response_text = ""
    
    if intent_type == "system_control":
        response_text = handle_system_intent(action, payload)
    elif intent_type == "memory_update":
        response_text = handle_memory_intent(action, payload)
    elif intent_type == "vision":
        response_text = handle_vision_intent(action)
    else:
        # Chat / Complex Question
        response_text = handle_chat_intent(payload)
    
    return response_text

def main_loop():
    ui.show_banner()
    speaker.speak(f"{ASSISTANT_NAME} Online.")
    
    while True:
        ui.update_status("Listening")
        
        # Listen for audio
        text = listener.listen()
        
        if not text:
            continue
            
        # Check for wake word or direct address
        if WAKE_WORD in text:
            # Strip wake word
            command = text.replace(WAKE_WORD, "").strip()
            
            if not command:
                # User just said "Nexon", prompt for command
                ui.assistant_response("I'm listening.")
                speaker.speak("Yes?")
                continue
                
            ui.user_input(text)
            
            # Check exit
            if any(cmd in command for cmd in EXIT_COMMANDS):
                ui.assistant_response("Shutting down system. Goodbye.")
                speaker.speak("System offline.")
                break
            
            # Process
            ui.update_status("Thinking")
            response = process_command(command)
            
            # Output
            ui.update_status("Executing")
            ui.assistant_response(response)
            speaker.speak(response)
            
        else:
            # Optional: Log ambient noise or ignored speech
            pass

if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        print("\nForce Quit.")
