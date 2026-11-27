import datetime

def study_command(msg):
    msg = msg.lower().strip()

    if any(x in msg for x in ["study", "padhai", "padhaai", "पढ़ाई"]):
        return "Chaliye padhai shuru karte hain. Aaj kis subject ko padhna hai?"

    elif any(x in msg for x in ["timetable", "time table", "समय सारणी"]):
        return "Aapka study time 3 baje se 6 baje tak hai. Phir 6:30 se 8 baje tak revision kar sakte hain."

    elif any(x in msg for x in ["math", "गणित"]):
        return "Math ki kitab kholo. Aaj ka topic bataiye, main madad karunga."

    elif any(x in msg for x in ["science", "विज्ञान"]):
        return "Science mein kis chapter ki madad chahiye?"

    elif any(x in msg for x in ["hindi", "हिंदी"]):
        return "Hindi mein kis path ya topic ki madad chahiye?"

    elif any(x in msg for x in ["quiz", "test", "टेस्ट"]):
        return "Chaliye ek quiz shuru karte hain. Kis subject ka test dena hai?"

    elif "ramchandra shukla" in msg or "रामचंद्र शुक्ल" in msg:
        return "आचार्य रामचंद्र शुक्ल का जन्म 4 अक्टूबर 1884 को उत्तर प्रदेश के बस्ती जिले में हुआ था। वे हिंदी के प्रसिद्ध आलोचक और निबंधकार थे। उनकी प्रमुख रचनाएँ हिंदी साहित्य का इतिहास और चिंतामणि हैं। उनका निधन 2 फरवरी 1941 को हुआ।"

    elif "jaishankar prasad" in msg or "जयशंकर प्रसाद" in msg:
        return "जयशंकर प्रसाद का जन्म 30 जनवरी 1889 को वाराणसी में हुआ था। वे छायावाद के प्रमुख स्तंभ, कवि, कहानीकार और नाटककार थे। उनकी प्रमुख रचनाएँ कामायनी, आँसू और स्कंदगुप्त हैं। उनका निधन 15 नवंबर 1937 को हुआ।"

    elif "rajendra prasad" in msg or "राजेंद्र प्रसाद" in msg:
        return "डॉ. राजेंद्र प्रसाद का जन्म 3 दिसंबर 1884 को बिहार के जीरादेई में हुआ था। वे स्वतंत्र भारत के प्रथम राष्ट्रपति और प्रसिद्ध लेखक थे। उनकी प्रमुख रचनाएँ आत्मकथा और इंडिया डिवाइडेड हैं। उनका निधन 28 फरवरी 1963 को हुआ।"

    elif "padumlal" in msg or "पदुमलाल" in msg or "पुन्नालाल बख्शी" in msg:
        return "पदुमलाल पुन्नालाल बख्शी का जन्म 27 मई 1894 को छत्तीसगढ़ के खैरागढ़ में हुआ था। वे हिंदी के प्रसिद्ध निबंधकार और साहित्यकार थे। उनकी प्रमुख रचनाओं में झलमला और अतीत स्मृति शामिल हैं। उनका निधन 28 दिसंबर 1971 को हुआ।"

    return None
