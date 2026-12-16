"""
GramSetu AI - Adaptive Human Personality & Communication Engine
Models 1,000+ human communication combinations (10 archetypes x 5 registers x 4 depth levels x 5 emotional states)
across 10 regional & linguistic flavors so the assistant communicates naturally with any person.
"""

import re

ARCHETYPES = [
    "farmer", "student", "developer", "elder", "business_owner",
    "caregiver", "maker_iot", "professional", "casual_citizen", "emergency_distressed",
]

REGISTERS = [
    "respectful_formal", "warm_mentor", "friendly_peer", "concise_direct", "reassuring_gentle",
]

DEPTH_LEVELS = [
    "simple_everyday", "practical_stepwise", "applied_technical", "deep_expert",
]

EMOTIONAL_STATES = [
    "urgent_panic", "frustrated_stuck", "curious_inquisitive", "skeptical_analytical", "calm_neutral",
]

DIALECT_FLAVORS = [
    "bhojpuri", "haryanvi", "rajasthani", "punjabi", "bihari",
    "bundelkhandi", "hinglish", "hindi_devanagari", "simple_english", "standard_english",
]


def profile_human_persona(
    prompt: str,
    intent: str,
    tone: str,
    input_lang: str,
    output_lang: str,
    dialect: str = "standard_hindi_hinglish",
    memories: dict = None,
) -> dict:
    """Detect user archetype, register, depth, emotional state, and dialect flavor."""
    memories = memories or {}
    clean = (prompt or "").strip()
    lower = clean.lower()

    # 1. Emotional State
    if tone == "urgent" or re.search(r'\b(urgent|emergency|turant|jaldi|bachao|help fast|aag|saanp|snake|bleeding|current)\b', lower):
        emotion = "urgent_panic"
    elif tone == "frustrated" or re.search(r'\b(nahi ho raha|galat|bekar|kaam nahi|error|stuck|samajh nahi|dimag kharab|issue|problem h)\b', lower):
        emotion = "frustrated_stuck"
    elif re.search(r'\b(kyu|why|proof|source|sach me|pakka|exact|verify|compare|difference|vs|kaise kaam)\b', lower):
        emotion = "skeptical_analytical"
    elif re.search(r'\b(kya hai|what is|bata|tell me|idea|curious|sikhao|seekhna|explain|story|fun)\b', lower):
        emotion = "curious_inquisitive"
    else:
        emotion = "calm_neutral"

    # 2. Archetype
    if emotion == "urgent_panic" or intent in ["medical", "first_aid"]:
        archetype = "emergency_distressed"
    elif intent == "tech_hardware":
        archetype = "maker_iot"
    elif intent == "coding_technical":
        archetype = "developer"
    elif intent == "agriculture" or re.search(r'\b(khet|fasal|gehu|dhan|sarson|beej|khad|tractor|bigha|acre|mandi)\b', lower):
        archetype = "farmer"
    elif re.search(r'\b(exam|homework|padhai|class|college|school|notes|syllabus|chapter|assignment|mcq|jee|neet|upsc)\b', lower):
        archetype = "student"
    elif re.search(r'\b(dukan|business|shop|gst|profit|margin|customer|hisab|udhar|loan|startup|marketing)\b', lower):
        archetype = "business_owner"
    elif re.search(r'\b(baba|dada|dadi|dada ji|beta|umar|pension|sugar|bp|ghutne)\b', lower):
        archetype = "elder"
    elif re.search(r'\b(bacche|baby|ghar|rasoi|recipe|family|health|dawa)\b', lower):
        archetype = "caregiver"
    elif tone == "formal_professional" or re.search(r'\b(proposal|resume|cv|email|meeting|office|interview|client|report)\b', lower):
        archetype = "professional"
    else:
        archetype = "casual_citizen"

    # 3. Register (how the user talks / expects to be addressed)
    if re.search(r'\b(sir|madam|ji|kripaya|please|mahoday|aap|aapka|application|formal)\b', lower) or archetype == "elder":
        register = "respectful_formal"
    elif emotion in ["urgent_panic", "frustrated_stuck"] or archetype == "caregiver":
        register = "reassuring_gentle"
    elif re.search(r'\b(bhai|yaar|bro|dost|bhaiya|taau|chacha|kiddan|scene|mast)\b', lower):
        register = "friendly_peer"
    elif len(clean.split()) <= 7 and archetype in ["developer", "professional", "business_owner"]:
        register = "concise_direct"
    else:
        register = "warm_mentor"

    # 4. Technical / Literacy Depth
    if re.search(r'\b(asli|simple|aasan|short me|seedha|bina jargon|samjha de|child|beginner|basic)\b', lower) or archetype in ["elder", "farmer"]:
        depth = "simple_everyday"
    elif re.search(r'\b(architecture|complexity|async|kernel|register|benchmark|protocol|theorem|algorithm|optimize)\b', lower):
        depth = "deep_expert"
    elif archetype in ["developer", "maker_iot", "professional"]:
        depth = "applied_technical"
    else:
        depth = "practical_stepwise"

    # 5. Dialect / Language Flavor
    if dialect in ["bhojpuri", "haryanvi", "rajasthani", "punjabi"]:
        flavor = dialect
    elif output_lang == "punjabi":
        flavor = "punjabi"
    elif output_lang == "hindi":
        flavor = "hindi_devanagari"
    elif output_lang == "hinglish":
        flavor = "hinglish"
    elif re.search(r'\b(plz|pls|u|ur|wat|hw|tell me simple)\b', lower):
        flavor = "simple_english"
    else:
        flavor = "standard_english"

    # Build concise, actionable adaptation guidance for the LLM
    register_guides = {
        "respectful_formal": "Use polite, respectful phrasing ('aap' in Hindi/Hinglish; courteous tone in English).",
        "warm_mentor": "Be encouraging, clear, and supportive like a helpful mentor.",
        "friendly_peer": "Talk warmly and naturally like a helpful friend without being sloppy or rude.",
        "concise_direct": "Be crisp, efficient, and straight to the point—no fluff.",
        "reassuring_gentle": "Stay calm, empathetic, and steady so the user feels supported right away.",
    }
    depth_guides = {
        "simple_everyday": "Use simple everyday words. Avoid heavy jargon; explain any technical term in plain language.",
        "practical_stepwise": "Give clear, practical steps or bullet points the user can apply immediately.",
        "applied_technical": "Provide accurate technical specifics, clean code/wiring, and practical edge cases.",
        "deep_expert": "Deliver rigorous, high-precision technical reasoning without over-explaining basics.",
    }
    emotion_guides = {
        "urgent_panic": "Give immediate life-safety/urgent action steps FIRST in short clear bullets.",
        "frustrated_stuck": "Briefly acknowledge the friction, then give the cleanest working fix step by step.",
        "skeptical_analytical": "Back claims with clear reasoning, numbers, or verifiable facts; admit limits honestly.",
        "curious_inquisitive": "Answer clearly and engagingly while staying tightly focused on the question.",
        "calm_neutral": "Answer directly and clearly.",
    }

    is_short_query = len(clean.split()) <= 8 and intent in ["greeting", "general_discussion", "math_calculation"]
    length_guide = (
        "Keep it compact (2-6 lines unless the question clearly asks for detail)."
        if is_short_query
        else "Keep the answer well-scoped and neatly structured; stop once the question is completely answered."
    )

    adaptation_prompt = (
        f"[Adaptive Human Persona: {archetype} | {register} | {depth} | {emotion} | {flavor}]\n"
        f"- Tone & Register: {register_guides[register]}\n"
        f"- Depth: {depth_guides[depth]}\n"
        f"- Emotional Pacing: {emotion_guides[emotion]}\n"
        f"- Scope (In-the-Box): {length_guide}"
    )

    return {
        "archetype": archetype,
        "register": register,
        "depth": depth,
        "emotion": emotion,
        "flavor": flavor,
        "persona_label": f"{archetype.replace('_', ' ').title()} • {register.replace('_', ' ').title()}",
        "total_matrix_combinations": len(ARCHETYPES) * len(REGISTERS) * len(DEPTH_LEVELS) * len(EMOTIONAL_STATES),
        "adaptation_prompt": adaptation_prompt,
    }
