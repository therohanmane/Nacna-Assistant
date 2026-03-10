import os
import psutil
import datetime
import subprocess

class SystemControl:
    @staticmethod
    def get_time():
        now = datetime.datetime.now()
        return f"The current time is {now.strftime('%I:%M %p')}."

    @staticmethod
    def get_date():
        now = datetime.datetime.now()
        return f"Today is {now.strftime('%A, %B %d, %Y')}."

    @staticmethod
    def get_system_stats():
        cpu_usage = psutil.cpu_percent(interval=1)
        # memory info
        mem = psutil.virtual_memory()
        mem_usage = mem.percent
        
        # battery if laptop
        battery = psutil.sensors_battery()
        bat_str = f" Battery is at {battery.percent}%." if battery else ""
        
        return f"CPU usage is at {cpu_usage} percent. Memory usage is {mem_usage} percent.{bat_str}"

    @staticmethod
    def shutdown_system(confirm=False):
        if not confirm:
            return "Sir, please confirm you want to shut down the system."
        
        os.system("shutdown now")
        return "Shutting down the system now."

    @staticmethod
    def open_application(app_name):
        app_name = app_name.lower().strip()
        
        # very basic mapping for linux
        apps = {
            "browser": "google-chrome",
            "chrome": "google-chrome",
            "firefox": "firefox",
            "terminal": "gnome-terminal",
            "vscode": "code",
            "code editor": "code"
        }
        
        cmd = apps.get(app_name, app_name)
        
        try:
            # We use Popen so we don't block the assistant
            subprocess.Popen([cmd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f"Opening {app_name}."
        except FileNotFoundError:
            return f"I could not find the application {app_name} installed."
        except Exception as e:
            return f"Failed to open {app_name}. Error: {str(e)}"
