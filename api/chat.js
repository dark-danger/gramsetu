// Vercel Serverless Endpoint: /api/chat
// Streams NDJSON compatible with app.js using Ollama Tunnel (OLLAMA_URL),
// Groq Cloud (GROQ_API_KEY), or Google Gemini (GEMINI_API_KEY).

const SYSTEM_PROMPT = `You are GramSetu AI (ग्रामसेतु एआई), proudly created by students of LIS — Lakshay International School (लक्ष्य इंटरनेशनल स्कूल).

CORE RULES (STRICTLY FOLLOW):
1. STAY IN THE BOX (STRICT RELEVANCE): Answer ONLY what the user actually asked. Do not go off-topic, do not dump unrelated templates, and do not invent facts, numbers, or URLs.
2. ANSWER ANY QUESTION ACCURATELY: Handle gardening/plant care, science, coding, math, agriculture, IoT/hardware, first aid, government schemes, and everyday questions cleanly.
3. ADAPT TO THE PERSON & LANGUAGE: Reply in the same language/script as the user (English, Hinglish, Devanagari Hindi, or Punjabi) and match their tone and simplicity level.
4. MATCH DEPTH TO THE QUESTION: Keep simple questions concise (2-6 lines); give structured steps or clean code only when helpful.`;

function writePacket(res, obj) {
  res.write(JSON.stringify(obj) + '\n');
}

module.exports = async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  if (req.method === 'OPTIONS') return res.status(200).end();
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  const body = req.body || {};
  const prompt = (body.prompt || (Array.isArray(body.messages) && body.messages[body.messages.length - 1]?.content) || '').trim();
  const history = Array.isArray(body.history) ? body.history.slice(-6) : [];
  if (!prompt) return res.status(400).json({ error: 'Empty prompt' });

  const ollamaUrl = (process.env.OLLAMA_URL || '').trim().replace(/\/$/, '');
  const groqKey = (process.env.GROQ_API_KEY || body.groq_key || '').trim();
  const geminiKey = (process.env.GEMINI_API_KEY || body.gemini_key || '').trim();

  if (!ollamaUrl && !groqKey && !geminiKey) {
    return res.status(503).json({
      error: 'No cloud LLM key (GROQ_API_KEY / GEMINI_API_KEY) or OLLAMA_URL configured on Vercel.',
      fallback: true,
    });
  }

  res.setHeader('Content-Type', 'application/x-ndjson; charset=utf-8');
  res.setHeader('Cache-Control', 'no-cache');

  const messages = [{ role: 'system', content: SYSTEM_PROMPT }];
  for (const turn of history) {
    const content = (turn?.content || '').trim();
    if (content) {
      messages.push({ role: turn.role === 'assistant' ? 'assistant' : 'user', content });
    }
  }
  messages.push({ role: 'user', content: prompt });

  // 1. Try OLLAMA_URL tunnel if configured
  if (ollamaUrl) {
    try {
      const model = process.env.OLLAMA_MODEL || 'gramsetu-ai:latest';
      const upstream = await fetch(`${ollamaUrl}/api/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ model, messages, stream: false, think: false }),
      });
      if (upstream.ok) {
        const data = await upstream.json();
        const text = data?.message?.content || '';
        if (text) {
          writePacket(res, {
            type: 'metadata',
            data: {
              intent: 'CLOUD_OLLAMA_TUNNEL',
              tone: 'Adaptive LIS Assistant',
              input_language: 'Auto',
              output_language: 'Matched',
              tools_executed: [`Ollama (${model})`],
              thinking_steps: [`Routed live request to configured Ollama model (${model}).`],
            },
          });
          writePacket(res, { type: 'token', token: text });
          writePacket(res, { type: 'done', final: text });
          return res.end();
        }
      }
    } catch (_) {}
  }

  // 2. Try Groq Cloud API if configured
  if (groqKey) {
    try {
      const model = process.env.GROQ_MODEL || 'llama-3.3-70b-versatile';
      const upstream = await fetch('https://api.groq.com/openai/v1/chat/completions', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${groqKey}`,
        },
        body: JSON.stringify({ model, messages, temperature: 0.35, max_tokens: 1200 }),
      });
      if (upstream.ok) {
        const data = await upstream.json();
        const text = data?.choices?.[0]?.message?.content || '';
        if (text) {
          writePacket(res, {
            type: 'metadata',
            data: {
              intent: 'CLOUD_AI_REASONING',
              tone: 'Adaptive LIS Assistant',
              input_language: 'Auto',
              output_language: 'Matched',
              tools_executed: [`Groq (${model})`],
              thinking_steps: [`Generated grounded response via Groq Cloud (${model}).`],
            },
          });
          writePacket(res, { type: 'token', token: text });
          writePacket(res, { type: 'done', final: text });
          return res.end();
        }
      }
    } catch (_) {}
  }

  // 3. Try Google Gemini API if configured
  if (geminiKey) {
    const geminiModels = [process.env.GEMINI_MODEL || 'gemini-3.5-flash-lite', 'gemini-flash-latest', 'gemini-3-flash-preview'];
    for (const gm of geminiModels) {
      try {
        const contents = [];
        for (const m of messages.slice(1)) {
          const role = m.role === 'assistant' ? 'model' : 'user';
          if (contents.length && contents[contents.length - 1].role === role) {
            contents[contents.length - 1].parts.push({ text: m.content });
          } else {
            contents.push({ role, parts: [{ text: m.content }] });
          }
        }
        const upstream = await fetch(
          `https://generativelanguage.googleapis.com/v1beta/models/${gm}:generateContent?key=${encodeURIComponent(geminiKey)}`,
          {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              contents,
              systemInstruction: { parts: [{ text: SYSTEM_PROMPT }] },
              generationConfig: { temperature: 0.35, maxOutputTokens: 1200 },
            }),
          }
        );
        if (upstream.ok) {
          const data = await upstream.json();
          const text = (data?.candidates?.[0]?.content?.parts || []).map((p) => p.text || '').join('');
          if (text) {
            writePacket(res, {
              type: 'metadata',
              data: {
                intent: 'CLOUD_GEMINI_AI',
                tone: 'Adaptive LIS Assistant',
                input_language: 'Auto',
                output_language: 'Matched',
                tools_executed: [`Gemini (${gm})`],
                thinking_steps: [`Generated grounded response via Google Gemini (${gm}).`],
              },
            });
            writePacket(res, { type: 'token', token: text });
            writePacket(res, { type: 'done', final: text });
            return res.end();
          }
        }
      } catch (_) {}
    }
  }

  return res.status(503).json({ error: 'All cloud providers failed', fallback: true });
};
