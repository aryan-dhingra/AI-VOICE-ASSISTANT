import speech_recognition as sr
import webbrowser
import win32com.client
import openai
import datetime
import re
import pywhatkit
import random
import time


# 🔐 OpenAI API Key (OPTIONAL)
apikey = "PASTE_YOUR_API_KEY_HERE"


class VoiceAssistant:
    def __init__(self):
        self.speaker = win32com.client.Dispatch("SAPI.SpVoice")
        self.speaker.Voice = self.speaker.GetVoices().Item(1)
        self.chat_history = ""

    # ---------------- BASIC SPEAK ----------------

    def speak(self, text):
        self.speaker.speak(text)

    # ---------------- AI CHAT (OPTIONAL) ----------------

    def chat(self, query):
        if not apikey or "PASTE_YOUR_API_KEY" in apikey:
            self.speak("AI response is disabled.")
            return "AI response is disabled."

        openai.api_key = apikey
        self.chat_history += f"User: {query}\nAssistant: "

        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=self.chat_history,
            temperature=0.7,
            max_tokens=150
        )

        answer = response["choices"][0]["text"].strip()
        self.chat_history += answer + "\n"
        self.speak(answer)
        return answer

    # ---------------- JOKES ----------------

    def tell_joke(self):
        jokes = [
            "Why don’t programmers like nature? Because it has too many bugs.",
            "Why did the computer catch a cold? Because it forgot to close Windows.",
            "Why was the math book sad? Because it had too many problems.",
            "Why do Java developers wear glasses? Because they don’t see sharp.",
            "Teacher: Why are you late? Student: Because of traffic. Teacher: There is no traffic on WhatsApp."
        ]

        joke = random.choice(jokes)
        time.sleep(0.5)
        self.speak(joke)
        return joke

    # ---------------- VOICE INPUT ----------------

    def take_command(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            try:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source)
                query = recognizer.recognize_google(audio, language="en-IN")
                return query
            except:
                return ""

    # ---------------- OPEN WEBSITES ----------------

    def open_website(self, query):
        sites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "wikipedia": "https://www.wikipedia.org",
            "instagram": "https://www.instagram.com",
            "facebook": "https://www.facebook.com"
        }

        for key in sites:
            if key in query.lower():
                self.speak(f"Opening {key}")
                webbrowser.open(sites[key])
                return

    # ---------------- TIME ----------------

    def get_time(self):
        current_time = datetime.datetime.now().strftime("%H:%M")
        self.speak(f"The time is {current_time}")

    # ---------------- WHATSAPP SUPPORT (FIXED) ----------------

    def extract_phone_number(self, text):
        # take all digits and keep last 10 (India format)
        digits = re.findall(r'\d', text)
        number = "".join(digits)

        if len(number) >= 10:
            return number[-10:]
        return None

    def extract_message(self, text):
        text = text.lower()

        keywords = [
            "message",
            "that",
            "saying",
            "tell him",
            "tell her"
        ]

        for key in keywords:
            if key in text:
                return text.split(key, 1)[1].strip()

        return None

    def send_whatsapp_message(self, query):
        phone = self.extract_phone_number(query)
        message = self.extract_message(query)

        if not phone:
            self.speak("Please provide a valid phone number.")
            return

        if not message:
            self.speak("Please tell me the message to send.")
            return

        now = datetime.datetime.now() + datetime.timedelta(minutes=2)

        self.speak(f"Sending WhatsApp message to {phone}")

        pywhatkit.sendwhatmsg(
            f"+91{phone}",
            message,
            now.hour,
            now.minute,
            wait_time=5,
            tab_close=True
        )

    # ---------------- AI TRIGGER ----------------

    def use_ai(self, query):
        self.speak("Using artificial intelligence.")
        return self.chat(query)
