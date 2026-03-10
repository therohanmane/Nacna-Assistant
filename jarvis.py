import os
import sys
import time
from PySide6.QtCore import QThread, Signal
from PySide6.QtWidgets import QApplication

# Add parent directory to path to allow importing from core/
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.audio import ListenEngine, SpeechEngine
from core.ai_brain import AIBrain
from skills.system_control import SystemControl
from skills.automation import Automation
from skills.cybersecurity import Cybersecurity
from skills.developer import Developer
from ui.dashboard import JarvisDashboard

class AssistantLogic(QThread):
    # Signals to communicate with the GUI
    status_changed = Signal(str)
    log_message = Signal(str, str)

    def __init__(self):
        super().__init__()
        self.listener = ListenEngine()
        self.speaker = SpeechEngine()
        self.brain = AIBrain()
        
        self.active = False
        
    def run(self):
        # Startup sequence
        welcome_msg = f"System initialization complete. {self.brain.get_name().capitalize()} is online."
        self.log_message.emit("Jarvis", welcome_msg)
        self.speaker.speak(welcome_msg)
        
        self.status_changed.emit("PASSIVE LISTENING")

        while True:
            # Continuously listen
            self.status_changed.emit("PASSIVE LISTENING" if not self.active else "ACTIVE LISTENING")
            audio_text = self.listener.listen()
            
            if not audio_text:
                continue
            
            current_name = self.brain.get_name()
            
            # Wake word detection
            if not self.active:
                if current_name in audio_text:
                    self.active = True
                    self.status_changed.emit("ACTIVE LISTENING")
                    self.speaker.speak("Yes, sir?")
                continue
                
            # If active, process the command
            if self.active:
                self.log_message.emit("User", audio_text)
                self.status_changed.emit("PROCESSING...")

                # Check for sleep command to go back to passive listening
                if "sleep" in audio_text or "stop listening" in audio_text:
                    self.active = False
                    reply = "Going offline. Let me know if you need me."
                    self.log_message.emit("Jarvis", reply)
                    self.speaker.speak(reply)
                    continue
                    
                if "exit system" in audio_text or "shutdown completely" in audio_text:
                    reply = "Shutting down the system. Goodbye, sir."
                    self.log_message.emit("Jarvis", reply)
                    self.speaker.speak(reply)
                    os._exit(0) # hard exit entire py application
                
                # Intent routing (very basic hardcoded routing for now)
                response = None
                
                if "time" in audio_text:
                    response = SystemControl.get_time()
                elif "date" in audio_text:
                    response = SystemControl.get_date()
                elif "system status" in audio_text or "cpu usage" in audio_text:
                    response = SystemControl.get_system_stats()
                elif "open " in audio_text:
                    app = audio_text.replace("open ", "").strip()
                    if ".com" in app or "website" in app:
                        response = Automation.open_website(app.replace("website", "").strip())
                    else:
                        response = SystemControl.open_application(app)
                elif "search for " in audio_text:
                    query = audio_text.replace("search for ", "").strip()
                    response = Automation.search_web(query)
                elif "type " in audio_text:
                    text = audio_text.replace("type ", "").strip()
                    response = Automation.type_text(text)
                elif "local ip" in audio_text or "my ip" in audio_text:
                    response = Cybersecurity.get_local_ip()
                elif "scan network" in audio_text or "run nmap" in audio_text:
                    response = Cybersecurity.run_nmap_scan("192.168.1.1/24")
                elif "git status" in audio_text:
                    response = Developer.get_git_status()
                elif "run tests" in audio_text:
                    response = Developer.run_tests()
                elif "shutdown system" in audio_text:
                    response = SystemControl.shutdown_system(confirm=True)
                
                # Fallback to AI Brain if no specific hardcoded intent was matched
                if not response:
                    response = self.brain.process_command(audio_text)
                    
                self.log_message.emit(self.brain.get_name().capitalize(), response)
                self.speaker.speak(response)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Show GUI
    window = JarvisDashboard()
    window.show()

    # Start logic in background thread
    logic_thread = AssistantLogic()
    logic_thread.status_changed.connect(window.update_status)
    logic_thread.log_message.connect(window.add_log)
    logic_thread.start()

    sys.exit(app.exec())
