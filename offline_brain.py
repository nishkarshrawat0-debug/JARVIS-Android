import datetime

def think(msg):
    m = msg.lower().strip()

    if any(x in m for x in ["namaste", "hello", "hi", "नमस्ते"]):
        return "Namaste! Main JARVIS hoon. Bataiye kya madad chahiye?"

    elif any(x in m for x in ["naam", "name", "नाम"]):
        return "Mera naam JARVIS AI hai."

    elif any(x in m for x in ["samay", "time", "समय"]):
        return datetime.datetime.now().strftime("Abhi samay %I:%M %p hai.")

    elif any(x in m for x in ["tarikh", "date", "तारीख"]):
        return datetime.datetime.now().strftime("Aaj %d-%m-%Y hai.")

    elif any(x in m for x in ["bharat ki rajdhani", "capital of india", "भारत की राजधानी"]):
        return "Bharat ki rajdhani New Delhi hai."

    elif any(x in m for x in ["pani ka sutra", "water formula", "पानी का सूत्र"]):
        return "Pani ka chemical formula H2O hai."

    elif any(x in m for x in ["padhai", "study", "पढ़ाई"]):
        return "Chaliye padhai shuru karte hain. Kis subject mein madad chahiye?"

    elif any(x in m for x in ["dhanyawad", "thank you", "धन्यवाद"]):
        return "Aapka swagat hai!"

    else:
        return "Mujhe abhi iska jawab nahi pata. Google Search kar sakte hain."
