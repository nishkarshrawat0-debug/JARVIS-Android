import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

from jarvis import reply, init_storage, save_history
import android_voice as voice

FONTS = [
    "/system/fonts/NotoSansDevanagari-Regular.ttf",
    "/system/fonts/NotoSansDevanagari-Regular.otf",
    "/system/fonts/NotoSansDevanagariUI-Regular.ttf",
    "/system/fonts/Lohit-Devanagari.ttf",
]


def find_font():
    for p in FONTS:
        if os.path.exists(p):
            return p
    return None


class JarvisApp(App):
    def build(self):
        self.title = "JARVIS AI"
        Window.clearcolor = (0.04, 0.06, 0.12, 1)
        self.lang = "hi-IN"
        font = find_font()
        fk = {"font_name": font} if font else {}

        note = ""
        try:
            init_storage(self.user_data_dir)
        except Exception as e:
            note = "\n(Memory load error: " + str(e) + ")"

        root = BoxLayout(orientation="vertical", padding=15, spacing=12)
        root.add_widget(Label(
            text="[b]J.A.R.V.I.S AI[/b]\nYour Personal Assistant",
            markup=True, font_size=26, size_hint_y=0.15, **fk))

        self.output = Label(
            text="Namaste! Main JARVIS hoon.\nAap kya jaanna chahte hain?" + note,
            font_size=18, halign="left", valign="top", size_hint_y=0.5, **fk)
        self.output.bind(size=lambda o, v: setattr(o, "text_size", v))
        root.add_widget(self.output)

        self.status = Label(text="", font_size=14, size_hint_y=0.06,
                            color=(0.6, 0.8, 1, 1), **fk)
        root.add_widget(self.status)

        self.input = TextInput(
            hint_text="Yahan apna message likhein...",
            multiline=False, size_hint_y=0.11, font_size=18, **fk)
        self.input.bind(on_text_validate=lambda i: self.send())
        root.add_widget(self.input)

        row = BoxLayout(orientation="horizontal", size_hint_y=0.12, spacing=8)
        send = Button(text="SEND", font_size=18, size_hint_x=0.4,
                      background_color=(0.05, 0.4, 0.8, 1))
        send.bind(on_press=lambda i: self.send())
        self.mic = Button(text="MIC", font_size=18, size_hint_x=0.35,
                          background_color=(0.1, 0.6, 0.3, 1))
        self.mic.bind(on_press=lambda i: self.start_mic())
        self.langbtn = Button(text="HI", font_size=18, size_hint_x=0.25)
        self.langbtn.bind(on_press=lambda i: self.toggle_lang())
        row.add_widget(send)
        row.add_widget(self.mic)
        row.add_widget(self.langbtn)
        root.add_widget(row)
        return root

    def on_start(self):
        voice.init_tts(lambda msg: setattr(self.status, "text", msg))

    def toggle_lang(self):
        self.lang = "en-IN" if self.lang == "hi-IN" else "hi-IN"
        self.langbtn.text = "HI" if self.lang == "hi-IN" else "EN"

    def start_mic(self):
        self.status.text = "Sun raha hoon... boliye"
        voice.listen(self.on_heard, self.on_voice_error,
                     on_partial=lambda t: setattr(self.status, "text", t),
                     lang=self.lang)

    def on_heard(self, text):
        self.status.text = ""
        self.input.text = text
        self.process(text)

    def on_voice_error(self, message):
        self.status.text = message

    def send(self):
        msg = self.input.text.strip()
        if msg:
            self.process(msg)

    def process(self, msg):
        try:
            answer = reply(msg)
        except Exception as e:
            answer = "Error: " + str(e)
        if not answer:
            answer = "Mujhe abhi iska jawab nahi pata."
        try:
            save_history(msg, answer)
        except Exception:
            pass
        self.output.text = "You: " + msg + "\n\nJARVIS: " + answer
        self.input.text = ""
        voice.speak(answer)


if __name__ == "__main__":
    JarvisApp().run()
