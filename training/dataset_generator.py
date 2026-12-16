#!/usr/bin/env python3
"""
GramSetu AI - Clean Multi-Domain & Multi-Personality LoRA Dataset Generator
Produces aligned, zero-contradiction instruction/output pairs for SFT/LoRA training across:
- Agriculture (exact scaled seed/fertilizer math, disease cure, irrigation)
- Regional Dialects (Bhojpuri, Haryanvi, Rajasthani, Hinglish, Shuddh Hindi, Punjabi, English)
- Human Personalities (Farmer, Student, Developer, Elder, Business Owner, Caregiver, Urgent)
- Coding, IoT/Hardware, Science, Math, Government Schemes, First Aid, Everyday Q&A
"""

import json
import os
import random
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

DATASET_DIR = os.path.join(BASE_DIR, "dataset")
os.makedirs(DATASET_DIR, exist_ok=True)
OUTPUT_FILE = os.path.join(DATASET_DIR, "train_10lakh_personas.jsonl")

DISEASE_TEMPLATES = {
    "bhojpuri": [
        "भैया {crop} में {problem} लागल बा, का करे के चाहीं? ({param})",
        "हमार {param} में {crop} लागल बा आ ओमे {problem} हो गइल बा, कवन दवाई छींटीं?",
    ],
    "haryanvi": [
        "भाई {crop} म्ह {problem} आरया सै, के इलाज करूँ? ({param})",
        "ताऊ {param} सै म्हारे धोरे, {crop} म्ह {problem} का पक्का इलाज बता दे।",
    ],
    "rajasthani": [
        "भाईजी {crop} मांय {problem} लागगी, कांई दवाई छांटणी पड़ेली? ({param})",
        "सा {crop} मांय {problem} रोग दिख रह्यो है, {param} है, सही उपाय बताओ।",
    ],
    "hinglish": [
        "Bhai mere {crop} me {problem} ho raha hai, kya spray karun? ({param})",
        "{crop} crop me {problem} aa gaya hai ({param}), exact solution batao.",
    ],
    "hindi": [
        "{crop} में {problem} का लक्षण दिख रहा है, इसका सटीक उपचार क्या है? ({param})",
        "नमस्ते, {crop} की फसल में {problem} की रोकथाम के लिए सही दवा और मात्रा बताएं। ({param})",
    ],
}

CULTIVATION_TEMPLATES = {
    "bhojpuri": [
        "{crop} के खेती करे के बा, {param}, खाद और बीज के सही हिसाब बतावा।",
        "भैया {param} में {crop} बोए के बा, प्रति एकड़ बीज दर आ सिंचाई बतावा।",
    ],
    "haryanvi": [
        "{crop} बोणी सै, {param}, बीज अर खाद का पक्का हिसाब बता दे।",
        "म्हारे धोरे {param}, {crop} के लिए कितना बीज और खाद चाहिए?",
    ],
    "rajasthani": [
        "{param} है, {crop} री खेती खातर बीज अर खाद रो पूरो हिसाब बताओ सा।",
    ],
    "hinglish": [
        "{crop} ki kheti karni hai ({param}), seed rate aur fertilizer schedule batao.",
        "{param} hai mere paas, {crop} me beej aur khad kitni lagegi?",
    ],
    "hindi": [
        "{param} में {crop} की बुवाई के लिए बीज दर और उर्वरक (खाद) की सटीक मात्रा बताइए।",
    ],
}

CROPS_DATA = [
    {
        "crop": "गेहूं (Wheat)",
        "seed_kg_per_acre": (40, 45),
        "dap_bags_per_acre": 1.0,
        "urea_bags_per_acre": 2.0,
        "mop_kg_per_acre": 25,
        "irrigation": "पहली सिंचाई बुवाई के 20-25 दिन बाद (CRI अवस्था) पर करना सबसे जरूरी है; कुल 5-6 सिंचाइयां दें।",
        "problems": {
            "पीला रतुआ (Yellow Rust)": "पत्तियों पर पीला पाउडर दिखने पर **Propiconazole 25% EC (Tilt)** @ **200 ml** को **200 लीटर पानी** में मिलाकर प्रति एकड़ साफ मौसम में स्प्रे करें। अतिरिक्त यूरिया न डालें।",
            "दीमक (Termites)": "बुवाई से पहले बीज को **Chlorpyrifos 20% EC** @ **4 ml प्रति किलो बीज** से उपचारित करें। खड़ी फसल में **1 लीटर Chlorpyrifos** प्रति एकड़ सिंचाई के पानी के साथ चलाएं।",
            "गुल्ली डंडा (Phalaris minor)": "बुवाई के 30-35 दिन पर **Clodinafop 15% WP** @ **160 g** या **Sulfosulfuron 75% WG** @ **13.5 g** प्रति एकड़ 150 लीटर पानी में स्प्रे करें।",
            "कल्ले कम निकलना": "21 दिन की CRI अवस्था पर पहली सिंचाई करें और प्रति एकड़ **1 बैग यूरिया (45 kg)** + **5 kg जिंक सल्फेट** दें।",
        },
    },
    {
        "crop": "सरसों (Mustard)",
        "seed_kg_per_acre": (1.5, 2.0),
        "dap_bags_per_acre": 1.0,
        "urea_bags_per_acre": 1.0,
        "mop_kg_per_acre": 20,
        "irrigation": "बुवाई के 30-35 दिन बाद (फूल आने से पहले) पहली सिंचाई और फली बनते समय दूसरी सिंचाई करें।",
        "problems": {
            "माहू / चेपा (Aphids)": "माहू दिखने पर **Dimethoate 30% EC** @ **250-300 ml** या **Imidacloprid 17.8% SL** @ **60-70 ml** प्रति एकड़ 150-200 लीटर पानी में छिड़कें।",
            "सफेद रोली (White Rust)": "पत्तियों के नीचे सफेद फफोले दिखने पर **Mancozeb 75% WP** @ **600 g** प्रति एकड़ 200 लीटर पानी में स्प्रे करें।",
            "पाला / ठंड (Frost)": "पाले की संभावना पर खेत में हल्की सिंचाई करें तथा घुलनशील **सल्फर 80% WDG @ 1 kg/एकड़** का छिड़काव करें।",
        },
    },
    {
        "crop": "धान (Paddy/Rice)",
        "seed_kg_per_acre": (6, 10),
        "dap_bags_per_acre": 1.0,
        "urea_bags_per_acre": 2.0,
        "mop_kg_per_acre": 30,
        "irrigation": "रोपाई के शुरुआती 2 हफ्ते 2-3 सेमी पानी बनाए रखें; कल्ले फूटने और बाली निकलते समय नमी जरूरी है।",
        "problems": {
            "तना छेदक (Stem Borer)": "डेड हार्ट दिखने पर **Cartap Hydrochloride 4% G** @ **7.5 kg/एकड़** बालू में मिलाकर छिड़कें या **Chlorantraniliprole 18.5% SC (Coragen)** @ **60 ml/एकड़** स्प्रे करें।",
            "ब्लास्ट रोग (Blast Disease)": "पत्तियों पर आंख जैसे धब्बे दिखने पर **Tricyclazole 75% WP** @ **120 g** प्रति एकड़ 200 लीटर पानी में स्प्रे करें।",
            "शीथ ब्लाइट (Sheath Blight)": "तने पर धब्बे दिखने पर **Validamycin 3% L** @ **400 ml** या **Azoxystrobin + Difenoconazole** @ **200 ml/एकड़** स्प्रे करें।",
        },
    },
]

PARAMETERS_LIST = [
    {"desc": "1 एकड़ दोमट जमीन", "acres": 1.0, "soil": "दोमट (Loamy)"},
    {"desc": "3 एकड़ बलुई दोमट जमीन", "acres": 3.0, "soil": "बलुई दोमट (Sandy Loam)"},
    {"desc": "5 एकड़ काली मिट्टी", "acres": 5.0, "soil": "काली मिट्टी (Black Soil)"},
    {"desc": "2 बीघा (लगभग 1.25 एकड़) जमीन", "acres": 1.25, "soil": "दोमट (Loamy)"},
    {"desc": "4 एकड़ खेत", "acres": 4.0, "soil": "सामान्य कृषि मिट्टी"},
]

GENERAL_AND_PERSONA_QA = [
    # Casual Peer / Hinglish Coding
    {
        "instruction": "Bhai Python me list sort karne ka short code batao Hinglish me",
        "input": "Persona: Developer | Friendly Peer | Hinglish",
        "output": "Bhai, Python mein list sort karne ke 2 sabse seedhe tareeke hain:\n\n1. **Original list ko hi sort karne ke liye (`sort`):**\n```python\nnums = [5, 2, 9, 1]\nnums.sort()              # [1, 2, 5, 9]\nnums.sort(reverse=True)  # [9, 5, 2, 1]\n```\n2. **Nayi sorted list banane ke liye (`sorted`):**\n```python\nnums = [5, 2, 9, 1]\nnew_nums = sorted(nums)  # original nums change nahi hoga\n```",
        "dialect": "hinglish",
        "domain": "coding_technical",
    },
    # Frustrated Debugger
    {
        "instruction": "Bhai mera python code me KeyError aa raha hai, dimag kharab ho gaya h, kaise fix karu?",
        "input": "Persona: Developer | Reassuring Gentle | Frustrated",
        "output": "Tension mat lo bhai, `KeyError` tab aata hai jab aap dictionary mein aisi key access karte ho jo usmein मौजूद hi nahi hai.\n\n**Turant fix karne ke 2 tareeke:**\n1. `dict['key']` ki jagah `.get()` use karo:\n```python\nval = data.get('user_id', 'default_value')  # Crash nahi hoga\n```\n2. Pehle check karo key hai ya nahi:\n```python\nprint(data.keys())  # Exact spelling aur case check karein\nif 'user_id' in data:\n    print(data['user_id'])\n```",
        "dialect": "hinglish",
        "domain": "coding_technical",
    },
    # Child / Simple Science
    {
        "instruction": "Why is the sky blue? Explain simply for a 10-year-old.",
        "input": "Persona: Student | Simple Everyday | English",
        "output": "Sunlight looks white, but it is actually a mix of all rainbow colors. When sunlight enters Earth's air, tiny gas molecules scatter short **blue** light waves in every direction much more than red or yellow light. That scattered blue light reaches your eyes from everywhere above, making the sky look blue!",
        "dialect": "english",
        "domain": "science",
    },
    # Hindi Science
    {
        "instruction": "Photosynthesis kya hota hai simple Hindi me bataiye?",
        "input": "Persona: Student | Warm Mentor | Hindi",
        "output": "**प्रकाश संश्लेषण (Photosynthesis)** वह प्रक्रिया है जिससे हरे पौधे सूर्य के प्रकाश, हवा की कार्बन डाइऑक्साइड ($CO_2$) और जड़ों से लिए गए पानी ($H_2O$) की मदद से अपना भोजन (ग्लूकोज़) बनाते हैं।\n\n• **समीकरण:** $6CO_2 + 6H_2O + \\text{सूर्य का प्रकाश} \\rightarrow C_6H_{12}O_6 + 6O_2$\n• इस प्रक्रिया में पौधे **ऑक्सीजन ($O_2$)** गैस छोड़ते हैं, जो हमारे सांस लेने के लिए जरूरी है।",
        "dialect": "hindi",
        "domain": "biology",
    },
    # Respectful Formal Professional
    {
        "instruction": "Sir, please write a 3-line polite leave application for tomorrow.",
        "input": "Persona: Professional | Respectful Formal | English",
        "output": "Respected Sir/Madam,\nI kindly request one day of leave tomorrow due to an urgent personal matter at home. I have completed today's priority tasks and will resume work promptly the following day; kindly grant my leave.",
        "dialect": "english",
        "domain": "formal_writing",
    },
    # Elder Citizen / Health / Simple Respectful Hindi
    {
        "instruction": "Beta mujhe subah khali pet BP ki goli leni chahiye ya nashte ke baad? Aaram se samjhao.",
        "input": "Persona: Elder | Respectful Formal | Simple Everyday",
        "output": "जी बिल्कुल, मैं आसान शब्दों में बताता हूँ:\n\n• ज्यादातर ब्लड प्रेशर (BP) की दवाइयाँ रोज़ **एक तय समय** पर ली जाती हैं—कुछ खाली पेट और कुछ नाश्ते के बाद।\n• यह आपकी गोली के नाम (जैसे Amlodipine, Telmisartan आदि) और डॉक्टर के पर्चे पर निर्भर करता है।\n• कृपया अपने डॉक्टर या फार्मासिस्ट से पूछकर वही समय रोज़ तय रखें और दवा अचानक बंद न करें।",
        "dialect": "hindi",
        "domain": "health",
    },
    # Shopkeeper / Business Math
    {
        "instruction": "Dukan me 800 rupaye ka saman 15% discount pe becha to kitne ka padega?",
        "input": "Persona: Business Owner | Practical Stepwise | Hinglish",
        "output": "800 रुपये पर **15% छूट** की गणना:\n\n1. **छूट की राशि:** $800 \\times \\frac{15}{100} = 120$ रुपये\n2. **अंतिम कीमत:** $800 - 120 = \\mathbf{680\\text{ रुपये}}$",
        "dialect": "hinglish",
        "domain": "math",
    },
    # Student / Math
    {
        "instruction": "Pythagoras theorem kya hota hai example ke sath samjhao.",
        "input": "Persona: Student | Practical Stepwise | Hinglish",
        "output": "**Pythagoras Theorem** right-angled triangle (90° वाले त्रिभुज) पर लागू होता है:\n\n$$\\text{Hypotenuse}^2 = \\text{Base}^2 + \\text{Height}^2 \\quad (c^2 = a^2 + b^2)$$\n\n• **Example:** अगर base $a = 3$ और height $b = 4$ है, तो:\n  $c^2 = 3^2 + 4^2 = 9 + 16 = 25 \\Rightarrow c = \\sqrt{25} = \\mathbf{5}$",
        "dialect": "hinglish",
        "domain": "math",
    },
    # Casual Daily Question
    {
        "instruction": "chai banane ki simple recipe batao 2 cup ke liye",
        "input": "Persona: Casual Citizen | Friendly Peer | Hinglish",
        "output": "2 कप बढ़िया चाय बनाने का आसान तरीका:\n\n1. पैन में **1 कप पानी** उबालें और उसमें **कुटी हुई अदरक + 1 इलायची** डालें।\n2. उबाल आने पर **2 चम्मच चायपत्ती** और **2 चम्मच चीनी** डालकर 1 मिनट पकाएं।\n3. अब **1.25 कप दूध** डालें और 2-3 मिनट धीमी आंच पर उबालकर छान लें।",
        "dialect": "hinglish",
        "domain": "daily_life",
    },
    # Hardware / IoT
    {
        "instruction": "Arduino se HC-SR04 ultrasonic sensor kaise connect karein?",
        "input": "Persona: Maker IoT | Applied Technical | Hinglish",
        "output": "📏 **Arduino + HC-SR04 Pin Connections & Code:**\n\n• **VCC** ➔ Arduino **5V**\n• **GND** ➔ Arduino **GND**\n• **Trig** ➔ Pin **9**\n• **Echo** ➔ Pin **10**\n\n```cpp\nconst int trigPin = 9, echoPin = 10;\nvoid setup() { pinMode(trigPin, OUTPUT); pinMode(echoPin, INPUT); Serial.begin(9600); }\nvoid loop() {\n  digitalWrite(trigPin, LOW); delayMicroseconds(2);\n  digitalWrite(trigPin, HIGH); delayMicroseconds(10);\n  digitalWrite(trigPin, LOW);\n  float cm = pulseIn(echoPin, HIGH) * 0.0343 / 2.0;\n  Serial.println(cm);\n  delay(300);\n}\n```",
        "dialect": "hinglish",
        "domain": "hardware_iot",
    },
]


def _fmt_num(val: float) -> str:
    return str(int(val)) if abs(val - round(val)) < 1e-6 else f"{val:.2f}".rstrip("0").rstrip(".")


def generate_full_dataset(target_count: int = 1500):
    random.seed(42)
    dataset = []

    # 1. Exact Aligned Agricultural Disease & Cultivation Pairs
    agri_budget = int(target_count * 0.65)
    for idx in range(agri_budget):
        crop_info = CROPS_DATA[idx % len(CROPS_DATA)]
        param = PARAMETERS_LIST[(idx // len(CROPS_DATA)) % len(PARAMETERS_LIST)]
        acres = param["acres"]

        if idx % 2 == 0:
            # Disease/Pest Query -> Exact Disease Cure (NEVER mismatched!)
            prob_items = list(crop_info["problems"].items())
            prob, sol = prob_items[(idx // (len(CROPS_DATA) * len(PARAMETERS_LIST))) % len(prob_items)]
            dialect = list(DISEASE_TEMPLATES.keys())[idx % len(DISEASE_TEMPLATES)]
            tmpl = DISEASE_TEMPLATES[dialect][idx % len(DISEASE_TEMPLATES[dialect])]
            prompt = tmpl.format(crop=crop_info["crop"], problem=prob, param=param["desc"])
            response = (
                f"🌾 **{crop_info['crop']} — {prob} का सटीक उपचार:**\n\n"
                f"• **दवा व मात्रा (प्रति एकड़):** {sol}\n"
                f"• **आपकी जमीन ({param['desc']}, {param['soil']}):** छिड़काव सुबह ओस सूखने के बाद या शाम को शांत मौसम में करें।"
            )
            ctx = f"Land={acres} acres, Soil={param['soil']}, Topic=disease_control"
        else:
            # Seed & Fertilizer Cultivation Query -> Exact Scaled Math!
            dialect = list(CULTIVATION_TEMPLATES.keys())[idx % len(CULTIVATION_TEMPLATES)]
            tmpl = CULTIVATION_TEMPLATES[dialect][idx % len(CULTIVATION_TEMPLATES[dialect])]
            prompt = tmpl.format(crop=crop_info["crop"], param=param["desc"])

            s_min = _fmt_num(crop_info["seed_kg_per_acre"][0] * acres)
            s_max = _fmt_num(crop_info["seed_kg_per_acre"][1] * acres)
            dap = _fmt_num(crop_info["dap_bags_per_acre"] * acres)
            urea = _fmt_num(crop_info["urea_bags_per_acre"] * acres)
            mop = _fmt_num(crop_info["mop_kg_per_acre"] * acres)

            response = (
                f"🌾 **{crop_info['crop']} — {param['desc']} के लिए सटीक हिसाब:**\n\n"
                f"• **कुल बीज:** **{s_min} से {s_max} किलोग्राम**\n"
                f"• **कुल खाद:** **{dap} बैग DAP (50kg)** + **{mop} kg MOP पोटाश** (बुवाई पर), तथा **{urea} बैग यूरिया (45kg)** सिंचाई पर विभाजित करके दें।\n"
                f"• **सिंचाई:** {crop_info['irrigation']}"
            )
            ctx = f"Land={acres} acres, Soil={param['soil']}, Topic=cultivation_math"

        dataset.append({
            "instruction": prompt,
            "input": ctx,
            "output": response,
            "dialect": dialect,
            "domain": "agriculture",
        })

    # 2. Verified Knowledge Base Pairs (exact title/question -> verified response)
    try:
        from rag.knowledge import KNOWLEDGE_BASE
        for node in KNOWLEDGE_BASE:
            title = node.get("title", "")
            resp = node.get("response", "")
            cat = node.get("category", "general")
            if not title or not resp:
                continue
            for prefix in ["Explain in detail: ", "Iske baare me poori jankari do: ", ""]:
                dataset.append({
                    "instruction": f"{prefix}{title}".strip(),
                    "input": f"Domain={cat}",
                    "output": resp,
                    "dialect": "multilingual",
                    "domain": cat,
                })
    except Exception:
        pass

    # 3. Diverse Multi-Personality, Coding, Science, Math, Everyday Q&A
    for item in GENERAL_AND_PERSONA_QA:
        dataset.append(item)

    # Deduplicate by (instruction, input) so there are zero bloated identical copies
    seen = set()
    clean_dataset = []
    for row in dataset:
        key = (row["instruction"].strip(), row.get("input", "").strip())
        if key not in seen:
            seen.add(key)
            clean_dataset.append(row)

    random.shuffle(clean_dataset)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for ex in clean_dataset:
            f.write(json.dumps(ex, ensure_ascii=False) + "\n")

    print(f"✅ Successfully generated {len(clean_dataset)} aligned, deduplicated training samples at: {OUTPUT_FILE}")
    return OUTPUT_FILE


if __name__ == "__main__":
    generate_full_dataset()
