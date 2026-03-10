import webbrowser
import time

class Automation:
    @staticmethod
    def search_web(query):
        url = f"https://www.google.com/search?q={query}"
        webbrowser.open(url)
        return f"Searching the web for {query}."

    @staticmethod
    def open_website(url_or_name):
        url_or_name = url_or_name.lower().strip()
        
        sites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "github": "https://github.com",
            "chatgpt": "https://chat.openai.com",
        }
        
        url = sites.get(url_or_name, None)
        if not url:
            if not url_or_name.startswith("http"):
                url = f"https://www.{url_or_name}.com"
            else:
                url = url_or_name
                
        webbrowser.open(url)
        return f"Opening {url_or_name}."

    @staticmethod
    def type_text(text):
        try:
            import pyautogui
            # Allow a little time to focus the window
            time.sleep(1)
            pyautogui.write(text, interval=0.05)
            return "Text typed successfully."
        except Exception as e:
            return f"Failed to type text. Display or Wayland error: {str(e)}"
