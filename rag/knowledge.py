"""
GramSetu AI - Comprehensive Multidisciplinary Knowledge & Offline RAG Engine
Auto-trained & synced via rag/train_ingest.py
"""

import re

KNOWLEDGE_BASE = [
    {
        "id": "agri_wheat_cultivation",
        "category": "agriculture",
        "title": "Complete Step-by-Step Wheat Cultivation Guide (\u0917\u0947\u0939\u0942\u0902 \u0915\u0940 \u0916\u0947\u0924\u0940)",
        "keywords": ["wheat", "gehu", "gehun", "cultivation", "farming", "sowing", "kheti", "bona", "seed rate", "beej", "गेहूं की खेती", "बीज दर", "खाद", "सिंचाई", "wheat cultivation"],
        "summary": "Wheat sowing Nov 1-20, seed rate 40-45 kg/acre, 1 bag DAP + 2 bags Urea/acre, 6 critical irrigations.",
        "response": "🌾 **Wheat Cultivation & Scientific Package of Practices (गेहूं की उन्नत खेती):**\n\n1. **बुवाई का समय (Sowing Window):**\n   • **समय पर बुवाई (Optimal):** 1 से 20 नवंबर (सर्वोत्तम तापमान 20-22°C)।\n   • **पछेती बुवाई (Late):** 25 नवंबर से 25 दिसंबर (20% अधिक बीज दर)।\n   • **उन्नत किस्में:** HD-2967, DBW-187 (Karan Vandana), DBW-222, PBW-550, WH-1105।\n\n2. **बीज दर व बीजोपचार (Seed Rate & Treatment):**\n   • **सामान्य बीज दर:** **40 से 45 किलोग्राम प्रति एकड़** (पछेती में 50-55 kg/acre)।\n   • **बीजोपचार (Fungicide Treatment):** Carboxin + Thiram (Vitavax Power) @ 2.5g प्रति किलो बीज या Trichoderma viride @ 5g/kg।\n\n3. **उर्वरक प्रबंधन (Fertilizer Schedule per Acre):**\n   • **Basal (बुवाई के समय):** 1 बैग DAP (50kg) + 1 बैग MOP पोटाश (25-30kg) + 10kg जिंक सल्फेट (33%)।\n   • **प्रथम टॉप ड्रेसिंग (21 दिन - CRI स्टेज):** 1 बैग यूरिया (45kg) पहली सिंचाई के बाद।\n   • **द्वितीय टॉप ड्रेसिंग (45 दिन - कल्ले फूटते समय):** 1 बैग यूरिया (45kg)।\n\n4. **सिंचाई के 6 मुख्य चरण (Critical Irrigation Stages):**\n   • **1. CRI स्टेज (Crown Root Initiation - मुकुट जड़ अवस्था):** बुवाई के 20-25 दिन बाद (सर्वाधिक महत्वपूर्ण)।\n   • **2. कल्ले फूटते समय (Tillering):** 40-45 दिन।\n   • **3. गाभा अवस्था (Jointing/Late Booting):** 65-70 दिन।\n   • **4. फूल आने पर (Flowering):** 90-95 दिन।\n   • **5. दूधिया अवस्था (Milking):** 105-110 दिन।\n   • **6. दाना पकते समय (Dough Stage):** 120-125 दिन।"
    },
    {
        "id": "agri_wheat_yellow_rust",
        "category": "agriculture",
        "title": "Wheat Yellow Rust Disease Control (\u0917\u0947\u0939\u0942\u0902 \u092e\u0947\u0902 \u092a\u0940\u0932\u093e \u0930\u0924\u0941\u0906 \u0930\u094b\u0915\u0925\u093e\u092e)",
        "keywords": ["yellow rust", "peela ratua", "rust", "fungus", "haldi rog", "wheat disease", "propiconazole", "tilt", "पीला रतुआ", "गेहूं", "हल्दी रोग"],
        "summary": "Yellow powder on leaves. Spray Propiconazole 25% EC (Tilt) @ 200ml in 200L water per acre.",
        "response": "🌾 **Wheat Yellow Rust / Peela Ratua Cure (पीला रतुआ रोकथाम):**\n\n1. **पहचान व लक्षण (Symptoms):**\n   • पत्तियों पर पीले रंग की हल्दी जैसी समानांतर धारियां बन जाती हैं।\n   • उंगलियों से छूने पर पीला पाउडर उंगलियों पर चिपक जाता है। ठंडे और नम मौसम में यह तेजी से फैलता है।\n\n2. **प्रमाणित रासायनिक उपचार (Scientific Fungicide Spray):**\n   • **प्रोपिकोनाज़ोल 25% EC (Propiconazole - Tilt / Bumper / Result):** **200 मिली प्रति एकड़** को 200 लीटर पानी में मिलाकर साफ मौसम में छिड़काव करें।\n   • यदि प्रकोप बहुत गंभीर हो तो 15 दिन बाद **टेबुकोनाज़ोल 25.9% EC (Tebuconazole - Folicur)** @ 200 मिली प्रति एकड़ का दूसरा स्प्रे करें।\n\n3. **महत्वपूर्ण सावधानियां:**\n   • रोगग्रस्त खेत में अतिरिक्त यूरिया का छिड़काव बिल्कुल न करें (नाइट्रोजन फंगस को बढ़ावा देता है)।\n   • स्प्रे हमेशा सुबह ओस सूखने के बाद दोपहर की खिली धूप में करें।"
    },
    {
        "id": "agri_paddy_cultivation",
        "category": "agriculture",
        "title": "Paddy/Rice Cultivation & Transplanting Guide (\u0927\u093e\u0928 \u0915\u0940 \u0916\u0947\u0924\u0940)",
        "keywords": ["paddy", "rice", "dhan", "chawal", "transplanting", "nursery", "dhan ki kheti", "धान", "चावल", "रोपाई"],
        "summary": "Nursery May 20-June 20, seed rate 5-6 kg/acre hybrid, 1 bag DAP + 1 bag Potash + 2 bags Urea.",
        "response": "🌾 **Paddy/Rice Cultivation Guide (धान की वैज्ञानिक खेती):**\n\n1. **बीज दर (Seed Rate per Acre):**\n   • **Hybrid धान (हाइब्रिड):** **5 से 6 किलोग्राम** प्रति एकड़।\n   • **बासमती व देसी किस्में:** 10 से 12 किलोग्राम प्रति एकड़।\n\n2. **नर्सरी व रोपाई (Nursery & Transplanting):**\n   • **नर्सरी बुवाई समय:** 20 मई से 20 जून।\n   • **रोपाई (Transplanting):** 20-25 दिन पुरानी पौध की रोपाई करें (2-3 पौधे प्रति थान, 20x15 सेमी दूरी पर)।\n\n3. **उर्वरक प्रबंधन (Fertilizer per Acre):**\n   • **रोपाई से पहले (लेव लगाते समय):** 1 बैग DAP (50kg) + 30kg MOP पोटाश + 10kg जिंक सल्फेट (33%)।\n   • **यूरिया (कुल 75-80kg):** 3 भागों में दें - रोपाई के 7 दिन, 21 दिन और 42 दिन पर।\n\n4. **खरपतवार नियंत्रण (Weed Management):**\n   • रोपाई के 2-3 दिन के भीतर खड़े पानी में **Pretilachlor 50% EC @ 500 मिली प्रति एकड़** का छिड़काव करें।"
    },
    {
        "id": "agri_mustard_cultivation",
        "category": "agriculture",
        "title": "Mustard Cultivation & Sulphur Dosage Guide (\u0938\u0930\u0938\u094b\u0902 \u0915\u0940 \u0916\u0947\u0924\u0940)",
        "keywords": ["mustard", "sarson", "oilseed", "sarson seed rate", "beej", "sulphur", "सरसों", "सरसो", "माहू", "चेपा"],
        "summary": "Sowing Oct 1-25, seed rate 1.5-2 kg/acre, 10kg Sulphur mandatory for oil content.",
        "response": "🌼 **Mustard Cultivation Guide (सरसों की उन्नत खेती):**\n\n1. **बुवाई समय:** 1 से 25 अक्टूबर (सर्वोत्तम तापमान 25-28°C)।\n2. **बीज दर (Seed Rate):** **1.5 से 2.0 किलोग्राम प्रति एकड़** (कतार से कतार दूरी 30-45 सेमी, पौधे से पौधा 10-12 सेमी)।\n3. **उर्वरक प्रबंधन (Fertilizers per Acre):**\n   • 1 बैग SSP (सिंगल सुपर फॉस्फेट 50kg) + 35kg यूरिया + **10kg बेंटोनाइट सल्फर 90%** (तेल की मात्रा 40%+ करने हेतु अनिवार्य)।\n4. **माहू / एफिड (Aphid/Chepa) कीट रोकथाम:**\n   • फूल आने के बाद माहू दिखने पर **Dimethoate 30% EC (Rogor) @ 250ml** या **Thiamethoxam 25% WG @ 80g** प्रति एकड़ 150 लीटर पानी में मिलाकर स्प्रे करें।"
    },
    {
        "id": "agri_cotton_pest_control",
        "category": "agriculture",
        "title": "Cotton Pink Bollworm & Whitefly Management (\u0915\u092a\u093e\u0938 \u092e\u0947\u0902 \u0917\u0941\u0932\u093e\u092c\u0940 \u0938\u0941\u0902\u0921\u0940 \u0935 \u0938\u092b\u0947\u0926 \u092e\u0915\u094d\u0916\u0940)",
        "keywords": ["cotton", "kapas", "pink bollworm", "gulabi sundi", "whitefly", "safed makkhi", "कपास", "सुंडी"],
        "summary": "Pheromone traps for pink bollworm. Spray Emamectin Benzoate 5% SG @ 100g/acre for bollworm, Diafenthiuron 50% WP for whitefly.",
        "response": "🌿 **Cotton Pest & Disease Management (कपास कीट नियंत्रण):**\n\n1. **गुलाबी सुंडी (Pink Bollworm):**\n   • प्रति एकड़ 5-8 फेरोमोन ट्रैप (Pheromone Traps) लगाएं।\n   • प्रकोप होने पर **Emamectin Benzoate 5% SG @ 100 ग्राम प्रति एकड़** या **Profenofos 50% EC @ 400 मिली** स्प्रे करें।\n2. **सफेद मक्खी (Whitefly):**\n   • **Diafenthiuron 50% WP (Pegasus) @ 250 ग्राम** या **Pyriproxyfen 10% EC @ 400 मिली** प्रति 200 लीटर पानी में छिड़कें।\n3. **सावधानी:** एक ही कीटनाशक का बार-बार छिड़काव न करें, दवाएं बदल-बदल कर स्प्रे करें।"
    },
    {
        "id": "agri_soil_npk_ph",
        "category": "agriculture",
        "title": "Soil Health, pH Testing & NPK Management (\u092e\u093f\u091f\u094d\u091f\u0940 \u091c\u093e\u0902\u091a \u0935 NPK \u092a\u094d\u0930\u092c\u0902\u0927\u0928)",
        "keywords": ["soil", "mitti", "npk", "ph", "soil testing", "acidic soil", "alkaline soil", "gypsum", "chuna", "मिट्टी"],
        "summary": "Ideal soil pH is 6.5-7.5. Use Gypsum for alkaline soil (pH > 8.5) and Agricultural Lime for acidic soil (pH < 6.0).",
        "response": "🌱 **Soil Health & pH Management Guide (मिट्टी सुधार व NPK संतुलन):**\n\n1. **आदर्श मिट्टी pH मान:** **6.5 से 7.5** (पौधों द्वारा 16 पोषक तत्वों के अवशोषण के लिए सर्वोत्तम)।\n\n2. **pH सुधार के वैज्ञानिक उपाय:**\n   • **क्षारीय / कल्लर मिट्टी (Alkaline pH > 8.5):** **जिप्सम (Gypsum)** 2-3 क्विंटल प्रति एकड़ खेत में समान रूप से बिखेर कर जुताई करें और पानी भरें।\n   • **अम्लीय मिट्टी (Acidic pH < 6.0):** **कृषि चूना (Agricultural Lime)** 1-2 क्विंटल प्रति एकड़ डालें।\n\n3. **NPK आदर्श अनुपात:**\n   • अनाज वाली फसलें (गेहूं, धान, मक्का): **4:2:1** (नाइट्रोजन : फॉस्फोरस : पोटाश)।\n   • दलहनी फसलें (चना, मूंग, उड़द): **1:2:1** (दलहन की जड़ें हवा से नाइट्रोजन स्वयं बनाती हैं)।\n   • तिलहनी फसलें (सरसों, सोयाबीन): **3:2:1 + सल्फर 10kg/acre** अनिवार्य।"
    },
    {
        "id": "tech_arduino_flame_relay",
        "category": "tech_hardware",
        "title": "Arduino Flame Sensor & Relay Module Circuit Interfacing",
        "keywords": ["arduino", "flame sensor", "relay", "fire alarm", "relay module", "fire detection", "arduino code"],
        "summary": "Flame sensor digital out connected to Pin 2, Relay input to Pin 8. Active LOW relay activates on fire detection.",
        "response": "⚡ **Arduino Flame Sensor with Relay Interfacing Guide:**\n\n1. **पिन कनेक्शन (Circuit Wiring):**\n   • **Flame Sensor:** VCC ➔ Arduino 5V, GND ➔ GND, D0 (Digital Out) ➔ Arduino Pin 2.\n   • **Relay Module:** VCC ➔ Arduino 5V, GND ➔ GND, IN1 ➔ Arduino Pin 8.\n\n2. **Arduino C++ Production Code:**\n```cpp\nconst int flamePin = 2;  // Digital output of Flame Sensor\nconst int relayPin = 8;  // Relay Control Pin\n\nvoid setup() {\n  pinMode(flamePin, INPUT);\n  pinMode(relayPin, OUTPUT);\n  digitalWrite(relayPin, HIGH); // Relay OFF (Active LOW relay)\n  Serial.begin(9600);\n  Serial.println(\"System Initialized: Flame Sensor Armed.\");\n}\n\nvoid loop() {\n  int fireDetected = digitalRead(flamePin);\n  \n  if (fireDetected == LOW) { // Flame sensor outputs LOW on detecting IR fire\n    digitalWrite(relayPin, LOW); // Trigger Relay ON (Water pump / Alarm)\n    Serial.println(\"🚨 DANGER: Fire Detected! Relay Triggered.\");\n  } else {\n    digitalWrite(relayPin, HIGH); // Relay OFF\n  }\n  delay(100);\n}\n```\n3. **Hardware Caution:** 5V Relay modules are usually **Active LOW** (LOW logic turns the switch ON)."
    },
    {
        "id": "tech_esp32_iot_wifi",
        "category": "tech_hardware",
        "title": "ESP32 Wi-Fi Station & Web Server / MQTT Gateway Setup",
        "keywords": ["esp32", "wifi", "arduino code", "wifi connect", "esp32 wifi", "esp32 arduino", "arduino esp32", "iot", "nodemcu", "mqtt", "web server", "esp32 code"],
        "summary": "ESP32 dual-core 240MHz microcontroller with built-in 2.4GHz Wi-Fi and BLE 4.2. Connect via WiFi.h.",
        "response": "📡 **ESP32 Wi-Fi & Web Server Gateway Setup Guide:**\n\n1. **हार्डवेयर स्पेसिफिकेशन:**\n   • Xtensa Dual-Core 32-bit LX6 @ 240 MHz, 520 KB SRAM, 4MB Flash, 3.3V Logic.\n\n2. **Wi-Fi Station Connection Code (Arduino IDE / PlatformIO):**\n```cpp\n#include <WiFi.h>\n\nconst char* ssid = \"Your_WiFi_SSID\";\nconst char* password = \"Your_WiFi_Password\";\n\nvoid setup() {\n  Serial.begin(115200);\n  delay(1000);\n  \n  WiFi.mode(WIFI_STA);\n  WiFi.begin(ssid, password);\n  Serial.print(\"Connecting to Wi-Fi\");\n\n  while (WiFi.status() != WL_CONNECTED) {\n    delay(500);\n    Serial.print(\".\");\n  }\n\n  Serial.println(\"\\n✅ Connected Successfully!\");\n  Serial.print(\"IP Address: \");\n  Serial.println(WiFi.localIP());\n}\n\nvoid loop() {\n  // IoT Sensor Telemetry Loop\n}\n```\n3. **सावधानी:** ESP32 के GPIO पिन्स केवल 3.3V सहन कर सकते हैं। 5V सिग्नल जोड़ने पर लेवल शिफ्टर (Level Shifter) का प्रयोग करें।"
    },
    {
        "id": "tech_soil_moisture_sensor",
        "category": "tech_hardware",
        "title": "Capacitive vs Resistive Soil Moisture Sensor & Auto-Irrigation",
        "keywords": ["soil moisture sensor", "capacitive", "resistive", "drip automation", "irrigation sensor", "मिट्टी नमी सेंसर"],
        "summary": "Capacitive v1.2 is corrosion-free. Reads analog voltage (3.3V-5V) inversely proportional to moisture.",
        "response": "🌾 **Soil Moisture Sensor Interfacing & Auto-Irrigation Automation:**\n\n1. **सेंसर चयन (Capacitive v1.2 vs Resistive):**\n   • **Capacitive v1.2 (सर्वोत्तम):** इसमें कोई खुला धातु नहीं होता, जिससे इलेक्ट्रोलिसिस और जंग (Corrosion) नहीं लगता। सालों-साल चलता है।\n   • **Resistive Sensor:** 2-3 हफ्ते में गीली मिट्टी में करंट से गल जाता है।\n\n2. **कैलिब्रेशन मान (10-bit ADC 0 to 1023):**\n   • सूखी हवा (0% नमी): ~550 से 600 Analog Value.\n   • पानी में डूबा (100% नमी): ~250 से 280 Analog Value.\n\n3. **Arduino ऑटोमेशन कोड लॉजिक:**\n```cpp\nconst int sensorPin = A0;\nconst int pumpRelay = 7;\n\nvoid setup() {\n  pinMode(pumpRelay, OUTPUT);\n  digitalWrite(pumpRelay, HIGH); // Pump OFF\n  Serial.begin(9600);\n}\n\nvoid loop() {\n  int moisture = analogRead(sensorPin);\n  Serial.print(\"Moisture ADC: \");\n  Serial.println(moisture);\n\n  if (moisture > 480) { // Soil is Dry\n    digitalWrite(pumpRelay, LOW); // Turn Pump ON\n    Serial.println(\"Soil Dry: Pump Running...\");\n  } else if (moisture < 320) { // Soil is Adequately Wet\n    digitalWrite(pumpRelay, HIGH); // Turn Pump OFF\n    Serial.println(\"Soil Moist: Pump Stopped.\");\n  }\n  delay(1000);\n}\n```"
    },
    {
        "id": "prog_python_fastapi_sqlite",
        "category": "coding_technical",
        "title": "Python REST API Development with FastAPI & SQLite",
        "keywords": ["python", "fastapi", "sqlite", "rest api", "backend", "endpoint", "pydantic"],
        "summary": "Asynchronous high-performance REST APIs with automatic OpenAPI/Swagger docs using FastAPI and SQLite.",
        "response": "🐍 **Python FastAPI & SQLite Production API Template:**\n\n```python\nfrom fastapi import FastAPI, HTTPException\nfrom pydantic import BaseModel\nimport sqlite3\n\napp = FastAPI(title=\"GramSetu Enterprise API\", version=\"2.0\")\n\nclass AgriRecord(BaseModel):\n    farmer_name: str\n    crop: str\n    acres: float\n\ndef get_db():\n    conn = sqlite3.connect(\"database.db\")\n    conn.row_factory = sqlite3.Row\n    return conn\n\n@app.post(\"/records\")\ndef add_record(record: AgriRecord):\n    conn = get_db()\n    cursor = conn.cursor()\n    cursor.execute(\n        \"INSERT INTO records (farmer_name, crop, acres) VALUES (?, ?, ?)\",\n        (record.farmer_name, record.crop, record.acres)\n    )\n    conn.commit()\n    record_id = cursor.lastrowid\n    conn.close()\n    return {\"status\": \"success\", \"id\": record_id}\n\n@app.get(\"/records\")\ndef list_records():\n    conn = get_db()\n    rows = conn.execute(\"SELECT * FROM records\").fetchall()\n    conn.close()\n    return [dict(r) for r in rows]\n```\n• **Run Server:** `uvicorn main:app --reload --port 8000`\n• **Interactive Docs:** `http://localhost:8000/docs` (Swagger UI)."
    },
    {
        "id": "prog_javascript_fetch_streaming",
        "category": "coding_technical",
        "title": "JavaScript Async/Await & ReadableStream Real-Time Streaming",
        "keywords": ["javascript", "fetch api", "readablestream", "ndjson", "streaming", "async await"],
        "summary": "Consuming NDJSON or token streams using fetch() and response.body.getReader() TextDecoder.",
        "response": "⚡ **JavaScript Real-Time Chunked Stream Consumer:**\n\n```javascript\nasync function streamAgentResponse(prompt) {\n  const response = await fetch('/api/chat', {\n    method: 'POST',\n    headers: { 'Content-Type': 'application/json' },\n    body: JSON.stringify({ prompt })\n  });\n\n  const reader = response.body.getReader();\n  const decoder = new TextDecoder('utf-8');\n  let buffer = '';\n\n  while (true) {\n    const { done, value } = await reader.read();\n    if (done) break;\n    buffer += decoder.decode(value, { stream: true });\n    const lines = buffer.split('\\n');\n    buffer = lines.pop(); // Retain incomplete chunk\n\n    for (const line of lines) {\n      if (!line.trim()) continue;\n      const packet = JSON.parse(line);\n      if (packet.type === 'token') {\n        document.getElementById('output').innerText += packet.token;\n      }\n    }\n  }\n}\n```"
    },
    {
        "id": "bio_photosynthesis_cycles",
        "category": "biology",
        "title": "Photosynthesis: Light Reaction, Calvin Cycle & C3/C4/CAM Pathways",
        "keywords": ["photosynthesis", "calvin cycle", "c3", "c4", "cam", "chlorophyll", "rubisco", "light reaction", "biology"],
        "summary": "6CO2 + 6H2O + Light -> C6H12O6 + 6O2. C3 (Wheat/Rice), C4 (Maize/Sugarcane via PEP Carboxylase), CAM (Cactus/Pineapple).",
        "response": "🔬 **Photosynthesis & Biochemical Carbon Fixation Pathways:**\n\n1. **Master Chemical Equation:**\n   $$6CO_2 + 6H_2O + \\text{Photons} \\xrightarrow{\\text{Chlorophyll}} C_6H_{12}O_6 + 6O_2$$\n\n2. **Light-Dependent Reactions (Thylakoid Membrane):**\n   • Photolysis of water ($2H_2O \\to 4H^+ + 4e^- + O_2$).\n   • Generates chemical energy: **ATP** and **NADPH**.\n\n3. **Dark Reaction / Calvin Cycle (Stroma):**\n   • **Enzyme:** **RuBisCO** (Ribulose-1,5-bisphosphate carboxylase-oxygenase).\n   • Converts $CO_2$ into 3-PGA, then reduces to G3P sugars.\n\n4. **Comparative Pathways:**\n   • **C3 Plants (Wheat, Rice, Soybean):** First product is 3-PGA (3 Carbon). Subject to photorespiration under high heat.\n   • **C4 Plants (Maize, Sugarcane):** Krantz anatomy; fixes $CO_2$ via **PEP Carboxylase** into Oxaloacetate (4 Carbon); high water/temp efficiency.\n   • **CAM Plants (Pineapple, Agave):** Stomata open only at night to conserve water in arid zones."
    },
    {
        "id": "bio_nitrogen_cycle_microbes",
        "category": "biology",
        "title": "Biological Nitrogen Cycle & Bio-fertilizer Microorganisms",
        "keywords": ["nitrogen cycle", "rhizobium", "azotobacter", "trichoderma", "biofertilizer", "nitrification", "denitrification"],
        "summary": "Biological nitrogen fixation via Rhizobium (symbiotic) and Azotobacter (free-living). Nitrosomonas -> Nitrobacter.",
        "response": "🌱 **Biological Nitrogen Cycle & Beneficial Microorganisms:**\n\n1. **Nitrogen Fixation Process:**\n   • **Symbiotic Fixation:** **Rhizobium** bacteria form root nodules in leguminous crops (Gram, Moong, Pea) fixing 50-100 kg N/ha.\n   • **Free-Living Fixation:** **Azotobacter** (in non-legumes like Wheat/Maize) and **Azospirillum** (in Grasses/Paddy).\n2. **Nitrification Stages:**\n   • **Step 1:** Ammonia ($NH_3$) $\\to$ Nitrite ($NO_2^-$) via *Nitrosomonas* bacteria.\n   • **Step 2:** Nitrite ($NO_2^-$) $\\to$ Nitrate ($NO_3^-$) via *Nitrobacter* bacteria (Plant usable form).\n3. **Bio-Control Agents:**\n   • **Trichoderma viride / harzianum:** Beneficial fungus protecting against root rot, wilts, and damping off."
    },
    {
        "id": "bio_dna_rna_genetics",
        "category": "biology",
        "title": "Molecular Genetics: DNA Structure, RNA & Central Dogma",
        "keywords": ["dna", "rna", "genetics", "transcription", "translation", "central dogma", "replication", "mutation"],
        "summary": "DNA double helix (Watson-Crick). Central Dogma: DNA -> (Transcription) -> mRNA -> (Translation) -> Protein.",
        "response": "🧬 **Molecular Biology & Genetics (The Central Dogma):**\n\n1. **DNA Structure (Deoxyribonucleic Acid):**\n   • Double helix with antiparallel sugar-phosphate backbone (5' to 3' and 3' to 5').\n   • **Base Pairing (Chargaff's Rules):** Adenine (A) = Thymine (T) [2 Hydrogen bonds]; Guanine (G) $\\equiv$ Cytosine (C) [3 Hydrogen bonds].\n2. **The Central Dogma of Molecular Biology:**\n   $$\\text{DNA} \\xrightarrow{\\text{Replication}} \\text{DNA} \\xrightarrow{\\text{Transcription (RNA Polymerase)}} \\text{mRNA} \\xrightarrow{\\text{Translation (Ribosomes)}} \\text{Functional Protein}$$\n3. **Key Differences (DNA vs RNA):**\n   • DNA contains Deoxyribose sugar + Thymine (T).\n   • RNA contains Ribose sugar + Uracil (U) in place of Thymine."
    },
    {
        "id": "pharma_drug_classifications",
        "category": "pharmaceutical",
        "title": "Major Pharmaceutical Drug Classes & Mechanisms of Action",
        "keywords": ["pharmaceutical", "drug class", "antibiotics", "nsaids", "antipyretic", "antihistamine", "ppi", "paracetamol", "amoxicillin"],
        "summary": "Core drug categories: Antibiotics (Amoxicillin), NSAIDs (Ibuprofen), Antipyretics (Paracetamol), PPIs (Omeprazole), Antihistamines (Cetirizine).",
        "response": "💊 **Essential Pharmaceutical Drug Classifications:**\n\n1. **Antipyretics & Analgesics (बुखार व दर्द निवारक):**\n   • **Paracetamol / Acetaminophen (500mg/650mg):** Inhibits central prostaglandin synthesis; antipyretic & mild analgesic. Safe in therapeutic doses (Max 4g/day for adults).\n2. **NSAIDs (Non-Steroidal Anti-Inflammatory Drugs):**\n   • **Ibuprofen, Diclofenac, Aceclofenac:** Inhibit COX-1 and COX-2 enzymes to reduce swelling & severe pain. *Caution: Avoid in active peptic ulcers or severe kidney disease.*\n3. **Antibiotics (जीवाणुरोधी):**\n   • **Beta-Lactams (Amoxicillin + Clavulanic Acid):** Inhibits bacterial cell wall synthesis.\n   • **Macrolides (Azithromycin):** Inhibits 50S ribosomal protein synthesis. *Take exact prescribed full course to prevent antimicrobial resistance (AMR).*\n4. **Proton Pump Inhibitors (PPIs - एसिडिटी/गैस):**\n   • **Omeprazole, Pantoprazole (40mg), Rabeprazole:** Irreversibly blocks the $H^+/K^+$ ATPase pump in gastric parietal cells. *Best taken 30-60 mins before morning breakfast.*"
    },
    {
        "id": "pharma_pharmacokinetics_adme",
        "category": "pharmaceutical",
        "title": "Pharmacokinetics (ADME) & Drug Half-Life Principles",
        "keywords": ["pharmacokinetics", "adme", "bioavailability", "half-life", "drug metabolism", "cytochrome p450", "renal clearance"],
        "summary": "ADME: Absorption (bioavailability), Distribution (plasma protein binding), Metabolism (Liver CYP450), Excretion (Kidneys).",
        "response": "🔬 **Pharmacokinetics Fundamentals (ADME Principles):**\n\n1. **Absorption (अवशोषण):**\n   • Movement of drug from site of administration into systemic circulation.\n   • **Bioavailability ($F$):** Fraction of unchanged drug reaching systemic circulation (IV = 100%, Oral = variable due to first-pass metabolism).\n2. **Distribution (वितरण):**\n   • Reversible transfer between blood and extravascular tissues. Governed by plasma protein (Albumin) binding and lipid solubility.\n3. **Metabolism / Biotransformation (मेटाबॉलिज्म):**\n   • Primary site: **Liver** via **Cytochrome P450 (CYP450)** enzyme family (Phase I: Oxidation/Reduction; Phase II: Conjugation).\n4. **Excretion / Elimination (उत्सर्जन):**\n   • Primary route: **Renal (Kidneys)** via glomerular filtration and active tubular secretion.\n   • **Half-life ($t_{1/2}$):** Time required for serum drug concentration to decrease by 50%."
    },
    {
        "id": "pharma_cold_chain_storage",
        "category": "pharmaceutical",
        "title": "Pharmaceutical Cold Chain & Medicine Storage Standards",
        "keywords": ["cold chain", "medicine storage", "vaccine storage", "temperature", "2-8 degree", "pharmacy standards"],
        "summary": "Vaccines & biologicals require 2°C to 8°C. Room temperature drugs 15°C to 25°C. Protect from direct sunlight and humidity.",
        "response": "❄️ **Pharmaceutical Storage & Cold Chain Management:**\n\n1. **Cold Storage (2°C to 8°C - Never Freeze):**\n   • Vaccines (TT, Rabies, Hepatitis, Polio, COVID-19).\n   • Insulin vials/pens, Monoclonal Antibodies, and Tetanus Toxoid.\n2. **Controlled Room Temperature (15°C to 25°C):**\n   • Tablets, capsules, dry syrups, and standard ointments.\n3. **Critical Pharmacy Directives:**\n   • Keep medicines away from direct sunlight, moisture, and high heat.\n   • Once reconstituted, oral antibiotic suspensions (e.g. Amoxicillin dry syrup) must be stored in refrigerator and discarded after 7 days."
    },
    {
        "id": "med_cpr_protocol",
        "category": "medical",
        "title": "Emergency CPR (Cardiopulmonary Resuscitation) Protocol (AHA Guidelines)",
        "keywords": ["cpr", "cardiac arrest", "heart attack", "cpr kaise de", "unconscious", "chest compression", "first aid"],
        "summary": "Check responsiveness, call 108, start high-quality chest compressions: 100-120 bpm, 2 inches deep, 30 compressions : 2 rescue breaths.",
        "response": "🚨 **Cardiopulmonary Resuscitation (CPR) Emergency Life-Saving Protocol:**\n\n1. **Immediate Assessment (C-A-B Steps):**\n   • **Step 1 - Check Safety & Response:** Tap shoulders firmly: *\"Are you okay?\"* Check carotid pulse & normal breathing (max 10 seconds).\n   • **Step 2 - Call Emergency:** Shout for help and dial **108 (Ambulance) / 112** immediately. Ask for an **AED (Defibrillator)**.\n2. **High-Quality Chest Compressions:**\n   • Place heel of one hand in the **center of chest** (lower half of sternum); interlock other hand on top.\n   • **Depth:** Press down **2 to 2.4 inches (5 to 6 cm)** deep.\n   • **Rate:** **100 to 120 compressions per minute** (to the beat of *\"Stayin' Alive\"*).\n   • Allow complete chest recoil between compressions; do not lean on chest.\n3. **Compression to Breath Ratio:**\n   • **30 Chest Compressions : 2 Rescue Breaths** (or continuous Hands-Only CPR if untrained).\n   • Continue without interruption until medical emergency team arrives or patient regains consciousness."
    },
    {
        "id": "med_bleeding_hemorrhage_control",
        "category": "medical",
        "title": "Severe Bleeding & Hemorrhage Control Protocol",
        "keywords": ["bleeding", "khoon", "hemorrhage", "cut", "wound", "direct pressure", "tourniquet"],
        "summary": "Apply firm direct pressure with clean gauze/cloth for 5-10 minutes without lifting. Elevate limb. Use tourniquet only for life-threatening arterial limb bleeding.",
        "response": "🩸 **Severe Bleeding Control & Wound First-Aid:**\n\n1. **Direct Pressure (प्राथमिक उपाय):**\n   • Place clean sterile gauze, cloth, or towel directly over the bleeding wound.\n   • Apply **firm, continuous direct pressure** with both hands for at least **5 to 10 minutes** without lifting to check.\n2. **Elevation:** Elevate the injured limb above heart level if no fracture is suspected.\n3. **Pressure Bandage:** Wrap elastic bandage firmly over dressing (ensure fingers/toes don't turn blue or cold).\n4. **Arterial Bleeding (Pumping Bright Red Blood):**\n   • If direct pressure fails on limbs, apply a commercial **Tourniquet** 2-3 inches above the wound (never over a joint). Note exact application time and rush to trauma center."
    },
    {
        "id": "med_burn_management",
        "category": "medical",
        "title": "Burn Injury Emergency Management & Treatment (\u091c\u0932\u0928\u0947 \u092a\u0930 \u092a\u094d\u0930\u093e\u0925\u092e\u093f\u0915 \u0909\u092a\u091a\u093e\u0930)",
        "keywords": ["burn", "jalna", "scald", "fire burn", "burn first aid", "blisters", "silver sulfadiazine"],
        "summary": "Cool with running tap water for 15-20 mins (NO ice, NO toothpaste). Cover with sterile non-stick dressing. Apply Silver Sulfadiazine cream.",
        "response": "🔥 **Emergency Burn Management Protocol (आग या गर्म तरल से जलने पर):**\n\n1. **तुरंत क्या करें (DOs):**\n   • **Cool Running Water:** जले हुए हिस्से पर तुरंत **15 से 20 मिनट तक सामान्य नल का बहता ठंडा पानी** डालें (दर्द और ऊतक क्षति तुरंत रुकती है)।\n   • अंगूठी, घड़ी, तंग कपड़े सूजन आने से पहले तुरंत उतार लें।\n   • **दवा:** **सिल्वर सल्फाडियाज़ीन (Silver Sulfadiazine 1% / Burnol)** क्रीम धीरे से लगाएं।\n   • साफ, सूखे, नॉन-स्टिक स्टेराइल कपड़े से ढंकें।\n2. **क्या बिल्कुल न करें (DON'Ts):**\n   • ❌ **बर्फ (Ice) कभी न लगाएं** (इससे फ्रॉस्टबाइट और ऊतक नष्ट होते हैं)।\n   • ❌ **टूथपेस्ट, हल्दी, तेल, या गोबर कभी न लगाएं** (गंभीर सेप्सिस/इन्फेक्शन का खतरा)।\n   • ❌ फफोले (Blisters) को कभी न फोड़ें।\n3. **अस्पताल कब ले जाएं:** यदि चेहरा, हाथ, जननांग जले हों या जलने का क्षेत्रफल हथेली से बड़ा हो तो तुरंत डॉक्टर के पास जाएं।"
    },
    {
        "id": "med_clinical_vital_signs",
        "category": "medical",
        "title": "Standard Clinical Vital Signs & Normal Diagnostic Ranges",
        "keywords": ["vital signs", "blood pressure", "bp", "pulse rate", "heart rate", "spo2", "temperature", "normal sugar"],
        "summary": "Normal Vitals: BP 120/80 mmHg, Pulse 60-100 bpm, SpO2 95-100%, Temp 98.6°F (37°C), Fasting Sugar 70-100 mg/dL.",
        "response": "🩺 **Standard Clinical Vital Signs & Normal Adult Diagnostic Ranges:**\n\n1. **Blood Pressure (रक्तचाप):**\n   • **Normal (सामान्य):** **120/80 mmHg** (Systolic < 120 and Diastolic < 80).\n   • **Hypertension Stage 1 (उच्च रक्तचाप):** 130-139 / 80-89 mmHg.\n   • **Hypertensive Crisis (आपातकाल):** > 180 / > 120 mmHg (Seek immediate medical care).\n2. **Heart Rate / Pulse (हृदय गति):** **60 से 100 धड़कन प्रति मिनट (bpm)** (Resting state).\n3. **Oxygen Saturation ($SpO_2$):** **95% से 100%** (यदि < 92% हो तो मेडिकल ऑक्सीजन सपोर्ट की आवश्यकता होती है)।\n4. **Body Temperature (शरीर का तापमान):** **97.8°F से 99.0°F (36.5°C से 37.2°C)**. बुखार $\\ge$ 100.4°F (38.0°C).\n5. **Blood Glucose (रक्त शर्करा):**\n   • **Fasting (खाली पेट):** **70 से 99 mg/dL**.\n   • **Post-Prandial (खाना खाने के 2 घंटे बाद):** **< 140 mg/dL**."
    },
    {
        "id": "scheme_pm_kisan",
        "category": "government_scheme",
        "title": "PM-Kisan Samman Nidhi Yojana Complete Details (\u092a\u0940\u090f\u092e-\u0915\u093f\u0938\u093e\u0928 \u0938\u092e\u094d\u092e\u093e\u0928 \u0928\u093f\u0927\u093f)",
        "keywords": ["pm kisan", "pm-kisan", "samman nidhi", "6000", "kist", "e-kyc", "पीएम किसान", "सम्मान निधि", "6000 रुपये"],
        "summary": "₹6,000 per year in 3 installments of ₹2,000 directly to bank accounts. Landholding farmers eligible. Mandatory e-KYC and Aadhaar seeding.",
        "response": "🏛️ **PM-Kisan Samman Nidhi Yojana (पीएम-किसान संपूर्ण मार्गदर्शिका):**\n\n1. **योजना का लाभ (Benefits):**\n   • सभी पात्र किसान परिवारों को प्रति वर्ष **₹6,000 की आर्थिक सहायता**।\n   • यह राशि **₹2,000 की तीन समान किस्तों** में सीधे बैंक खाते (DBT) में भेजी जाती है।\n\n2. **पात्रता व आवश्यक दस्तावेज (Eligibility & Documents):**\n   • अपने नाम पर खेती योग्य जमीन (खतौनी / Land Records)।\n   • आधार कार्ड, आधार से लिंक बैंक खाता (Aadhaar Seeding / NPCI Map)।\n   • आधार से लिंक सक्रिय मोबाइल नंबर।\n\n3. **तीन अनिवार्य कार्य (Mandatory Requirements for Installment):**\n   • **1. e-KYC:** pmkisan.gov.in पर जाकर OTP से या CSC केंद्र पर फिंगरप्रिंट से ई-केवाईसी पूर्ण करें।\n   • **2. भूलेख अंकन (Land Seeding):** अपने खतौनी का सत्यापन लेखपाल/कृषि विभाग से कराएं।\n   • **3. बैंक खाता NPCI लिंक:** बैंक शाखा में जाकर DBT इनेबल करवाएं।"
    },
    {
        "id": "scheme_ayushman_bharat",
        "category": "government_scheme",
        "title": "Ayushman Bharat PM-JAY Free Health Treatment (\u0906\u092f\u0941\u0937\u094d\u092e\u093e\u0928 \u092d\u093e\u0930\u0924 \u092f\u094b\u091c\u0928\u093e)",
        "keywords": ["ayushman", "pm-jay", "ayushman card", "5 lakh", "free treatment", "आयुष्मान कार्ड", "आयुष्मान भारत", "5 लाख"],
        "summary": "₹5 Lakh free annual health cover per family for secondary and tertiary hospitalization across empanelled hospitals.",
        "response": "🏥 **Ayushman Bharat PM-JAY Scheme (आयुष्मान भारत ₹5 लाख स्वास्थ्य सुरक्षा):**\n\n1. **योजना का लाभ:**\n   • प्रत्येक पात्र परिवार को प्रति वर्ष **₹5,00,000 (पाँच लाख रुपये) तक का मुफ्त इलाज**।\n   • देश के सभी सूचीबद्ध सरकारी व निजी अस्पतालों में कैशलेस भर्ती व सर्जरी की सुविधा।\n\n2. **पात्रता जांच व कार्ड बनवाना:**\n   • पोर्टल **beneficiary.nha.gov.in** पर अपना आधार या राशन कार्ड नंबर डालकर पात्रता जांचें।\n   • अपने नजदीकी CSC केंद्र, सरकारी अस्पताल या आशा कार्यकर्ता के माध्यम से 'आयुष्मान कार्ड' तुरंत बनवा सकते हैं।"
    },
    {
        "id": "first_aid_snake_bite",
        "category": "first_aid",
        "title": "Emergency First Aid for Snake Bite (\u0938\u093e\u0902\u092a \u0915\u093e\u091f\u0928\u0947 \u092a\u0930 \u0906\u092a\u093e\u0924\u0915\u093e\u0932\u0940\u0928 \u0909\u092a\u091a\u093e\u0930)",
        "keywords": ["snake bite", "snake", "saanp", "katna", "poison", "anti snake venom", "asv", "सांप", "साँप", "काटना", "डसना", "जहर"],
        "summary": "Immediate immobilization, do NOT tie tourniquet or cut wound, rush to nearest civil hospital for Anti-Snake Venom (ASV).",
        "response": "🚨 **Snake Bite Emergency First-Aid Protocol (सांप काटने पर तुरंत क्या करें):**\n\n1. **क्या करें (DOs):**\n   • पीड़ित को शांत रखें और स्थिर बैठाएं/सुलाएं (दौड़ने या चलने न दें)।\n   • काटे गए अंग को हृदय के स्तर से नीचे रखें और स्प्लिंट/पट्टी से स्थिर करें।\n   • अंगूठी, कड़े, जूते तुरंत उतार दें।\n   • **बिना 1 मिनट गंवाए सीधे निकटतम सरकारी/सिविल अस्पताल ले जाएं** जहां **Anti-Snake Venom (ASV)** उपलब्ध हो।\n2. **क्या बिल्कुल न करें (DON'Ts):**\n   • ❌ चीरा (cut) न लगाएं और मुंह से जहर चूसने की कोशिश न करें।\n   • ❌ कसकर टाइट रस्सी/टूर्निकेट न बांधें।\n   • ❌ झाड़-फूंक में समय बर्बाद न करें।\n3. **आपातकालीन नंबर:** **108 (एम्बुलेंस) | 112 (राष्ट्रीय आपातकाल)**"
    },
    {
        "id": "scheme_kisan_credit_card",
        "category": "government_scheme",
        "title": "Kisan Credit Card (KCC) Scheme & Low-Interest Loan (\u0915\u093f\u0938\u093e\u0928 \u0915\u094d\u0930\u0947\u0921\u093f\u091f \u0915\u093e\u0930\u094d\u0921)",
        "keywords": ["kisan credit card", "kcc", "credit card", "kisan card", "kcc loan", "byaj", "crop loan", "fasal loan", "kcc limit"],
        "summary": "KCC provides short term crop loans at effective 4% interest (7% with 3% prompt repayment subvention). Up to 1.6 lakh collateral free, up to 3 lakh total.",
        "response": "🏛️ **Kisan Credit Card (KCC) - किसान क्रेडिट कार्ड योजना:**\n\n1. **ब्याज दर व सब्सिडी (Interest Rate):**\n   • सामान्य ब्याज दर: **7% प्रति वर्ष**।\n   • **समय पर चुकाने पर (Prompt Repayment):** 3% अतिरिक्त छूट ➔ प्रभावी ब्याज दर **मात्र 4%**।\n2. **लोन लिमिट (Loan Limit):**\n   • बिना जमीन बंधक रखे (Collateral-Free): **₹1.60 लाख तक**।\n   • जमीन व फसल के आधार पर: **₹3 लाख तक**।\n3. **आवश्यक दस्तावेज:**\n   • जमीन की खतौनी (LPC/खसरा-खतौनी नकल), आधार कार्ड, पैन कार्ड, और पासपोर्ट फोटो।\n4. **आवेदन कहां करें:**\n   • अपनी नजदीकी बैंक शाखा (SBI, PNB, ग्रामीण बैंक) या CSC केंद्र पर जाकर फॉर्म भरें।"
    },
    {
        "id": "scheme_pm_fasal_bima",
        "category": "government_scheme",
        "title": "PM Fasal Bima Yojana (\u092a\u094d\u0930\u0927\u093e\u0928\u092e\u0902\u0924\u094d\u0930\u0940 \u092b\u0938\u0932 \u092c\u0940\u092e\u093e \u092f\u094b\u091c\u0928\u093e - PMFBY)",
        "keywords": ["fasal bima", "crop insurance", "pmfby", "fasal insurance", "bima yojana", "muavza", "claim", "damage", "fasal kharab"],
        "summary": "1.5% premium for Rabi crops, 2% for Kharif. 72 hours window to claim damages on portal or toll free 14447.",
        "response": "🏛️ **PM Fasal Bima Yojana (PMFBY - फसल बीमा व मुआवजा):**\n\n1. **प्रीमियम दर (किसान अंश):**\n   • **रबी फसल (गेहूं, सरसों):** मात्र **1.5%**।\n   • **खरीफ फसल (धान, कपास):** मात्र **2.0%**।\n   • बागवानी व वाणिज्यिक फसलें: **5.0%** (शेष प्रीमियम सरकार देती है)।\n2. **नुकसान कवरेज:**\n   • ओलावृष्टि, सूखा, बाढ़, बेमौसम बारिश और कटाई के 14 दिन बाद तक का नुकसान।\n3. **क्लेम रिपोर्टिंग (समय सीमा):**\n   • नुकसान होने के **72 घंटे के अंदर** शिकायत दर्ज कराना अनिवार्य है।\n4. **हेल्पलाइन व पोर्टल:**\n   • टोल-फ्री नंबर: **14447** | पोर्टल: `pmfby.gov.in` या 'Crop Insurance' मोबाइल ऐप।"
    },
    {
        "id": "scheme_pm_kusum_solar",
        "category": "government_scheme",
        "title": "PM-KUSUM Solar Pump Subsidy Scheme (\u092a\u0940\u090f\u092e \u0915\u0941\u0938\u0941\u092e \u0938\u094b\u0932\u0930 \u092a\u0902\u092a \u092f\u094b\u091c\u0928\u093e)",
        "keywords": ["pm kusum", "kusum", "solar pump", "solar subsidy", "mnre", "कुसुम योजना", "सोलर पंप", "सोलर सब्सिडी"],
        "summary": "Component-B provides up to 60-90% subsidy on standalone 3HP, 5HP, 7.5HP solar pumps, replacing diesel pumps.",
        "response": "☀️ **PM-KUSUM Solar Pump Subsidy Scheme (पीएम-कुसुम सोलर पंप):**\n\n1. **सब्सिडी संरचना (Subsidy Structure):**\n   • **केंद्र सरकार अनुदान:** 30%।\n   • **राज्य सरकार अनुदान:** 30% से 50% (कई राज्यों में कुल 60% से 80% सब्सिडी)।\n   • **किसान का अंश:** मात्र 10% से 20% लागत किसान को वहन करनी होती है।\n\n2. **पंप क्षमता (Pump Capacities):**\n   • **3 HP Solar Pump:** 1.5 से 3 एकड़ जमीन व 30-50 फीट जलस्तर हेतु।\n   • **5 HP Solar Pump:** 3 से 5 एकड़ जमीन व 50-100 फीट जलस्तर हेतु।\n   • **7.5 HP Solar Pump:** 5 एकड़ से अधिक व 100+ फीट गहराई हेतु।\n\n3. **आवेदन पोर्टल:**\n   • अपने राज्य के कृषि विभाग या नवीन एवं नवीकरणीय ऊर्जा विकास अभिकरण (उदा. UPNEDA / HAREDA / RREC) के आधिकारिक पोर्टल पर ऑनलाइन टोकन बुक करें।"
    },
    {
        "id": "agri_wheat_irrigation_schedule",
        "category": "agriculture",
        "title": "Wheat Irrigation Schedule & Critical Stages (\u0917\u0947\u0939\u0942\u0902 \u092e\u0947\u0902 \u092a\u0939\u0932\u093e \u092a\u093e\u0928\u0940 \u0935 \u0938\u093f\u0902\u091a\u093e\u0908 \u0938\u092e\u092f)",
        "keywords": ["pehla pani", "wheat irrigation", "gehu me pani", "gehu sinchai", "irrigation schedule", "cri stage", "pani kab de", "sinchai kab kare"],
        "summary": "1st irrigation at 20-25 days (CRI stage), 2nd at 40-45 days (Tillering), 3rd at 65-70 days, 4th at 85-90 days, 5th at 105 days.",
        "response": "💧 **गेहूं में सिंचाई का सटीक वैज्ञानिक समय (Wheat Irrigation Schedule):**\n\n1. **पहली सिंचाई (CRI Stage - मुकुट जड़ / ताज अवस्था):**\n   • **बुवाई के 20 से 25 दिन बाद**। यह सबसे महत्वपूर्ण सिंचाई है; इसमें देरी करने पर कल्ले कम फूटते हैं और उपज 20-30% घट जाती है।\n2. **दूसरी सिंचाई (Tillering - कल्ले फूटने पर):**\n   • बुवाई के **40 से 45 दिन बाद** (साथ में 1 बैग यूरिया की टॉप ड्रेसिंग करें)।\n3. **तीसरी सिंचाई (Jointing - गांठ बनते समय):**\n   • बुवाई के **60 से 65 दिन बाद**।\n4. **चौथी सिंचाई (Booting / Flowering - फूल व बाली निकलते समय):**\n   • बुवाई के **80 से 85 दिन बाद**।\n5. **पांचवीं सिंचाई (Milking - दाना दूधिया अवस्था):**\n   • बुवाई के **100 से 105 दिन बाद**।\n   • *सावधानी: तेज हवा चलने पर पानी न लगाएं, अन्यथा फसल गिर (lodging) सकती है।*"
    },
    {
        "id": "agri_dairy_livestock_care",
        "category": "agriculture",
        "title": "Dairy Cattle Care & Milk Production Boost (\u092a\u0936\u0941\u092a\u093e\u0932\u0928 \u0935 \u0926\u0942\u0927 \u092c\u0922\u093c\u093e\u0928\u0947 \u0915\u0947 \u0935\u0948\u091c\u094d\u091e\u093e\u0928\u093f\u0915 \u0909\u092a\u093e\u092f)",
        "keywords": ["pashu", "gay", "bhains", "cow", "buffalo", "doodh", "milk", "doodh badhaye", "pashupalan", "dairy", "thanela", "mastitis", "khurpaka", "fmd"],
        "summary": "Balanced cattle feed 400g/L milk, mineral mixture 50g/day, teat dip post milking to prevent mastitis, routine deworming.",
        "response": "🐄 **दुधारू पशु प्रबंधन व दूध उत्पादन वृद्धि (Scientific Dairy Management):**\n\n1. **संतुलित आहार (Feed Management):**\n   • प्रति लीटर दूध उत्पादन पर **400 ग्राम संतुलित दाना/खली** अतिरिक्त दें।\n   • **मिनरल मिक्सचर (खनिज मिश्रण):** प्रतिदिन **50 ग्राम** चारे में अनिवार्य रूप से मिलाएं।\n   • हरा चारा (बरसीम, जई, नेपियर) + सूखा भूसा 3:1 के अनुपात में दें।\n2. **थनैला रोग (Mastitis) से बचाव:**\n   • दूध निकालने के बाद थनों को **Povidone Iodine (1%) Teat Dip** में डुबोएं।\n   • दूध निकालने के 30-45 मिनट तक पशु को बैठने न दें ताकि थन का छिद्र बंद हो सके।\n3. **कृमिनाशक (Deworming) व टीकाकरण:**\n   • हर 3-4 महीने में पेट के कीड़ों की दवा (Albendazole / Fenbendazole) दें।\n   • FMD (खुरपका-मुंहपका) व HS (गलघोंटू) का नियमित टीका लगवाएं।"
    },
    {
        "id": "medical_fever_first_aid",
        "category": "medical",
        "title": "Fever Emergency First Aid & Management (\u092c\u0941\u0916\u093e\u0930 \u0915\u093e \u092a\u094d\u0930\u093e\u0925\u092e\u093f\u0915 \u0909\u092a\u091a\u093e\u0930)",
        "keywords": ["bukhar", "fever", "tapman", "paracetamol", "bukhar ki dawa", "calpol", "crocin", "high fever", "बुखार", "तापमान", "पैरासिटामोल"],
        "summary": "Paracetamol 500/650mg every 6-8 hrs for adults, cold sponging on forehead with normal water, plenty of ORS/fluids. See doctor if >102°F or >3 days.",
        "response": "🌡️ **बुखार का त्वरित व सुरक्षित प्राथमिक उपचार (Fever Management Protocol):**\n\n1. **सुरक्षित दवा (Adult Dosage):**\n   • **Paracetamol (500mg या 650mg):** भोजन के बाद 6 से 8 घंटे के अंतराल पर (24 घंटे में अधिकतम 3 से 4 ग्राम)।\n   • *चेतावनी: खाली पेट दवा न लें। डॉक्टर की सलाह के बिना एस्पिरिन या एंटीबायोटिक कभी न लें।*\n\n2. **शारीरिक देखभाल व पट्टी (Physical Care):**\n   • **सादे पानी की पट्टी (Sponging):** माथे, गर्दन और बगलों पर सामान्य नल के पानी की भीगी पट्टी रखें (बर्फ का उपयोग कभी न करें)।\n   • रोगी को हल्के सूती कपड़े पहनाएं और कमरे में हवादार पंखा चलाएं।\n\n3. **तरल आहार (Hydration):**\n   • निर्जलीकरण से बचने के लिए ORS का घोल, गुनगुना पानी, नारियल पानी व दाल का पानी खूब पिलाएं।\n\n4. **तुरंत अस्पताल कब जाएं (Red Flags):**\n   • बुखार 102°F (38.9°C) से अधिक हो, मरीज को झटके आएं, अत्यधिक उल्टी या गर्दन में अकड़न हो।"
    },
    {
        "id": "test_organic_vermicompost",
        "category": "agriculture",
        "title": "Vermicompost (Kechua Khad) Preparation Guide",
        "keywords": ["vermicompost", "kechua khad", "kechuye", "organic fertilizer", "gobar khad"],
        "summary": "Step by step vermicompost preparation using Eisenia fetida earthworms in 45-60 days.",
        "response": "🌿 **वर्मीकम्पोस्ट (केंचुआ खाद) बनाने की वैज्ञानिक विधि:**\n1. **केंचुए की प्रजाति:** *Eisenia fetida* (लाल केंचुआ सबसे उपयुक्त)।\n2. **बेड का आकार:** 30 फीट लंबा x 3 फीट चौड़ा x 2 फीट ऊंचा।\n3. **कच्चा माल:** 70% सड़ा हुआ गोबर + 30% सूखी पत्तियां व बायोमास।\n4. **नमी व तापमान:** 30-40% नमी बनाए रखें और सीधी धूप से बचाएं।\n5. **तैयार होने का समय:** 45 से 60 दिन में चायपत्ती जैसी भुरभुरी खाद तैयार हो जाती है।"
    },
    {
        "id": "agri_potato_cultivation",
        "category": "agriculture",
        "title": "Potato Cultivation & Late Blight Control (\u0906\u0932\u0942 \u0915\u0940 \u0916\u0947\u0924\u0940 \u0935 \u092a\u093f\u091b\u0947\u0924\u0940 \u091d\u0941\u0932\u0938\u093e \u0930\u094b\u0917)",
        "keywords": ["potato", "aloo", "late blight", "jhulsa", "mancozeb", "curzate", "आलू", "झुलसा रोग", "आलू की खेती"],
        "summary": "Sowing Oct 15-Nov 5, seed rate 12-15 quintals/acre. Spray Mancozeb 75% WP @ 600g preventive, Cymoxanil+Mancozeb for late blight.",
        "response": "🥔 **Potato Cultivation & Late Blight Management (आलू की खेती व झुलसा नियंत्रण):**\n\n1. **बुवाई व बीज दर (Seed Rate):**\n   • समय: 15 अक्टूबर से 5 नवंबर।\n   • बीज दर: **12 से 15 क्विंटल प्रति एकड़** (30-40 ग्राम वजन के कटे या साबुत कंद)।\n   • किस्में: कुफरी पुखराज, कुफरी ज्योति, कुफरी बहार, कुफरी चिपसोना।\n\n2. **उर्वरक प्रबंधन (प्रति एकड़):**\n   • बुवाई समय: 1.5 बैग DAP (75kg) + 1 बैग MOP पोटाश (50kg) + 1 बैग यूरिया (45kg)।\n   • मिट्टी चढ़ाते समय (Earthing up - 30-35 दिन): 1 बैग यूरिया।\n\n3. **झुलसा रोग (Late Blight / Agethi-Picheti Jhulsa):**\n   • **रोकथाम हेतु (Preventive):** **Mancozeb 75% WP (Indofil M-45)** @ 600 ग्राम प्रति एकड़ 200 लीटर पानी में।\n   • **रोग लगने पर (Curative):** **Cymoxanil 8% + Mancozeb 64% WP (Curzate)** @ 600 ग्राम या **Metalaxyl + Mancozeb (Ridomil Gold)** @ 500 ग्राम प्रति एकड़ स्प्रे करें।"
    },
    {
        "id": "agri_sugarcane_cultivation",
        "category": "agriculture",
        "title": "Sugarcane Planting & Borer Pest Control (\u0917\u0928\u094d\u0928\u0947 \u0915\u0940 \u0916\u0947\u0924\u0940 \u0935 \u0915\u0940\u091f \u0928\u093f\u092f\u0902\u0924\u094d\u0930\u0923)",
        "keywords": ["sugarcane", "ganna", "borer", "coragen", "termite", "गन्ना", "गन्ने की खेती", "दीमक", "कंसुआ"],
        "summary": "Spring planting Feb-March, Autumn Oct. 25,000-30,000 buds/acre. Coragen 18.5% SC @ 150ml/acre for top/shoot borer.",
        "response": "🎋 **Sugarcane Scientific Cultivation Guide (गन्ने की उन्नत खेती):**\n\n1. **बुवाई का समय व बीज दर:**\n   • **शरदकालीन बुवाई:** अक्टूबर (15-20% अधिक पैदावार)।\n   • **बसंतकालीन बुवाई:** फरवरी से मार्च।\n   • **बीज दर:** 3-आंख वाले 25,000 से 30,000 टुकड़े प्रति एकड़ (लगभग 30-35 क्विंटल)।\n   • कतार से कतार की दूरी: 4 फीट (ट्रेंच विधि सर्वोत्तम)।\n\n2. **दीमक व कंसुआ (Early Shoot Borer / Termite):**\n   • बुवाई के समय खाइयों में टुकड़ों के ऊपर **Chlorpyrifos 20% EC @ 2 लीटर** या **Fipronil 0.3% GR @ 10kg प्रति एकड़** डालें।\n\n3. **चोटी बेधक (Top Borer) कीट नियंत्रण:**\n   • मई-जून में **Chlorantraniliprole 18.5% SC (Coragen) @ 150 मिली प्रति एकड़** को 400 लीटर पानी में मिलाकर गन्ने की जड़ों के पास ड्रेंचिंग करें।"
    },
    {
        "id": "agri_maize_cultivation",
        "category": "agriculture",
        "title": "Maize Cultivation & Fall Armyworm Control (\u092e\u0915\u094d\u0915\u093e \u0915\u0940 \u0916\u0947\u0924\u0940 \u0935 \u092b\u0949\u0932 \u0906\u0930\u094d\u092e\u0940\u0935\u0930\u094d\u092e)",
        "keywords": ["maize", "corn", "makka", "fall armyworm", "faw", "मक्का", "मकई", "फॉल आर्मीवर्म"],
        "summary": "Seed rate 7-8 kg/acre, Sowing June-July (Kharif) or Oct (Rabi). Spray Coragen @ 0.4ml/L in plant whorl for FAW.",
        "response": "🌽 **Maize Cultivation & Fall Armyworm Management (मक्का की खेती):**\n\n1. **बीज दर व बुवाई (Seed Rate & Sowing):**\n   • बीज दर: **7 से 8 किलोग्राम प्रति एकड़** (कतार 60 सेमी, पौधा 20 सेमी)।\n   • खरीफ बुवाई: जून से 15 जुलाई; रबी मक्का: अक्टूबर से नवंबर।\n   • किस्में: Pioneer P-3396, Dekalb 9108, PAC-751, HQPM-1।\n\n2. **उर्वरक प्रबंधन (प्रति एकड़):**\n   • 1 बैग DAP (50kg) + 30kg MOP पोटाश + 10kg जिंक सल्फेट + कुल 80kg यूरिया (3 किस्तों में)।\n\n3. **फॉल आर्मीवर्म (Fall Armyworm - FAW) सुंडी नियंत्रण:**\n   • लक्षण: मक्के की पत्तियों में बड़े-बड़े छेद और तने के गोभ (whorl) में भूसा भरा दिखना।\n   • **दवा:** **Coragen (Chlorantraniliprole 18.5% SC) @ 80 मिली प्रति एकड़** या **Emamectin Benzoate 5% SG @ 100 ग्राम प्रति एकड़** को सीधे पौधे की गोभ (Whorl) में स्प्रे करें।"
    },
    {
        "id": "agri_tomato_cultivation",
        "category": "agriculture",
        "title": "Tomato Farming & Leaf Curl Virus Control (\u091f\u092e\u093e\u091f\u0930 \u0915\u0940 \u0916\u0947\u0924\u0940 \u0935 \u092e\u0930\u094b\u0921\u093c\u093f\u092f\u093e \u0930\u094b\u0917)",
        "keywords": ["tomato", "tamatar", "leaf curl", "whitefly", "safed makkhi", "tamatar bimari", "tamatar safed makkhi", "fruit borer", "staking", "टमाटर", "मरोड़िया", "पत्ती मुड़ना", "सफेद मक्खी"],
        "summary": "Seed rate 100-150g hybrid/acre. Spray Acetamiprid/Thiamethoxam for whitefly vector causing leaf curl.",
        "response": "🍅 **Tomato Cultivation & Pest Guide (टमाटर की वैज्ञानिक खेती):**\n\n1. **बीज दर व पौधशाला (Seed Rate & Nursery):**\n   • **हाइब्रिड टमाटर:** **100 से 150 ग्राम प्रति एकड़** (अभिनव, यूएस-440, साहो, आर्या)।\n   • 25-30 दिन की पौध को मेड़ों पर बांस-तार के सहारे (Staking विधि) लगाएं।\n\n2. **पत्ती मरोड़ रोग (Leaf Curl Virus / Matha Bandhna):**\n   • यह रोग सफेद मक्खी (Whitefly) द्वारा फैलता है।\n   • **रोकथाम:** **Acetamiprid 20% SP @ 60 ग्राम** या **Thiamethoxam 25% WG @ 80 ग्राम प्रति एकड़** 150 लीटर पानी में स्प्रे करें। खेत में पीले चिपचिपे कार्ड (Yellow Sticky Traps) लगाएं।\n\n3. **फल छेदक सुंडी (Fruit Borer):**\n   • **Flubendiamide 39.35% SC (Fame) @ 50 मिली** या **Chlorantraniliprole (Coragen) @ 60 मिली प्रति एकड़** स्प्रे करें।"
    },
    {
        "id": "agri_onion_cultivation",
        "category": "agriculture",
        "title": "Onion Cultivation & Purple Blotch Control (\u092a\u094d\u092f\u093e\u091c \u0915\u0940 \u0916\u0947\u0924\u0940 \u0935 \u092c\u0948\u0902\u0917\u0928\u0940 \u0927\u092c\u094d\u092c\u093e)",
        "keywords": ["onion", "pyaz", "purple blotch", "thrips", "प्याज", "बैंगनी धब्बा", "थ्रिप्स"],
        "summary": "Nursery seed rate 4-5 kg/acre. Spray Difenoconazole 25% EC @ 1ml/L for purple blotch and Fipronil for thrips.",
        "response": "🧅 **Onion Cultivation & Disease Guide (प्याज की उन्नत खेती):**\n\n1. **बीज दर व रोपाई:**\n   • रबी प्याज बीज दर: **4 से 5 किलोग्राम प्रति एकड़** (नर्सरी अक्टूबर-नवंबर, रोपाई दिसंबर-जनवरी)।\n   • किस्में: पूसा रेड, भीमा सुपर, भीमा शक्ति, एन-53 (खरीफ)।\n\n2. **बैंगनी धब्बा रोग (Purple Blotch):**\n   • पत्तियों पर भूरे-बैंगनी रंग के धब्बे बनते हैं।\n   • **उपचार:** **Difenoconazole 25% EC (Score) @ 100 मिली** + **Mancozeb @ 400 ग्राम प्रति एकड़** मिलाकर स्प्रे करें।\n\n3. **थ्रिप्स (Thrips - सफेद कीट):**\n   • पत्तियां पीली पड़कर मुड़ने लगती हैं।\n   • **उपचार:** **Fipronil 5% SC @ 300 मिली** या **Spinetoram 11.7% SC @ 160 मिली प्रति एकड़** स्प्रे करें।"
    },
    {
        "id": "agri_vermicompost_organic",
        "category": "agriculture",
        "title": "Vermicompost (Kechua Khad) Scientific Preparation Guide",
        "keywords": ["vermicompost", "kechua khad", "kechuye", "organic fertilizer", "gobar khad", "केंचुआ खाद", "वर्मीकम्पोस्ट"],
        "summary": "Step by step vermicompost preparation using Eisenia fetida earthworms in 45-60 days.",
        "response": "🌿 **वर्मीकम्पोस्ट (केंचुआ खाद) बनाने की वैज्ञानिक विधि:**\n\n1. **केंचुए की सर्वोत्तम प्रजाति:**\n   • **Eisenia fetida (लाल केंचुआ / Red Wigglers):** यह 90% कार्बनिक पदार्थ खाता है और सबसे तेजी से उत्तम खाद बनाता है।\n\n2. **बेड का आकार व स्थापना:**\n   • बेड की माप: **30 फीट लंबाई x 3 फीट चौड़ाई x 2 फीट ऊंचाई** (छायादार स्थान या शेड के नीचे)।\n   • एक बेड के लिए लगभग 30-40 किलोग्राम केंचुए की आवश्यकता होती है।\n\n3. **कच्चा माल व परतें (Raw Materials & Layering):**\n   • **प्रथम परत (नीचे):** 3 इंच सूखी पत्तियां, पराली या गन्ने की खोई।\n   • **मध्यम परत:** 10-15 दिन पुराना आधा सड़ा हुआ गोबर (ताजा गरम गोबर कभी न डालें, इससे केंचुए मर जाते हैं)।\n   • **नमी:** 30% से 40% नमी बनाए रखें (हाथ में गोबर दबाने पर लड्डू बने पर पानी न टपके)।\n\n4. **खाद तैयार होने का समय:**\n   • 45 से 60 दिन में ऊपर चायपत्ती जैसी दानेदार भुरभुरी खाद तैयार हो जाती है। ऊपर की खाद उतारकर छान लें।"
    },
    {
        "id": "agri_drip_fertigation",
        "category": "agriculture",
        "title": "Drip Irrigation & Water Soluble Fertigation Schedule (\u091f\u092a\u0915 \u0938\u093f\u0902\u091a\u093e\u0908 \u0935 \u092b\u0930\u094d\u091f\u0940\u0917\u0947\u0936\u0928)",
        "keywords": ["drip irrigation", "fertigation", "19:19:19", "0:52:34", "13:0:45", "टपक सिंचाई", "फर्टीगेशन"],
        "summary": "Water soluble fertilizers schedule through drip. 19:19:19 vegetative, 0:52:34 flowering, 13:0:45 fruit development.",
        "response": "💧 **Drip Irrigation & Fertigation Guide (टपक सिंचाई व घुलनशील खाद):**\n\n1. **टपक सिंचाई के लाभ:**\n   • 50-60% पानी की बचत, 30% अधिक पैदावार, और खरपतवारों में 70% कमी।\n\n2. **घुलनशील खादों का चरणबद्ध चार्ट (Fertigation Schedule):**\n   • **वानस्पतिक वृद्धि (Vegetative Stage):** **NPK 19:19:19** @ 3-5 kg प्रति एकड़ प्रति सप्ताह (जड़ और तने का संपूर्ण विकास)।\n   • **फूल आने के समय (Flowering Stage):** **NPK 12:61:00** या **NPK 0:52:34 (Mono Potassium Phosphate)** @ 4 kg प्रति एकड़ (फूल झड़ने से रोकता है)।\n   • **फल / दाना भराव अवस्था (Fruit / Grain Development):** **NPK 13:0:45 (Potassium Nitrate)** @ 4-5 kg प्रति एकड़ (फल का आकार, चमक व वजन बढ़ाता है)।\n   • **कैल्शियम व बोरॉन:** फल फटने से रोकने के लिए कैल्शियम नाइट्रेट (3kg) + बोरॉन 20% (500g) ड्रिप से दें।"
    },
    {
        "id": "mach_tractor_reaper_harvester",
        "category": "agriculture",
        "title": "Tractor Reaper & Forage Harvester Selection Guide (\u092b\u0938\u0932 \u0915\u091f\u093e\u0908 \u092f\u0902\u0924\u094d\u0930)",
        "keywords": ["reaper", "harvester", "tractor implement", "cutter", "sweet corn", "corn harvester", "कटाई यंत्र", "रीपर"],
        "summary": "Front/side tractor reapers for wheat/paddy (35-50 HP). Rotary cutter / corn forage harvester for maize/sweet corn.",
        "response": "🚜 **Tractor Harvesting Implements Guide (फसल कटाई यंत्र व रीपर):**\n\n1. **गेहूं व धान कटाई (Wheat & Paddy Harvesting):**\n   • **Tractor Front Mounted Reaper Binder:** ट्रैक्टर के आगे लगता है। फसल को 2-3 इंच ऊंचाई से काटकर बंडल (Puliya) बांधता जाता है।\n   • **ट्रैक्टर क्षमता:** 35 से 50 HP ट्रैक्टर उपयुक्त। कटाई क्षमता: 1 से 1.25 एकड़ प्रति घंटा।\n\n2. **मक्का व स्वीट कॉर्न कटाई (Sweet Corn / Maize Harvesting):**\n   • **Corn Forage Harvester / Rotary Slasher:** मक्के के तनों और भुट्टों को तेजी से काटने व चारे के लिए साइलेज बनाने हेतु उपयुक्त।\n   • 45+ HP ट्रैक्टर की आवश्यकता होती है।\n\n3. **कंबाइन हार्वेस्टर (Combine Harvester):**\n   • बड़े खेतों के लिए कटाई, मड़ाई और दाना निकालने का काम एक साथ करता है। (सुपर एसएमएस लगा होना अनिवार्य है पराली प्रबंधन हेतु)।"
    },
    {
        "id": "mach_rotavator_seeder",
        "category": "agriculture",
        "title": "Rotavator, Super Seeder & Happy Seeder Guide (\u0930\u094b\u091f\u093e\u0935\u0947\u091f\u0930 \u0935 \u0938\u0941\u092a\u0930 \u0938\u0940\u0921\u0930)",
        "keywords": ["rotavator", "super seeder", "happy seeder", "tillage", "रोटावेटर", "सुपर सीडर", "हैप्पी सीडर"],
        "summary": "Rotavator 5-7 ft requires 40-55 HP. Super Seeder sows wheat directly into standing paddy stubble without burning.",
        "response": "⚙️ **Rotavator & Super Seeder Machinery Guide (आधुनिक जुताई व बुवाई यंत्र):**\n\n1. **रोटावेटर (Rotavator):**\n   • 5 फीट (36 ब्लेड) ➔ 35-40 HP ट्रैक्टर।\n   • 6 फीट (42 ब्लेड) ➔ 45-50 HP ट्रैक्टर।\n   • 7 फीट (48/54 ब्लेड) ➔ 55+ HP ट्रैक्टर।\n   • मिट्टी को बारीक भुरभुरा बनाता है।\n\n2. **सुपर सीडर (Super Seeder - क्रांतिकारी यंत्र):**\n   • **विशेषता:** धान की खड़ी पराली को बिना जलाए मिट्टी में मिलाकर उसी समय गेहूं की बुवाई और पाटा लगाने का कार्य एक चक्कर में करता है।\n   • **ट्रैक्टर आवश्यकता:** न्यूनतम **50 से 55 HP** (डबल क्लच, 4WD उत्तम)।\n   • सरकारी सब्सिडी: SMAM पोर्टल पर 50% से 80% तक सब्सिडी उपलब्ध।"
    },
    {
        "id": "dairy_milk_yield_nutrition",
        "category": "agriculture",
        "title": "Boosting Cow & Buffalo Milk Production (\u0926\u0941\u0917\u094d\u0927 \u0909\u0924\u094d\u092a\u093e\u0926\u0928 \u092c\u0922\u093c\u093e\u0928\u0947 \u0915\u093e \u0935\u0948\u091c\u094d\u091e\u093e\u0928\u093f\u0915 \u0906\u0939\u093e\u0930)",
        "keywords": ["milk yield", "cow", "buffalo", "dairy", "tmr", "silage", "doodh", "दूध बढ़ाना", "गाय", "भैंस", "पशु आहार"],
        "summary": "TMR diet: Green + dry fodder (3:1), 400g concentrate feed per liter milk + 1.5kg maintenance, 100g bypass fat, 50g chelated minerals daily.",
        "response": "🐄 **Cow & Buffalo Milk Yield Booster Scientific Diet (दूध बढ़ाने का संपूर्ण आहार):**\n\n1. **दैनिक संतुलित आहार (TMR Formula):**\n   • **हरा चारा (Green Fodder):** 25 से 30 किलोग्राम (बरसीम, मक्का, नेपियर घास)।\n   • **सूखा चारा (Dry Fodder):** 5 से 6 किलोग्राम (गेहूं का भूसा या कुट्टी)।\n   • अनुपात: 3 भाग हरा चारा : 1 भाग सूखा भूसा।\n\n2. **दाना / सांद्र मिश्रण (Concentrate Cattle Feed):**\n   • **शरीर रक्षा हेतु (Maintenance):** 1.5 किलोग्राम दाना प्रतिदिन।\n   • **दूध उत्पादन पर:** गाय को प्रत्येक **2.5 लीटर दूध पर 1 kg दाना**, भैंस को प्रत्येक **2 लीटर दूध पर 1 kg दाना** दें।\n   • दाने का संगठन: 35% अनाज (मक्का/जौ) + 32% खल (सरसों/बिनौला/सोयाबीन) + 30% चोकर + 2% मिनरल मिक्सचर + 1% नमक।\n\n3. **दूध व फैट बढ़ाने के विशेष सप्लीमेंट:**\n   • **बाईपास फैट (Bypass Fat):** 100 ग्राम प्रतिदिन (दूध का फैट और SNF तुरंत बढ़ाता है)।\n   • **चिलेटेड मिनरल मिक्सचर (Chelated Mineral Mixture):** 50 ग्राम रोज दाने में मिलाकर दें।\n   • **मीठा सोडा (Sodium Bicarbonate):** 30-40 ग्राम रोज दें (पेट में एसिडिटी और अफरा नहीं बनता)।"
    },
    {
        "id": "dairy_mastitis_disease",
        "category": "agriculture",
        "title": "Mastitis (Than Rog) Prevention & Treatment in Dairy Cattle (\u0925\u0928\u0948\u0932 / \u0925\u093e\u0928 \u0930\u094b\u0917)",
        "keywords": ["mastitis", "than rog", "thanail", "udder", "teat", "थनैल", "थान रोग", "अयन सूजन"],
        "summary": "Teat swelling or blood/clots in milk. CMT test, Povidone Iodine teat dipping, intramammary antibiotics under vet.",
        "response": "🩺 **Mastitis (थनैल / थान रोग) रोकथाम व उपचार:**\n\n1. **लक्षण (Symptoms):**\n   • थन में सूजन, कड़ापन, लाली और छूने पर बहुत तेज दर्द।\n   • दूध में छीछड़े, पीला पानी या खून आना।\n\n2. **आपातकालीन प्राथमिक उपचार:**\n   • थन से सारा खराब दूध बार-बार निकालें।\n   • बर्फ या ठंडे पानी से थन की 10 मिनट सिकाई करें (सूजन कम करने हेतु)।\n   • **पशु चिकित्सक के परामर्श से:** इंट्रा-मैमरी ट्यूब (जैसे Mammitel / Pendistrin-SH) थन के छेद में चढ़वाएं और एंटीबायोटिक (जैसे Ceftiofur / Enrofloxacin) का इंजेक्शन लगवाएं।\n\n3. **रोकथाम के नियम:**\n   • दूध निकालने के तुरंत बाद गाय/भैंस को 30-45 मिनट बैठने न दें (चारा आगे डालें)।\n   • दूध निकालने के बाद थनों को **1% Povidone Iodine घोल में डुबोएं (Teat Dipping)**।"
    },
    {
        "id": "tech_ultrasonic_distance_hcsr04",
        "category": "tech_hardware",
        "title": "HC-SR04 Ultrasonic Distance Sensor Interfacing",
        "keywords": ["ultrasonic", "hc-sr04", "distance sensor", "water level", "water tank", "अल्ट्रासोनिक"],
        "summary": "Measures distance 2cm-400cm using sound waves. Trigger 10us pulse, measure Echo pulse width.",
        "response": "📏 **HC-SR04 Ultrasonic Distance & Water Level Sensor Guide:**\n\n1. **पिन कनेक्शन:** VCC ➔ 5V, GND ➔ GND, Trig ➔ Pin 9, Echo ➔ Pin 10.\n2. **फार्मूला:** `Distance (cm) = (Duration * 0.0343) / 2` (ध्वनि की गति 343 m/s).\n3. **Arduino Code:**\n```cpp\nconst int trigPin = 9;\nconst int echoPin = 10;\n\nvoid setup() {\n  pinMode(trigPin, OUTPUT);\n  pinMode(echoPin, INPUT);\n  Serial.begin(9600);\n}\n\nvoid loop() {\n  digitalWrite(trigPin, LOW);\n  delayMicroseconds(2);\n  digitalWrite(trigPin, HIGH);\n  delayMicroseconds(10);\n  digitalWrite(trigPin, LOW);\n\n  long duration = pulseIn(echoPin, HIGH);\n  float distanceCm = (duration * 0.0343) / 2;\n\n  Serial.print(\"Distance: \");\n  Serial.print(distanceCm);\n  Serial.println(\" cm\");\n  delay(500);\n}\n```"
    },
    {
        "id": "prog_python_data_structures",
        "category": "coding_technical",
        "title": "Python Binary Search & Time Complexity Master Guide",
        "keywords": ["python", "binary search", "algorithm", "data structures", "time complexity", "o(log n)"],
        "summary": "Binary Search algorithm divides search space in half. O(log n) time complexity vs O(n) linear search.",
        "response": "⚡ **Python Binary Search Algorithm & Complexity Analysis:**\n\n1. **अवधारणा (Concept):**\n   • बाइनरी सर्च केवल **क्रमबद्ध (Sorted)** सूची पर कार्य करता है।\n   • प्रत्येक चरण में यह सूची के मध्य (Mid) तत्व से तुलना करके खोज क्षेत्र को आधा कर देता है।\n\n2. **Python Implementation (Iterative - O(1) Space):**\n```python\ndef binary_search(arr: list, target: int) -> int:\n    left = 0\n    right = len(arr) - 1\n\n    while left <= right:\n        mid = (left + right) // 2\n        if arr[mid] == target:\n            return mid  # Target index found\n        elif arr[mid] < target:\n            left = mid + 1  # Search right half\n        else:\n            right = mid - 1  # Search left half\n\n    return -1  # Target not found\n\n# Example\nnumbers = [10, 23, 35, 42, 56, 78, 89, 99]\nprint(\"Index:\", binary_search(numbers, 56))  # Output: 4\n```\n3. **जटिलता (Complexity Analysis):**\n   • **Time Complexity:** Best: `O(1)`, Average/Worst: `O(log n)` (उदा. 10 लाख तत्वों में मात्र 20 तुलनाएं)।\n   • **Space Complexity:** `O(1)` (Iterative approach में शून्य अतिरिक्त मेमोरी)।"
    },
    {
        "id": "medical_snake_bite",
        "category": "medical",
        "title": "Snake Bite Emergency First Aid & Protocol (\u0938\u093e\u0902\u092a \u0915\u0947 \u0915\u093e\u091f\u0928\u0947 \u092a\u0930 \u092a\u094d\u0930\u093e\u0925\u092e\u093f\u0915 \u0909\u092a\u091a\u093e\u0930)",
        "keywords": ["snake bite", "snake", "saap", "saanp", "anti snake venom", "asv", "सांप", "सर्पदंश", "सांप काटना"],
        "summary": "Keep victim calm, immobilize bitten limb with splint below heart level. DO NOT cut, suck, or tie tight tourniquet. Rush to hospital for ASV.",
        "response": "🚨 **सर्पदंश आपातकालीन प्राथमिक चिकित्सा (Snake Bite Emergency Protocol):**\n\n1. **क्या करें (DOs - जीवन रक्षक नियम):**\n   • **मरीज को शांत रखें:** घबराने से दिल की धड़कन तेज होती है और जहर खून में तेजी से फैलता है।\n   • **अंग को स्थिर रखें (Immobilize):** जिस हाथ या पैर में काटा हो, उसे लकड़ी या खपच्ची बांधकर बिल्कुल न हिलने दें (हार्ट के लेवल से नीचे रखें)।\n   • अंगूठी, कंगन, घड़ी, जूते तुरंत उतार दें क्योंकि सूजन आएगी।\n   • **तुरंत सरकारी अस्पताल ले जाएं:** जहां **Anti-Snake Venom (ASV)** का इंजेक्शन उपलब्ध हो।\n\n2. **क्या बिल्कुल न करें (DONTs - खतरनाक गलतियां):**\n   • ❌ काटे गए स्थान पर चीरा न लगाएं और खून चूसने का प्रयास न करें।\n   • ❌ अत्यधिक कसकर रस्सी या तार न बांधें (गैंग्रीन हो सकता है)।\n   • ❌ बर्फ न लगाएं और कोई झाड़-फूंक के चक्कर में समय बर्बाद न करें।"
    },
    {
        "id": "medical_heatstroke_loo",
        "category": "medical",
        "title": "Heatstroke & Sunstroke Emergency First Aid (\u0932\u0942 \u0932\u0917\u0928\u093e \u0935 \u0924\u0947\u091c \u0917\u0930\u094d\u092e\u0940 \u0915\u093e \u0909\u092a\u091a\u093e\u0930)",
        "keywords": ["heatstroke", "loo", "sunstroke", "garmi", "loo lagna", "लू लगना", "लू", "धूप"],
        "summary": "Move to shade, cool body with wet cloth, fan aggressively, give ORS/raw mango panna, apply ice packs to neck/armpits.",
        "response": "☀️ **लू लगना व हीटस्ट्रोक का त्वरित प्राथमिक उपचार (Heatstroke First Aid):**\n\n1. **लक्षण:** शरीर का तापमान 104°F तक पहुंचना, पसीना बंद होना, त्वचा का लाल व सूखा होना, चक्कर व बेहोशी।\n2. **तत्काल कार्रवाई:**\n   • मरीज को तुरंत ठंडी छायादार जगह पर लिटाएं और पैर थोड़े ऊंचे रखें।\n   • कपड़ों को ढीला करें और पूरे शरीर पर सामान्य पानी छिड़कें या पंखे से हवा दें।\n   • गर्दन, बगलों (Armpits) और जांघों के जोड़ों पर ठंडे पानी की पट्टी या आइस पैक रखें।\n3. **पेय पदार्थ:** यदि होश में हो तो **कच्चे आम का पन्ना**, ओआरएस (ORS) का घोल, या नींबू पानी घूंट-घूंट पिलाएं।"
    },
    {
        "id": "medical_dog_bite_rabies",
        "category": "medical",
        "title": "Dog Bite & Rabies Prevention Protocol (\u0915\u0941\u0924\u094d\u0924\u0947 \u0915\u0947 \u0915\u093e\u091f\u0928\u0947 \u092a\u0930 \u0930\u0947\u092c\u0940\u091c \u0930\u094b\u0915\u0925\u093e\u092e)",
        "keywords": ["dog bite", "kutta", "rabies", "dog", "kutta katna", "कुत्ता काटना", "रेबीज", "इंजेक्शन"],
        "summary": "Wash wound under running tap water with soap for 15 minutes. Apply Betadine. Never bandage tightly. Anti-Rabies Vaccine (ARV) on days 0, 3, 7, 14, 28.",
        "response": "🐕 **कुत्ते या जानवर के काटने पर रेबीज से बचाव की गाइड (Dog Bite Protocol):**\n\n1. **पहला और सबसे महत्वपूर्ण कदम (First 15 Minutes):**\n   • नल के बहते पानी के नीचे घाव को **साबुन से लगातार 15 मिनट तक धोएं** (साबुन रेबीज वायरस की बाहरी परत को नष्ट कर देता है)।\n   • धोने के बाद पोविडोन आयोडीन (Betadine) या स्पिरिट लगाएं।\n\n2. **क्या न करें:**\n   • ❌ घाव पर मिर्च, हल्दी, राख, तेल या पट्टी न बांधें। घाव को खुला रखें।\n\n3. **रेबीज का टीका (Anti-Rabies Vaccine - ARV Schedule):**\n   • 24 घंटे के अंदर सरकारी अस्पताल जाकर पहला टीका लगवाएं।\n   • 5 टीकों का शेड्यूल: **Day 0, Day 3, Day 7, Day 14 और Day 28**। यदि घाव गहरा हो तो Rabies Immunoglobulin (RIG) भी लगवाना अनिवार्य है।"
    },
    {
        "id": "scheme_kcc_loan",
        "category": "government_scheme",
        "title": "Kisan Credit Card (KCC) Loan & Interest Subsidy (\u0915\u093f\u0938\u093e\u0928 \u0915\u094d\u0930\u0947\u0921\u093f\u091f \u0915\u093e\u0930\u094d\u0921)",
        "keywords": ["kcc", "kisan credit card", "crop loan", "4 percent", "fasal rin", "केसीसी", "किसान क्रेडिट कार्ड", "फसल ऋण"],
        "summary": "Short-term crop loan up to ₹3 Lakh at 4% effective interest with prompt repayment. Apply at bank with land records.",
        "response": "💳 **Kisan Credit Card (KCC) Scheme Guide (किसान क्रेडिट कार्ड योजना):**\n\n1. **ब्याज दर व सब्सिडी (Interest Rate):**\n   • ₹3 लाख तक के फसल ऋण पर सामान्य ब्याज दर 7% होती है।\n   • समय पर ऋण चुकाने पर सरकार द्वारा **3% की छूट (Prompt Repayment Incentive)** मिलती है।\n   • प्रभावी ब्याज दर मात्र **4% वार्षिक** रह जाती है।\n\n2. **केसीसी सीमा (Credit Limit Calculation):**\n   • जमीन का रकबा x बोई गई फसल का वित्त पैमाना (Scale of Finance) + 10% घरेलू खर्च + 20% रखरखाव।\n\n3. **आवेदन प्रक्रिया:**\n   • आवेदन फॉर्म, नवीनतम खतौनी (जमीन का पर्चा), आधार कार्ड, पैन कार्ड व 2 फोटो लेकर अपनी नजदीकी ग्रामीण बैंक या राष्ट्रीयकृत बैंक शाखा में जाएं। 14 दिन के अंदर कार्ड जारी करने का नियम है।"
    },
    {
        "id": "scheme_smam_machinery",
        "category": "government_scheme",
        "title": "SMAM Agricultural Machinery Subsidy Scheme (\u0915\u0943\u0937\u093f \u092f\u0902\u0924\u094d\u0930 \u0938\u092c\u094d\u0938\u093f\u0921\u0940)",
        "keywords": ["smam", "subsidy", "tractor subsidy", "rotavator subsidy", "farm equipment", "कृषि यंत्र सब्सिडी", "यंत्र"],
        "summary": "Subsidies of 40-50% on tractors, rotavators, seed drills, sprayers. 80% for Custom Hiring Centers (CHC).",
        "response": "🚜 **SMAM Farm Machinery Subsidy Scheme (कृषि यंत्र अनुदान योजना):**\n\n1. **सब्सिडी दर:**\n   • व्यक्तिगत किसानों (लघु व सीमांत, महिला, SC/ST) को **40% से 50% अनुदान**।\n   • किसान समूह / FPO / CHC (कस्टम हायरिंग सेंटर) खोलने पर **80% तक अनुदान** (अधिकतम 10 लाख तक)।\n\n2. **अनुदान वाले प्रमुख यंत्र:**\n   • रोटावेटर, सुपर सीडर, हैप्पी सीडर, लेजर लैंड लेवलर, मल्टीक्रॉप थ्रेशर, बैटरी चालित स्प्रेयर।\n\n3. **आवेदन प्रक्रिया:**\n   • आधिकारिक पोर्टल **agrimachinery.nic.in** या राज्य के कृषि यंत्र डीबीटी पोर्टल पर टोकन जनरेट करें और डीलर से बिल अपलोड करें।"
    },
]

GENERIC_STOP_KEYWORDS = {
    "python", "javascript", "code", "function", "biology", "science", "medical",
    "drug", "medicine", "first aid", "soil", "crop", "farming", "kheti", "fasal",
    "mitti", "dawa", "dawai", "scheme", "yojana", "subsidy", "loan", "sensor",
    "arduino", "esp32", "api", "database", "algorithm", "खाद", "बीज", "बीज दर",
    "सिंचाई", "फसल", "खेती", "मिट्टी", "दवा"
}

def search_knowledge(query: str, threshold: int = 45) -> dict:
    """
    Multidisciplinary keyword and phrase matching engine with strict boundary weighting
    so unrelated general questions are never hijacked by false-positive matches.
    """
    if not query:
        return None

    clean = query.strip().lower()
    words = [w for w in re.findall(r'[a-zA-Z0-9\u0900-\u097F]+', clean) if len(w) > 2]
    if not words:
        return None

    best_item = None
    best_score = 0

    for item in KNOWLEDGE_BASE:
        score = 0
        title_lower = item.get("title", "").lower()

        if len(clean) >= 6 and clean in title_lower:
            score += 80

        for kw in item.get("keywords", []):
            kw_lower = kw.lower().strip()
            if not kw_lower:
                continue
            is_generic = kw_lower in GENERIC_STOP_KEYWORDS

            if len(kw_lower.split()) > 1:
                phrase_pat = r"(?:^|[^\w\u0900-\u097F\u0A00-\u0A7F])" + re.escape(kw_lower) + r"(?:$|[^\w\u0900-\u097F\u0A00-\u0A7F])"
                if re.search(phrase_pat, clean):
                    score += 65
            else:
                pattern = r"(?:^|[^\w\u0900-\u097F\u0A00-\u0A7F])" + re.escape(kw_lower) + r"(?:$|[^\w\u0900-\u097F\u0A00-\u0A7F])"
                if re.search(pattern, clean):
                    score += 15 if is_generic else 45

        if score > best_score:
            best_score = score
            best_item = item

    if best_score >= threshold:
        return best_item
    return None
