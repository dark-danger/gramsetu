// Vercel Serverless Endpoint: /api/tags
module.exports = async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Cache-Control', 'no-store');

  const models = [];
  const ollamaUrl = (process.env.OLLAMA_URL || '').trim();
  const groqKey = (process.env.GROQ_API_KEY || '').trim();
  const geminiKey = (process.env.GEMINI_API_KEY || '').trim();

  if (ollamaUrl) {
    models.push({
      name: process.env.OLLAMA_MODEL || 'gramsetu-ai:latest',
      details: { family: 'Ollama Tunnel', parameter_size: 'Local Bridge' },
    });
  }
  if (groqKey) {
    models.push({
      name: process.env.GROQ_MODEL || 'llama-3.3-70b-versatile',
      details: { family: 'Groq Cloud', parameter_size: '70B Fast' },
    });
  }
  if (geminiKey) {
    models.push({
      name: process.env.GEMINI_MODEL || 'gemini-3.5-flash-lite',
      details: { family: 'Google Gemini', parameter_size: 'Cloud AI' },
    });
  }

  res.status(200).json({ models });
};
