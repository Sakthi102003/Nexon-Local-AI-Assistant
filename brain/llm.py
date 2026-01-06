
import ollama
import openai
from config import LLM_MODEL, USE_CLOUD_FALLBACK, OPENAI_API_KEY
from utils.logger import log

class Brain:
    def __init__(self):
        self.model = LLM_MODEL
        
    def query_ollama(self, prompt: str, system_prompt: str = "", image_path: str = None):
        """Query local Ollama instance."""
        try:
            messages = []
            if system_prompt:
                messages.append({'role': 'system', 'content': system_prompt})
            
            msg = {'role': 'user', 'content': prompt}
            if image_path:
                msg['images'] = [image_path]
                # Use Vision Model for images
                model = __import__('config').VISION_MODEL
            else:
                model = self.model
            
            messages.append(msg)
            
            response = ollama.chat(model=model, messages=messages)
            return response['message']['content']
        except Exception as e:
            log.error(f"Ollama Error: {e}")
            if "not found" in str(e) and image_path:
                 return "Error: Vision model (llava) not found. Run 'ollama pull llava'."
            return None

    def query_cloud(self, prompt: str, system_prompt: str = "", image_path: str = None):
        """Fallback to OpenAI/Cloud."""
        if not OPENAI_API_KEY:
            return "Cloud fallback disabled or API Key missing."
        
        # Note: OpenAI Vision API structure is slightly different, ignored for simplicity in this step 
        # unless explicitly requested, focusing on Ollama implementation.
        # Simple text fallback for now if image is passed to cloud in this specific snippet.
        if image_path:
            return "Cloud vision not configured in this version."
            
        try:
            client = openai.OpenAI(api_key=OPENAI_API_KEY)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            log.error(f"Cloud API Error: {e}")
            return "Cloud Error."

    def think(self, prompt: str, system_prompt: str = "You are Nexon, a helpful AI assistant.", image_path: str = None):
        """Main entry point for thinking."""
        # Try Local
        result = self.query_ollama(prompt, system_prompt, image_path)
        if result:
            return result
        
        # Try Cloud
        if USE_CLOUD_FALLBACK:
            log.info("Falling back to cloud LLM...")
            return self.query_cloud(prompt, system_prompt, image_path)
        
        return "I am unable to process that request right now."

brain = Brain()
