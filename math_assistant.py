
def math_command(msg):
    msg = msg.lower().strip()

    if any(x in msg for x in ["गणित", "ganit", "math", "mathematics"]):
        return "कक्षा 10 गणित में आपका स्वागत है। किस अध्याय की मदद चाहिए?"

    elif "त्रिकोणमिति" in msg or "trigonometry" in msg:
        return """त्रिकोणमिति के मुख्य सूत्र:
sin theta = लंब / कर्ण
cos theta = आधार / कर्ण
tan theta = लंब / आधार
cosec theta = कर्ण / लंब
sec theta = कर्ण / आधार
cot theta = आधार / लंब
tan theta = sin theta / cos theta"""

    elif "द्विघात" in msg or "quadratic" in msg:
        return """द्विघात समीकरण:
ax² + bx + c = 0
मूलों का सूत्र:
x = (-b ± √(b² - 4ac)) / 2a
विविक्तकर D = b² - 4ac"""

    elif "बहुपद" in msg or "polynomial" in msg:
        return "शून्यकों का योग = -b/a और गुणनफल = c/a।"

    elif "समांतर श्रेणी" in msg or "ap" in msg:
        return "nवाँ पद = a + (n-1)d। पहले n पदों का योग = n/2 [2a + (n-1)d]।"

    elif "सांख्यिकी" in msg or "statistics" in msg:
        return "माध्य = सभी प्रेक्षणों का योग / प्रेक्षणों की संख्या।"

    elif "क्षेत्रमिति" in msg or "surface area" in msg:
        return "बेलन का आयतन = πr²h। शंकु का आयतन = πr²h/3। गोले का आयतन = 4πr³/3।"

    elif "सूत्र" in msg or "formula" in msg:
        return "किस अध्याय के सूत्र चाहिए? त्रिकोणमिति, द्विघात समीकरण, बहुपद या सांख्यिकी?"

    return None

