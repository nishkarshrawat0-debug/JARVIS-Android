import re
from kivy.clock import Clock
from kivy.utils import platform

IS_ANDROID = platform == "android"
_tts = None
_tts_ready = False
_recognizer = None
_keep = {}

ERRORS = {
    1: "Network timeout", 2: "Network error", 3: "Audio error",
    4: "Server error", 5: "Client error", 6: "Kuch sunai nahi diya",
    7: "Samajh nahi aaya, dobara bolein", 8: "Recognizer busy",
    9: "Microphone permission nahi hai", 12: "Language supported nahi",
    13: "Language data available nahi",
}


def has_hindi(text):
    return re.search(r"[\u0900-\u097F]", text) is not None


def _later(fn, *args):
    Clock.schedule_once(lambda dt: fn(*args), 0)


if IS_ANDROID:
    from jnius import autoclass, PythonJavaClass, java_method
    from android.permissions import request_permissions, check_permission, Permission
    from android.runnable import run_on_ui_thread

    PythonActivity = autoclass("org.kivy.android.PythonActivity")
    Locale = autoclass("java.util.Locale")
    TextToSpeech = autoclass("android.speech.tts.TextToSpeech")
    SpeechRecognizer = autoclass("android.speech.SpeechRecognizer")
    RecognizerIntent = autoclass("android.speech.RecognizerIntent")
    Intent = autoclass("android.content.Intent")

    class _InitListener(PythonJavaClass):
        __javainterfaces__ = ["android/speech/tts/TextToSpeech$OnInitListener"]
        __javacontext__ = "app"

        def __init__(self, cb):
            super().__init__()
            self.cb = cb

        @java_method("(I)V")
        def onInit(self, status):
            _later(self.cb, status == 0)

    class _RecListener(PythonJavaClass):
        __javainterfaces__ = ["android/speech/RecognitionListener"]
        __javacontext__ = "app"

        def __init__(self, on_text, on_error, on_partial):
            super().__init__()
            self.on_text = on_text
            self.on_error = on_error
            self.on_partial = on_partial

        @staticmethod
        def _first(bundle):
            lst = bundle.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
            if lst is not None and lst.size() > 0:
                return str(lst.get(0))
            return ""

        @java_method("(Landroid/os/Bundle;)V")
        def onReadyForSpeech(self, params):
            pass

        @java_method("()V")
        def onBeginningOfSpeech(self):
            pass

        @java_method("(F)V")
        def onRmsChanged(self, rms):
            pass

        @java_method("([B)V")
        def onBufferReceived(self, buf):
            pass

        @java_method("()V")
        def onEndOfSpeech(self):
            pass

        @java_method("(I)V")
        def onError(self, code):
            _later(self.on_error, ERRORS.get(code, "Voice error " + str(code)))

        @java_method("(Landroid/os/Bundle;)V")
        def onResults(self, bundle):
            text = self._first(bundle)
            if text:
                _later(self.on_text, text)
            else:
                _later(self.on_error, "Kuch sunai nahi diya")

        @java_method("(Landroid/os/Bundle;)V")
        def onPartialResults(self, bundle):
            text = self._first(bundle)
            if text and self.on_partial:
                _later(self.on_partial, text)

        @java_method("(ILandroid/os/Bundle;)V")
        def onEvent(self, event, bundle):
            pass

    @run_on_ui_thread
    def _start(on_text, on_error, on_partial, lang):
        global _recognizer
        try:
            activity = PythonActivity.mActivity
            if not SpeechRecognizer.isRecognitionAvailable(activity):
                _later(on_error, "Is phone par speech recognition available nahi hai")
                return
            if _recognizer is not None:
                _recognizer.destroy()
            _keep["rec"] = _RecListener(on_text, on_error, on_partial)
            _recognizer = SpeechRecognizer.createSpeechRecognizer(activity)
            _recognizer.setRecognitionListener(_keep["rec"])
            intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
            intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,
                            RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE, lang)
            intent.putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, True)
            _recognizer.startListening(intent)
        except Exception as e:
            _later(on_error, "Voice start error: " + str(e))


def init_tts(on_status=None):
    global _tts
    if not IS_ANDROID or _tts is not None:
        return

    def done(ok):
        global _tts_ready
        _tts_ready = ok
        if on_status:
            on_status("Voice ready" if ok else "Text-to-speech start nahi hua")

    try:
        _keep["init"] = _InitListener(done)
        _tts = TextToSpeech(PythonActivity.mActivity, _keep["init"])
    except Exception as e:
        if on_status:
            on_status("TTS error: " + str(e))


def speak(text):
    if not (IS_ANDROID and _tts_ready and text):
        return False
    try:
        loc = Locale("hi", "IN") if has_hindi(text) else Locale("en", "IN")
        if _tts.setLanguage(loc) < 0:
            _tts.setLanguage(Locale.ENGLISH)
        _tts.speak(text, TextToSpeech.QUEUE_FLUSH, None, "jarvis")
        return True
    except Exception:
        return False


def stop_speaking():
    if IS_ANDROID and _tts is not None:
        try:
            _tts.stop()
        except Exception:
            pass


def listen(on_text, on_error, on_partial=None, lang="hi-IN"):
    if not IS_ANDROID:
        _later(on_error, "Voice sirf Android app ke andar chalta hai")
        return
    stop_speaking()

    def after_perm(perms, grants):
        if grants and all(grants):
            _start(on_text, on_error, on_partial, lang)
        else:
            _later(on_error, "Microphone permission nahi mili")

    if check_permission(Permission.RECORD_AUDIO):
        _start(on_text, on_error, on_partial, lang)
    else:
        request_permissions([Permission.RECORD_AUDIO], after_perm)
