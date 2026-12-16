"""
GramSetu AI - Local Ollama Client
Manages streaming & non-streaming communication with local Ollama instance,
automatic model fallback, and Ollama daemon auto-start support.
"""
import json
import os
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from core.config import OLLAMA_URL, OLLAMA_MODEL, OLLAMA_FALLBACK_MODELS


def get_installed_ollama_models(timeout: float = 2.0) -> list:
    """Return list of installed model dicts from local Ollama /api/tags."""
    try:
        req = urllib.request.Request(f"{OLLAMA_URL}/api/tags")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("models", [])
    except Exception:
        return []


def ensure_ollama_running(wait_seconds: float = 5.0) -> bool:
    """Check if Ollama is reachable; if not and binary exists, start `ollama serve`."""
    if get_installed_ollama_models(timeout=1.5):
        return True
    try:
        req = urllib.request.Request(f"{OLLAMA_URL}/api/tags")
        with urllib.request.urlopen(req, timeout=1.5):
            return True
    except Exception:
        pass

    ollama_bin = shutil.which("ollama") or "/Users/yash/.local/bin/ollama"
    if not ollama_bin or not os.path.exists(ollama_bin):
        return False

    try:
        subprocess.Popen(
            [ollama_bin, "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        deadline = time.time() + wait_seconds
        while time.time() < deadline:
            try:
                req = urllib.request.Request(f"{OLLAMA_URL}/api/tags")
                with urllib.request.urlopen(req, timeout=1.0):
                    return True
            except Exception:
                time.sleep(0.4)
    except Exception:
        return False
    return False


def resolve_best_ollama_model(requested_model: str = None) -> str:
    """Resolve requested model or pick best available installed Ollama model."""
    installed = [m.get("name", "") for m in get_installed_ollama_models()]
    if requested_model and requested_model not in ("offline", "auto") and "gemini" not in requested_model.lower():
        if not installed or requested_model in installed or f"{requested_model}:latest" in installed:
            return requested_model

    for candidate in OLLAMA_FALLBACK_MODELS:
        if candidate in installed or f"{candidate}:latest" in installed:
            return candidate
    if installed:
        return installed[0]
    return OLLAMA_MODEL


def stream_chat_from_ollama(messages: list, model: str = None, max_tokens: int = None, temperature: float = 0.32):
    """
    Generator yielding response token strings from local Ollama /api/chat.
    Disables hidden reasoning output on thinking-capable models (e.g. qwen3.5)
    for fast, direct, in-the-box responses.
    """
    ensure_ollama_running(wait_seconds=4.0)
    target_model = resolve_best_ollama_model(model)
    url = f"{OLLAMA_URL}/api/chat"
    predict_tokens = max_tokens if max_tokens else 1400

    payload = {
        "model": target_model,
        "messages": messages,
        "stream": True,
        "think": False,
        "keep_alive": "15m",
        "options": {
            "temperature": temperature,
            "top_p": 0.88,
            "top_k": 20,
            "repeat_penalty": 1.15,
            "num_ctx": 4096,
            "num_predict": predict_tokens,
            "stop": ["<|im_end|>", "<|im_start|>", "<|endoftext|>"]
        }
    }

    def _open_stream(body_dict: dict):
        data = json.dumps(body_dict).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        return urllib.request.urlopen(req, timeout=120)

    try:
        try:
            resp = _open_stream(payload)
        except urllib.error.HTTPError as http_err:
            # Older non-thinking models may reject `think` flag with 400
            if http_err.code == 400:
                payload.pop("think", None)
                resp = _open_stream(payload)
            else:
                raise

        with resp:
            for line in resp:
                if line:
                    try:
                        chunk = json.loads(line.decode("utf-8"))
                        token = chunk.get("message", {}).get("content", "")
                        if token:
                            yield token
                    except Exception:
                        pass
    except Exception as e:
        yield f"\n[Ollama local bridge error: {str(e)}. Running with local verified database.]"


def generate_chat_sync(messages: list, model: str = None) -> str:
    tokens = list(stream_chat_from_ollama(messages, model=model))
    return "".join(tokens)
