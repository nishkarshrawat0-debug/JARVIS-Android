import subprocess
import json

def phone_command(msg):
    msg = msg.lower().strip()

    if "battery" in msg or "बैटरी" in msg:
        try:
            data = json.loads(
                subprocess.check_output(
                    ["termux-battery-status"], text=True
                )
            )
            return "Aapke phone ki battery " + str(data["percentage"]) + " percent hai."
        except Exception:
            return "Battery ki jankari nahi mil paayi."

    elif any(x in msg for x in ["wifi", "wi-fi", "वाईफाई", "वाइफाई"]):
        subprocess.Popen([
            "am", "start", "-a",
            "android.settings.WIFI_SETTINGS"
        ])
        return "WiFi settings khol raha hoon."

    elif any(x in msg for x in ["bluetooth", "ब्लूटूथ"]):
        subprocess.Popen([
            "am", "start", "-a",
            "android.settings.BLUETOOTH_SETTINGS"
        ])
        return "Bluetooth settings khol raha hoon."

    elif any(x in msg for x in ["volume", "sound", "आवाज", "वॉल्यूम"]):
        subprocess.Popen([
            "am", "start", "-a",
            "android.settings.SOUND_SETTINGS"
        ])
        return "Sound settings khol raha hoon."
    elif "youtube" in msg:
        subprocess.Popen(["am", "start", "-a", "android.intent.action.VIEW", "-d", "https://www.youtube.com"])
        return "YouTube khol raha hoon."

    elif "chrome" in msg:
        subprocess.Popen(["am", "start", "-a", "android.intent.action.VIEW", "-d", "https://www.google.com"])
        return "Chrome ya default browser khol raha hoon."

    elif "camera" in msg or "कैमरा" in msg:
        subprocess.Popen(["am", "start", "-a", "android.media.action.IMAGE_CAPTURE"])
        return "Camera khol raha hoon."

    elif "calculator" in msg or "कैलकुलेटर" in msg:
        subprocess.Popen(["am", "start", "-a", "android.intent.action.CALCULATOR"])
        return "Calculator khol raha hoon."
    elif "ghar phone" in msg or "ghar call" in msg or "घर फोन" in msg or "घर कॉल" in msg:
        subprocess.Popen([
            "am", "start",
            "-a", "android.intent.action.DIAL"
        ])
        return "Ghar par call karne ke liye dialer khol raha hoon."

    return None
