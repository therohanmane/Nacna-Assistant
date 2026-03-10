import speech_recognition as sr
import pyttsx3
import os
import time

class SpeechEngine:
    def __init__(self):
        # Initialize text-to-speech
        self.engine = pyttsx3.init()
        # You can customize the voice, rate, and volume here
        # voices = self.engine.getProperty('voices')
        # self.engine.setProperty('voice', voices[0].id) # 0 for male, 1 for female (usually)

    def speak(self, text):
        print(f"[Assistant] {text}")
        self.engine.say(text)
        self.engine.runAndWait()

class ListenEngine:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Adjust for ambient noise on initialization
        with self.microphone as source:
            print("[System] Adjusting for ambient noise...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

    def listen(self):
        with self.microphone as source:
            print("\n[System] Listening...")
            try:
                # listen for up to 5 seconds before giving up and trying again
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                return ""
        
        try:
            print("[System] Recognizing...")
            # Use Google Speech Recognition for now. Vosk/Whisper can be added later for offline mode.
            command = self.recognizer.recognize_google(audio)
            print(f"[User] {command}")
            return command.lower()
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as e:
            print(f"[System] Could not request results from Google Speech Recognition service; {e}")
            return ""
        except Exception as e:
            print(f"[System] An error occurred during recognition: {e}")
            return ""
