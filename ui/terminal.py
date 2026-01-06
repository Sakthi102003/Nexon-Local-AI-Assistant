
import sys
import time
import shutil
from colorama import init, Fore, Style
from datetime import datetime

init(autoreset=True)

class TerminalUI:
    def __init__(self):
        self.width = shutil.get_terminal_size().columns
        self.colors = {
            "primary": Fore.GREEN,
            "secondary": Fore.CYAN,
            "alert": Fore.RED,
            "text": Fore.WHITE,
            "dim": Style.DIM
        }

    def show_banner(self):
        banner = """
    ███╗   ██╗███████╗██╗  ██╗ ██████╗ ███╗   ██╗
    ████╗  ██║██╔════╝╚██╗██╔╝██╔═══██╗████╗  ██║
    ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║██╔██╗ ██║
    ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║██║╚██╗██║
    ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝██║ ╚████║
    ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝
        """
        print(self.colors["primary"] + banner)
        print(self.colors["dim"] + "    SYSTEM ONLINE | LOCAL INTELLIGENCE ACTIVE".center(60))
        print("-" * self.width)

    def typing_effect(self, text, speed=0.03):
        """Simulates typing effect."""
        # Simple hack: Print color code first, then text chars
        # Doing full ANSI parsing is complex, so we assume usage of color + text in args
        # or we just print normally if it's too risky.
        # Check if text starts with an escape sequence (simplified check)
        
        sys.stdout.write(text)
        sys.stdout.flush()
        # Fallback to no-typing effect for now if color codes are mixed in complex ways
        # tailored for this specific issue. 
        # If we want typing effect, we need to strip codes or print code then chars.
        print() # Newline

    def update_status(self, status: str):
        """Show current system status."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        sys.stdout.write(f"\r{self.colors['dim']}[{timestamp}] {self.colors['secondary']}{status}..." + " " * 10)
        sys.stdout.flush()

    def user_input(self, text: str):
        print(f"\n{self.colors['dim']}> {self.colors['text']}{text}")

    def assistant_response(self, text: str):
        print(f"\n{self.colors['primary']}NEXON: ", end="")
        self.typing_effect(f"{self.colors['text']}{text}")

ui = TerminalUI()
