import tkinter as tk
from tkinter import ttk
import tkinter.font as font
import threading
import speech_recognition as sr
from Main import VoiceAssistant


class VoiceAssistantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("VoiceCare AI – AI Voice Assistant")
        self.root.geometry("560x700")
        self.root.resizable(False, False)

        ttk.Style().theme_use("clam")

        default_font = font.nametofont("TkDefaultFont")
        default_font.configure(size=11)

        self.assistant = VoiceAssistant()
        self.accessibility_enabled = False

        self.setup_ui()



    def setup_ui(self):
        ttk.Label(
            self.root,
            text="VoiceCare AI – AI Voice Assistant",
            font=("Helvetica", 16, "bold")
        ).pack(pady=10)

        ttk.Label(
            self.root,
            text="An accessibility-focused AI assistant",
            font=("Helvetica", 10),
            foreground="gray"
        ).pack()

        ttk.Separator(self.root).pack(fill=tk.X, pady=10)

        self.chat_box = tk.Text(
            self.root,
            height=20,
            width=62,
            wrap=tk.WORD,
            bg="#1E1E1E",
            fg="white",
            insertbackground="white",
            font=("Helvetica", 11)
        )
        self.chat_box.pack(padx=10)
        self.chat_box.insert(tk.END, "VoiceCare AI: Hello! How can I help you today?\n\n")

        self.input_box = ttk.Entry(
            self.root,
            width=48,
            font=("Helvetica", 12),
            justify="center"
        )
        self.input_box.pack(pady=12)

        btn_frame = ttk.Frame(self.root)
        btn_frame.pack()

        ttk.Button(btn_frame, text="Send", command=self.process_text).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_frame, text="🎤 Speak", command=self.start_voice_input).pack(side=tk.LEFT, padx=6)

        self.status_label = ttk.Label(
            self.root,
            text="Status: Idle",
            font=("Helvetica", 9),
            foreground="gray"
        )
        self.status_label.pack(pady=5)

        self.create_quick_buttons()

        ttk.Button(
            self.root,
            text="Accessibility Mode",
            command=self.toggle_accessibility
        ).pack(pady=5)

        ttk.Button(
            self.root,
            text="Save Conversation",
            command=self.save_conversation
        ).pack(pady=5)

        ttk.Label(
            self.root,
            text="Project by Aryan | CBSE AI (843)",
            font=("Helvetica", 9),
            foreground="gray"
        ).pack(side=tk.BOTTOM, pady=12)


    def create_quick_buttons(self):
        frame = ttk.Frame(self.root)
        frame.pack(pady=8)

        commands = [
            "Tell me a joke",
            "What is the time?",
            "Open YouTube"
        ]

        for cmd in commands:
            ttk.Button(
                frame,
                text=cmd,
                command=lambda c=cmd: self.use_quick_command(c)
            ).pack(side=tk.LEFT, padx=5)

    def use_quick_command(self, command):
        self.input_box.delete(0, tk.END)
        self.input_box.insert(0, command)
        self.process_text()

    def update_chat(self, message):
        self.chat_box.insert(tk.END, message)
        self.chat_box.see(tk.END)

    def type_effect(self, text):
        for char in text:
            self.chat_box.insert(tk.END, char)
            self.chat_box.see(tk.END)
            self.chat_box.update()
            self.chat_box.after(20)

    def process_text(self):
        query = self.input_box.get().strip()
        if not query:
            return

        self.input_box.delete(0, tk.END)
        self.update_chat(f"User: {query}\n")
        self.handle_query(query)

    def handle_query(self, query):
        q = query.lower()

        self.status_label.config(text="Status: Processing...")

        if any(site in q for site in ["youtube", "google", "wikipedia", "instagram", "facebook"]):
            self.assistant.open_website(query)

        elif "time" in q:
            self.assistant.get_time()

        elif "joke" in q:
            response = self.assistant.tell_joke()
            self.chat_box.insert(tk.END, "VoiceCare AI: ")
            self.type_effect(response + "\n\n")

        elif "whatsapp" in q:
            self.assistant.send_whatsapp_message(query)

        elif "artificial intelligence" in q:
            self.assistant.use_ai(query)

        elif q in ["exit", "stop", "close"]:
            self.update_chat("VoiceCare AI: Goodbye! 👋\n")
            self.root.after(1000, self.root.destroy)

        else:
            response = self.assistant.chat(query)
            self.chat_box.insert(tk.END, "VoiceCare AI: ")
            self.type_effect(response + "\n\n")

        self.status_label.config(text="Status: Idle")



    def start_voice_input(self):
        threading.Thread(target=self.listen_voice, daemon=True).start()

    def listen_voice(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            try:
                self.status_label.config(text="Status: Listening...")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source)

                query = recognizer.recognize_google(audio, language="en-IN")

                self.root.after(0, lambda: self.input_box.insert(0, query))
                self.root.after(0, lambda: self.process_text())

            except sr.UnknownValueError:
                self.update_chat("VoiceCare AI: Sorry, I couldn't understand.\n\n")

            except sr.RequestError:
                self.update_chat("VoiceCare AI: Voice service unavailable.\n\n")

            finally:
                self.status_label.config(text="Status: Idle")

 

    def toggle_accessibility(self):
        if not self.accessibility_enabled:
            self.chat_box.config(font=("Helvetica", 14))
            self.input_box.config(font=("Helvetica", 14))
            self.accessibility_enabled = True
        else:
            self.chat_box.config(font=("Helvetica", 11))
            self.input_box.config(font=("Helvetica", 12))
            self.accessibility_enabled = False

  

    def save_conversation(self):
        with open("ablevoice_conversation.txt", "w", encoding="utf-8") as file:
            file.write(self.chat_box.get("1.0", tk.END))
        self.update_chat("VoiceCare AI: Conversation saved successfully.\n\n")



if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceAssistantGUI(root)
    root.mainloop()
