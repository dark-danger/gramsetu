"""
GramSetu AI - Advanced Conversational Continuity & Context Engine
Handles:
1. Elliptical follow-ups (e.g. "tractor ke piche crops katne ke liye kya lagaye" -> "sweet corn katni h")
2. Anaphoric pronoun resolution (isme, isko, usme, woh, that, this)
3. Topic & Subject inheritance ONLY when the user is genuinely continuing the prior topic
4. Never dragging old topics into brand-new standalone questions
"""

import re
from core.database import get_recent_messages

# Explicit anaphoric pronouns that refer back to a previous entity when no new topic is given
ANAPHORIC_PRONOUN_PATTERNS = [
    r'\bisme\b', r'\bisko\b', r'\busme\b', r'\busko\b', r'\biska\b', r'\biski\b',
    r'\bispar\b', r'\bispe\b', r'\bprevious\s+one\b', r'\bsame\s+wala\b',
    r'\bdono\s+me\s+se\b', r'\bwhich\s+one\b', r'\buska\s+naam\b', r'\buski\s+dawai\b',
]

# Short elliptical follow-up starters (only valid when the query itself is an incomplete fragment)
ELLIPTICAL_PREFIXES = [
    r'^(?:aur|toh|fir|phir)\s+(?:kitna|kitni|kab|kaha|kahan|kaise|dawai|dose|rate|price|kharcha)\b',
    r'^(?:kitna|kitni|kab|price|cost|daam|rate|kharcha)\s*(?:h|hai|hoga|lagega|chahiye|\?)?$',
]

# Patterns indicating a brand-new, self-contained question that must NOT inherit the old topic
STANDALONE_QUESTION_PATTERNS = [
    r'\b(who|what|why|when|where|how|explain|define|write|create|solve|calculate|convert|difference|compare)\b',
    r'\b(kya\s+hota|kaise\s+kaam|kyu|kyon|batao|bataiye|samjhao|likho|bana|banaye|kya\s+hai|kaun\s+hai)\b',
    r'^(hi|hello|hey|namaste|ram ram|pranam|sat sri akal|kya haal|kaise ho|kese ho)\b',
    r'\b(mera\s+naam|my\s+name|meri\s+zameen|my\s+project|mera\s+project)\b',
]


def extract_topic_from_text(text: str) -> dict:
    """Extracts core subject and operational action from previous conversation turns."""
    lower = text.lower()

    action = None
    subject = None
    domain = None

    # Machinery / Implements
    if re.search(r'\b(tractor|auzar|yantra|cutter|harvester|rotavator|plow|seeder|sprayer|equipment|machinery|katna|harvest|harvesting|picha|piche)\b', lower):
        action = "machinery_implement_harvesting"
        domain = "agriculture_machinery"
        m_mach = re.search(r'\b(tractor|rotavator|harvester|cutter|seeder|sprayer|mower|plough|hal)\b', lower)
        subject = m_mach.group(1) if m_mach else "tractor harvesting machinery"

    # Disease / Pest / Spray
    elif re.search(r'\b(bimari|rog|keeda|sundi|fungus|rust|rot|spray|dawai|chhidkaw|treatment|cure|pest|yellow)\b', lower):
        action = "disease_pest_cure"
        domain = "agriculture_disease"
        m_dis = re.search(r'\b(yellow rust|peela ratua|rust|fungus|termite|dimak|aphid|mahu|chepa|sundi|keeda)\b', lower)
        subject = m_dis.group(1) if m_dis else "crop pest/disease treatment"

    # Fertilizer / Soil
    elif re.search(r'\b(khad|fertilizer|dap|urea|potash|zinc|npk|mitti|soil|sinchai|irrigation|pani)\b', lower):
        action = "fertilizer_irrigation"
        domain = "agriculture_fertilizer"
        m_fert = re.search(r'\b(dap|urea|potash|zinc|npk|irrigation|sinchai)\b', lower)
        subject = m_fert.group(1) if m_fert else "fertilizer and irrigation"

    # Hardware / IoT
    elif re.search(r'\b(arduino|esp32|sensor|relay|wiring|pin|iot)\b', lower):
        action = "hardware_iot_interfacing"
        domain = "tech_hardware"
        m_hw = re.search(r'\b(arduino|esp32|flame|dht11|dht22|relay|oled)\b', lower)
        subject = m_hw.group(1) if m_hw else "microcontroller IoT interface"

    # Schemes
    elif re.search(r'\b(pm kisan|kcc|ayushman|yojana|subsidy|portal|document)\b', lower):
        action = "scheme_benefits"
        domain = "government_scheme"
        m_sch = re.search(r'\b(pm kisan|kcc|ayushman|kusum|samman nidhi)\b', lower)
        subject = m_sch.group(1) if m_sch else "government welfare scheme"

    return {
        "action": action,
        "subject": subject,
        "domain": domain,
        "raw_text": text,
    }


def resolve_context_references(current_prompt: str, session_id: str = "default", recent_messages: list = None) -> dict:
    """
    Context Resolution Engine:
    Only links to the previous topic when the user sends a genuine elliptical fragment
    or explicit anaphoric reference (e.g., "isme AI add karna hai", "sweet corn katni h").
    Never drags the previous topic into a brand-new standalone question.
    """
    clean = current_prompt.strip()
    lower = clean.lower()

    if recent_messages is None:
        recent = get_recent_messages(session_id, limit=6)
    else:
        recent = list(recent_messages)

    if recent and recent[-1].get("content", "").strip().lower() == lower:
        recent = recent[:-1]

    if not recent:
        return {
            "resolved_prompt": clean,
            "has_context_link": False,
            "previous_topic": None,
            "inherited_intent": None,
        }

    last_user_msg = None
    last_asst_msg = None
    for msg in reversed(recent):
        if msg.get("role") == "user" and not last_user_msg:
            last_user_msg = msg.get("content", "")
        elif msg.get("role") == "assistant" and not last_asst_msg:
            last_asst_msg = msg.get("content", "")
        if last_user_msg and last_asst_msg:
            break

    word_count = len(clean.split())
    has_explicit_pronoun = any(re.search(pat, lower) for pat in ANAPHORIC_PRONOUN_PATTERNS)
    is_elliptical_prefix = any(re.search(pat, lower) for pat in ELLIPTICAL_PREFIXES)
    is_standalone_question = any(re.search(pat, lower) for pat in STANDALONE_QUESTION_PATTERNS)

    # Check if prompt introduces its own independent subject/domain
    has_own_subject = bool(re.search(
        r'\b(kechua|vermicompost|gobar\s*khad|compost|arduino|esp32|sensor|relay|python|fastapi|javascript|code|loop|'
        r'react|html|css|java|c\+\+|sql|api|server|linux|git|math|physics|chemistry|biology|history|geography|'
        r'pm\s*kisan|kcc|ayushman|yojana|scheme|subsidy|snake|saanp|saap|fever|bukhar|dawai|tablet|paracetamol|'
        r'wheat|gehu|dhan|paddy|rice|mustard|sarson|cotton|kapas|aloo|potato|tomato|tamatar|onion|pyaz|ganna|sugarcane|'
        r'cow|buffalo|gay|bhains|doodh|milk|poultry|murgi|goat|bakri|solar\s*pump|boring|tube\s*well|weather|sky|earth)\b',
        lower,
    ))

    # Only treat as fragment follow-up if very short (<= 5 words), not standalone, and lacks its own subject
    is_short_fragment = (word_count <= 5 and not has_own_subject and not is_standalone_question)

    # Extract topic strictly from last user message (avoid drifting on assistant filler)
    prev_topic = extract_topic_from_text(last_user_msg) if last_user_msg else None
    if (not prev_topic or not prev_topic["action"]) and has_explicit_pronoun and last_asst_msg:
        prev_topic = extract_topic_from_text(last_asst_msg)

    # Special case: explicit project memory follow-up ("isme AI add karna hai" after "My project is GenIDE")
    should_link = (
        prev_topic
        and prev_topic["action"]
        and (
            (has_explicit_pronoun and not is_standalone_question)
            or is_elliptical_prefix
            or (is_short_fragment and re.search(r'\b(katni|katna|lagani|lagana|kitni|kitna|dose|dawai|spray|me|mein)\b', lower))
        )
    )

    if should_link:
        resolved = clean
        inherited_intent = None

        if prev_topic["action"] == "machinery_implement_harvesting":
            inherited_intent = "agriculture"
            resolved = f"{clean} (Follow-up Context: Tractor attachments, implements, cutter, or harvester machinery for cutting/harvesting: {prev_topic['subject']})"
        elif prev_topic["action"] == "disease_pest_cure":
            inherited_intent = "agriculture"
            resolved = f"{clean} (Follow-up Context: Chemical/organic spray dosage and pest/disease control for: {prev_topic['subject']})"
        elif prev_topic["action"] == "fertilizer_irrigation":
            inherited_intent = "agriculture"
            resolved = f"{clean} (Follow-up Context: Fertilizer schedule, NPK/DAP dosage, and irrigation timing for: {prev_topic['subject']})"
        elif prev_topic["action"] == "hardware_iot_interfacing":
            inherited_intent = "tech_hardware"
            resolved = f"{clean} (Follow-up Context: Arduino/ESP32 pin connections and microcontroller code for: {prev_topic['subject']})"
        elif prev_topic["action"] == "scheme_benefits":
            inherited_intent = "government_scheme"
            resolved = f"{clean} (Follow-up Context: Eligibility, subsidy, application process for: {prev_topic['subject']})"

        return {
            "resolved_prompt": resolved,
            "has_context_link": True,
            "previous_topic": prev_topic,
            "inherited_intent": inherited_intent,
        }

    return {
        "resolved_prompt": clean,
        "has_context_link": False,
        "previous_topic": prev_topic,
        "inherited_intent": None,
    }
