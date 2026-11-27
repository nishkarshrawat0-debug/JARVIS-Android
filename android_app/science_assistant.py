
def science_command(msg):
    msg = msg.lower().strip()

    if any(x in msg for x in ["science", "विज्ञान", "vigyan"]):
        return "कक्षा 10 विज्ञान में आपका स्वागत है। भौतिक विज्ञान, रसायन विज्ञान या जीव विज्ञान में क्या पढ़ना है?"

    elif "प्रकाश" in msg or "prakash" in msg or "light" in msg:
        return "प्रकाश के परावर्तन का नियम: आपतन कोण, परावर्तन कोण के बराबर होता है। दर्पण सूत्र: 1/f = 1/v + 1/u।"

    elif "विद्युत" in msg or "vidyut" in msg or "electricity" in msg:
        return "ओम का नियम: V बराबर I गुणा R। विद्युत शक्ति P बराबर V गुणा I। प्रतिरोध की इकाई ओम है।"

    elif "रासायनिक" in msg or "chemical" in msg:
        return "रासायनिक अभिक्रिया में नए पदार्थ बनते हैं। मुख्य प्रकार हैं: संयोजन, वियोजन, विस्थापन और द्विविस्थापन अभिक्रिया।"

    elif "अम्ल" in msg or "acid" in msg:
        return "अम्ल नीले लिटमस को लाल कर देते हैं। इनका pH मान 7 से कम होता है।"

    elif "क्षार" in msg or "base" in msg:
        return "क्षार लाल लिटमस को नीला कर देते हैं। इनका pH मान 7 से अधिक होता है।"

    elif "प्रकाश संश्लेषण" in msg or "photosynthesis" in msg:
        return "हरे पौधे सूर्य के प्रकाश और क्लोरोफिल की मदद से कार्बन डाइऑक्साइड और पानी से भोजन बनाते हैं। इसे प्रकाश संश्लेषण कहते हैं।"

    elif "श्वसन" in msg or "respiration" in msg:
        return "श्वसन वह प्रक्रिया है जिसमें भोजन से ऊर्जा प्राप्त होती है।"

    elif "मानव हृदय" in msg or "heart" in msg:
        return "मानव हृदय में चार कक्ष होते हैं: दो आलिंद और दो निलय।"

    elif "सूत्र" in msg or "formula" in msg:
        return "किस विज्ञान अध्याय का सूत्र चाहिए? प्रकाश, विद्युत या कोई दूसरा अध्याय?"

    return None
