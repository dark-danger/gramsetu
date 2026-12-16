"""
GramSetu AI - Adaptive Persona & In-the-Box Reasoning Prompt Builder
Delivers grounded, tightly scoped ("in-the-box"), human-adaptive responses across all topics.
"""

import re


def build_messages_for_ollama(routing_info: dict, recent_history: list) -> list:
    out_lang = routing_info.get("output_language", "english")
    tone_style = routing_info.get("style_prompt", "")
    memories = routing_info.get("relevant_memories", {})
    tool_results = routing_info.get("tool_results", [])
    intent = routing_info.get("intent", "general_discussion")
    raw_prompt = routing_info.get("original_prompt", "")
    persona = routing_info.get("persona", {})
    clean_lower = raw_prompt.lower()

    is_greeting = intent == "greeting" or bool(
        re.search(r'^(hi|hello|hey|namaste|pranam|ram ram|sat sri akal|kya haal|kese ho|kaise ho)\b', clean_lower)
    )

    # 1. Language & Dialect Directive
    if out_lang == "hinglish":
        lang_rule = (
            "LANGUAGE: Reply in natural, clear Conversational Hinglish (Roman Hindi). "
            "Keep technical, code, chemical, and medical terms in standard English."
        )
    elif out_lang == "hindi":
        lang_rule = (
            "LANGUAGE: स्पष्ट, सरल और स्वाभाविक देवनागरी हिंदी में उत्तर दें। "
            "दवाइयों, रसायनों या तकनीकी शब्दों के अंग्रेजी नाम कोष्ठक में लिखें।"
        )
    elif out_lang == "punjabi":
        lang_rule = (
            "LANGUAGE: Reply strictly in polite, natural Punjabi (Gurmukhi script ਪੰਜਾਬੀ)."
        )
    else:
        lang_rule = "LANGUAGE: Reply in clear, natural, well-structured English."

    # 2. Strict "In-the-Box" Grounding & Scope Discipline
    if is_greeting:
        scope_rule = (
            "IN-THE-BOX MODE (GREETING):\n"
            "• Reply warmly in 1-2 short sentences matching the user's personality and ask how you can help."
        )
    else:
        scope_rule = (
            "IN-THE-BOX MODE (STRICT FOCUS & ZERO DRIFT):\n"
            "1. ANSWER ONLY WHAT WAS ASKED: Stay strictly inside the user's question. Do NOT go off-topic, invent unrelated sections, or pad with robotic filler.\n"
            "2. MATCH COMPLEXITY TO THE QUESTION: Give a crisp 2-5 line answer for simple factual/everyday questions; give clean numbered steps or code only when the task requires it.\n"
            "3. GENERAL & DOMAIN COVERAGE: Whether the question is about daily life, science, history, coding, math, farming, business, hardware, or health, answer it directly and accurately.\n"
            "4. NO HALLUCINATION: Never invent fake facts, URLs, APIs, or chemical dosages. If a key detail is missing or uncertain, say so briefly."
        )

    # 3. Task-Specific Focus
    task_map = {
        "simple_transformation": "TASK: Output the exact requested translation or text transformation cleanly.",
        "coding_technical": "TASK [Software/Coding]: Give clean, working code and a concise explanation of how it works.",
        "tech_hardware": "TASK [IoT/Hardware]: Provide exact pin connections (VCC, GND, GPIO), voltage safety, and clean working code.",
        "agriculture": "TASK [Agriculture]: Give practical seed rate, fertilizer schedule, or pest/disease dosage tailored to the user's crop, land, and soil.",
        "medical": "TASK [First Aid & Health]: Put immediate safe action steps and red-flag warnings first, with a clear doctor consultation note.",
        "first_aid": "TASK [First Aid & Health]: Put immediate safe action steps and red-flag warnings first, with a clear doctor consultation note.",
        "pharmaceutical": "TASK [Medicine Info]: Explain usage, standard precautions, and advise consulting a qualified doctor/pharmacist.",
        "government_scheme": "TASK [Govt Schemes]: State eligibility, exact benefit, required documents, and official portal concisely.",
        "math_calculation": "TASK [Math/Conversion]: Show the exact calculation steps and final result clearly.",
    }
    intent_rule = task_map.get(
        intent,
        "TASK: Give a direct, accurate, helpful answer tailored to the user's exact question and context."
    )

    # 4. Adaptive Persona + Memory + Verified Ground Truth
    persona_str = persona.get("adaptation_prompt", "")
    tone_line = f"TONE NOTE: {tone_style}" if tone_style else ""
    mem_parts = [f"{k}: {v}" for k, v in memories.items()]
    mem_str = f"\n[User Profile Context: {', '.join(mem_parts)}]" if mem_parts else ""

    lora_info = routing_info.get("lora_adapter", {})
    lora_str = f"\n{lora_info['adapter_context_str']}" if lora_info.get("adapter_context_str") else ""

    tool_str = ""
    if tool_results:
        tool_blocks = [f"--- {t['tool_name']} ---\n{t['result']}" for t in tool_results]
        tool_str = (
            "\n\n[Verified Reference Context — use ONLY the parts directly relevant to the user's question. "
            "CRITICAL: Keep all calculated numbers, dosages, and units EXACT as given here; never re-multiply or alter them]:\n"
            + "\n\n".join(tool_blocks)
        )

    system_prompt = "\n\n".join(
        part for part in [
            "You are GramSetu AI (ग्रामसेतु एआई), proudly created by students of LIS — Lakshay International School (लक्ष्य इंटरनेशनल स्कूल) — an intelligent, grounded, human-aware AI assistant.",
            scope_rule,
            lang_rule,
            intent_rule,
            persona_str,
            tone_line,
            (
                "CONVERSATIONAL CONTINUITY: Focus strictly on the latest user message. "
                "Only reference earlier messages if the latest message explicitly continues that same topic; "
                "never repeat or drift back to an older question."
            ),
            f"{lora_str}{mem_str}{tool_str}".strip(),
        ] if part and part.strip()
    )

    messages = [{"role": "system", "content": system_prompt}]

    for turn in recent_history[-6:]:
        content = (turn.get("content") or "").strip()
        if content:
            messages.append({
                "role": turn.get("role", "user"),
                "content": content,
            })

    messages.append({
        "role": "user",
        "content": routing_info.get("resolved_prompt", raw_prompt),
    })

    return messages
