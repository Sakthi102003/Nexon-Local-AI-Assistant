
import subprocess
import os
import shlex
from utils.logger import log

class SystemController:
    
    COMMON_APPS = {
        "vscode": "code",
        "chrome": "start chrome",
        "notepad": "notepad",
        "calculator": "calc",
        "explorer": "explorer",
        "terminal": "cmd"
    }

    def open_application(self, app_name: str):
        """Opens an application."""
        app_name = app_name.lower().strip()
        cmd = self.COMMON_APPS.get(app_name, app_name)
        
        try:
            log.info(f"Opening application: {app_name}")
            # Windows specific start
            subprocess.Popen(cmd, shell=True)
            return f"Opened {app_name}"
        except Exception as e:
            log.error(f"Failed to open {app_name}: {e}")
            return f"Failed to open {app_name}"

    def kill_process(self, process_name: str):
        """Kills a process by name."""
        try:
            # Dangerous if not careful, but required
            # Using taskkill on windows
            subprocess.run(["taskkill", "/F", "/IM", f"{process_name}.exe"], check=True)
            log.info(f"Killed process: {process_name}")
            return f"Terminated {process_name}"
        except subprocess.CalledProcessError:
            return f"Could not find or kill process {process_name}"
        except Exception as e:
            log.error(f"Error killing process: {e}")
            return f"Error encountered while killing {process_name}"

    def execute_shell(self, command: str, require_confirmation=True):
        """Executes a shell command safely."""
        # Basic sanitization - prevent immediate destructive chaming without clear intent
        forbidden = ["rm -rf", "format", "del /f /s /q c:", "rd /s /q"]
        if any(bad in command for bad in forbidden):
             return "Command blocked for security reasons."

        log.info(f"Executing shell command: {command}")
        try:
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True
            )
            output = result.stdout if result.stdout else result.stderr
            return output.strip()[:500] # Limit output size
        except Exception as e:
            log.error(f"Shell execution error: {e}")
            return f"Execution failed: {e}"

sys_control = SystemController()
