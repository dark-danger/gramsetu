// Vercel Serverless Endpoint: /api/config
module.exports = async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Cache-Control', 'no-store');

  const groqKey = (process.env.GROQ_API_KEY || '').trim();
  const geminiKey = (process.env.GEMINI_API_KEY || '').trim();
  const ollamaUrl = (process.env.OLLAMA_URL || '').trim();

  let defaultModel = 'offline';
  if (ollamaUrl) defaultModel = process.env.OLLAMA_MODEL || 'gramsetu-ai:latest';
  else if (groqKey) defaultModel = process.env.GROQ_MODEL || 'llama-3.3-70b-versatile';
  else if (geminiKey) defaultModel = process.env.GEMINI_MODEL || 'gemini-3.5-flash-lite';

  res.status(200).json({
    status: 'ok',
    runtime: 'vercel',
    default_model: defaultModel,
    ollama_available: Boolean(ollamaUrl),
    groq_available: Boolean(groqKey),
    gemini_available: Boolean(geminiKey),
    gemini_model: process.env.GEMINI_MODEL || 'gemini-3.5-flash-lite',
  });
};
