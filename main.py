from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from datetime import datetime

class JarvisApp(App):
    def build(self):
        self.title = "JARVIS AI"
        Window.clearcolor = (0.04, 0.06, 0.12, 1)

        root = BoxLayout(orientation="vertical", padding=15, spacing=12)

        title = Label(
            text="[b]J.A.R.V.I.S AI[/b]\nYour Personal Assistant",
            markup=True, font_size=26, size_hint_y=0.2
        )
        root.add_widget(title)

        self.output = Label(
            text="Namaste! Main JARVIS hoon.\nAap kya jaanna chahte hain?",
            font_size=18, halign="left", valign="top",
            size_hint_y=0.6
        )
        self.output.bind(size=lambda obj, val: setattr(obj, "text_size", val))
        root.add_widget(self.output)

        self.input = TextInput(
            hint_text="Yahan apna message likhein...",
            multiline=False, size_hint_y=0.12, font_size=18
        )
        root.add_widget(self.input)

        send = Button(
            text="SEND", size_hint_y=0.12,
            font_size=18, background_color=(0.05, 0.4, 0.8, 1)
        )
        send.bind(on_press=self.reply)
        root.add_widget(send)

        return root

    def reply(self, instance):
        msg = self.input.text.lower().strip()
        if not msg:
            return

        if "namaste" in msg or "hello" in msg or "नमस्ते" in msg:
            answer = "Namaste! Main JARVIS hoon. Bataiye kya madad chahiye?"
        elif "naam" in msg or "name" in msg:
            answer = "Mera naam JARVIS AI hai."
        elif "time" in msg or "समय" in msg:
            answer = datetime.now().strftime("Abhi %I:%M %p hai.")
        elif "date" in msg or "तारीख" in msg:
            answer = datetime.now().strftime("Aaj %d-%m-%Y hai.")
        elif "पढ़ाई" in msg or "study" in msg or "padhai" in msg:
            answer = "Chaliye padhai shuru karte hain!"
        elif "पानी" in msg or "water" in msg:
            answer = "Pani ka chemical formula H2O hai."
        else:
            answer = "Mujhe abhi iska jawab nahi pata."

        self.output.text = "You: " + msg + "\n\nJARVIS: " + answer
        self.input.text = ""

JarvisApp().run()
