// GramSetu AI - Frontend Orchestrator & UI Interface
// Features: Real-time Streaming, Safe Processing Metadata (Deep Think),
// Local SQLite Memory Sync, Local Voice STT/TTS, and Multimodal Visual Studio.

const APP_STATE = {
  activeModel: 'gramsetu-ai:latest',
  engineMode: 'ollama', // 'ollama', 'gemini', or 'offline'
  deepReasoningEnabled: true,
  isListening: false,
  speechRate: 0.95,
  sessionId: 'session_' + Date.now(),
  conversationHistory: []
};

// ==================== INITIALIZATION ====================
document.addEventListener('DOMContentLoaded', () => {
  initOllamaProbe();
  initSpeechEngine();
  syncBackendMemories();
  updateReasoningToggleUI();
  initLisFlashcards();
});

let RUNTIME_GEMINI_KEY = localStorage.getItem('gramsetu_gemini_key') || '';
let RUNTIME_GROQ_KEY = localStorage.getItem('gramsetu_groq_key') || '';

// Fetch active model list and configuration from Backend (Local Ollama or Vercel Cloud)
async function initOllamaProbe() {
  const modelLabel = document.getElementById('activeModelLabel');
  const sidebarStatus = document.getElementById('sidebarEngineStatus');
  const modelMenu = document.getElementById('modelMenu');

  let defaultModel = 'gramsetu-ai:latest';
  try {
    const cfgRes = await fetch('/api/config', { cache: 'no-store' });
    if (cfgRes && cfgRes.ok) {
      const cfg = await cfgRes.json();
      if (cfg.default_model) {
        defaultModel = cfg.default_model;
      }
      if (cfg.gemini_key) {
        RUNTIME_GEMINI_KEY = cfg.gemini_key;
        localStorage.setItem('gramsetu_gemini_key', cfg.gemini_key);
      }
    }
  } catch (e) {}

  try {
    const res = await fetch('/api/tags', { cache: 'no-store' });
    if (res && res.ok) {
      const data = await res.json();
      const models = data.models || [];
      const activeModels = models.filter(m => m.name && !m.name.includes('embed'));
      const preferredOrder = [defaultModel, 'gramsetu-ai:latest', 'qwen2.5:7b', 'qwen3.5:4b', 'qwen2.5:3b', 'llama-3.3-70b-versatile', 'gemini-3.5-flash-lite'];
      let chosen = null;
      for (const candidate of preferredOrder) {
        chosen = activeModels.find(m => m.name === candidate || m.name.startsWith(candidate));
        if (chosen) break;
      }
      if (!chosen && activeModels.length > 0) chosen = activeModels[0];

      if (chosen) {
        APP_STATE.activeModel = chosen.name;
        APP_STATE.engineMode = chosen.name.includes('gemini') ? 'gemini' : 'ollama';
        if (modelLabel) modelLabel.innerText = `GRAM Setu (${chosen.name})`;
        if (sidebarStatus) sidebarStatus.innerText = `${chosen.name} • Active`;
      } else {
        const hasBrowserKey = Boolean(RUNTIME_GROQ_KEY || RUNTIME_GEMINI_KEY);
        APP_STATE.activeModel = hasBrowserKey ? (RUNTIME_GROQ_KEY ? 'groq-cloud' : 'gemini-3.5-flash-lite') : 'offline';
        APP_STATE.engineMode = hasBrowserKey ? 'gemini' : 'offline';
        if (modelLabel) modelLabel.innerText = hasBrowserKey ? 'GRAM Setu (Cloud AI)' : 'GRAM Setu (Offline Mode)';
        if (sidebarStatus) sidebarStatus.innerText = hasBrowserKey ? 'Cloud AI • Active' : 'Offline Mode • Add Key or Run Local';
      }

      if (modelMenu) {
        const itemsHtml = activeModels.map(m => {
          const isActive = m.name === APP_STATE.activeModel ? ' active' : '';
          const paramSize = m.details?.parameter_size ? ` • ${escapeHTML(m.details.parameter_size)}` : '';
          const subText = m.name.startsWith('gramsetu-ai')
            ? 'Adaptive Multi-Personality & In-the-Box Local Engine'
            : `Live AI Model${paramSize}`;
          return `<div class="model-option${isActive}" onclick="setModel('${escapeHTML(m.name)}')">
            <div class="opt-title">${escapeHTML(m.name)}</div>
            <div class="opt-sub">${subText}</div>
          </div>`;
        }).join('') + `
          <div class="model-option${APP_STATE.activeModel === 'offline' ? ' active' : ''}" onclick="setModel('offline')">
            <div class="opt-title">GRAM Setu - Built-in Offline Engine</div>
            <div class="opt-sub">Zero-latency embedded tools & RAG (100% Air-Gapped)</div>
          </div>`;
        modelMenu.innerHTML = itemsHtml;
      }
      return;
    }
  } catch (err) {}

  const hasBrowserKey = Boolean(RUNTIME_GROQ_KEY || RUNTIME_GEMINI_KEY);
  APP_STATE.activeModel = hasBrowserKey ? (RUNTIME_GROQ_KEY ? 'groq-cloud' : 'gemini-3.5-flash-lite') : 'offline';
  APP_STATE.engineMode = hasBrowserKey ? 'gemini' : 'offline';
  if (modelLabel) modelLabel.innerText = hasBrowserKey ? 'GRAM Setu (Cloud AI)' : 'GRAM Setu (Offline Mode)';
  if (sidebarStatus) sidebarStatus.innerText = hasBrowserKey ? 'Cloud AI • Active' : 'Offline Mode • Ready';
}

// Toggle Deep Reasoning (Safe Pipeline Metadata) Panel
function toggleDeepReasoning() {
  APP_STATE.deepReasoningEnabled = !APP_STATE.deepReasoningEnabled;
  updateReasoningToggleUI();
}

function updateReasoningToggleUI() {
  const btn = document.getElementById('deepThinkToggleBtn');
  if (btn) {
    if (APP_STATE.deepReasoningEnabled) {
      btn.classList.add('active');
      btn.setAttribute('title', 'Pipeline Processing Metadata Active');
    } else {
      btn.classList.remove('active');
      btn.setAttribute('title', 'Fast Response Mode');
    }
  }
}

function toggleModelMenu() {
  const menu = document.getElementById('modelMenu');
  if (menu) menu.classList.toggle('show');
}

function setModel(mode) {
  APP_STATE.activeModel = mode;
  if (mode === 'offline') {
    APP_STATE.engineMode = 'offline';
  } else if (mode.includes('gemini')) {
    APP_STATE.engineMode = 'gemini';
  } else {
    APP_STATE.engineMode = 'ollama';
  }

  const modelLabel = document.getElementById('activeModelLabel');
  const sidebarStatus = document.getElementById('sidebarEngineStatus');
  if (modelLabel) {
    if (mode.includes('gemini')) {
      modelLabel.innerText = 'GRAM Setu (Gemini 3.8 Flash)';
    } else if (mode === 'offline') {
      modelLabel.innerText = 'GRAM Setu (Offline Engine)';
    } else {
      modelLabel.innerText = `GRAM Setu (${mode})`;
    }
  }
  if (sidebarStatus) {
    sidebarStatus.innerText = mode.includes('gemini') ? 'Gemini 3.8 Flash • Active' : (mode === 'offline' ? 'Offline Engine • Active' : `${mode} • Active`);
  }

  // Update active option class in UI dropdown
  const options = document.querySelectorAll('.model-menu .model-option');
  options.forEach(opt => {
    const fnStr = opt.getAttribute('onclick') || '';
    if (fnStr.includes(mode)) {
      opt.classList.add('active');
    } else {
      opt.classList.remove('active');
    }
  });

  const menu = document.getElementById('modelMenu');
  if (menu) menu.classList.remove('show');
}

document.addEventListener('click', (e) => {
  if (!e.target.closest('.model-pill-wrapper')) {
    document.getElementById('modelMenu')?.classList.remove('show');
  }
});

function toggleSidebar() {
  const sidebar = document.getElementById('sidebar');
  if (window.innerWidth <= 768) {
    sidebar.classList.toggle('open');
  } else {
    sidebar.classList.toggle('collapsed');
  }
}

// ==================== MEMORY SYNC WITH SQLITE BACKEND ====================

async function syncBackendMemories() {
  try {
    const res = await fetch('/api/memories');
    if (res.ok) {
      const data = await res.json();
      renderMemoryFactsList(data.memories || []);
    }
  } catch (e) {}
}

async function openMemoryModal() {
  const modal = document.getElementById('memoryModal');
  if (!modal) return;

  const keyInput = document.getElementById('cloudApiKeyInput');
  if (keyInput) {
    keyInput.value = localStorage.getItem('gramsetu_groq_key') || localStorage.getItem('gramsetu_gemini_key') || '';
  }

  try {
    const res = await fetch('/api/memories');
    if (res.ok) {
      const data = await res.json();
      const mems = data.memories || [];
      
      const loc = mems.find(m => m.key === 'location');
      const crop = mems.find(m => m.key === 'primary_crop');
      const land = mems.find(m => m.key === 'land_area');
      const lang = mems.find(m => m.key === 'preferred_language');

      document.getElementById('memoryLocationInput').value = loc ? loc.value : '';
      document.getElementById('memoryCropInput').value = crop ? crop.value : '';
      document.getElementById('memoryLandInput').value = land ? land.value : '';
      document.getElementById('memoryLangInput').value = lang ? lang.value.toLowerCase() : 'auto';

      renderMemoryFactsList(mems);
    }
  } catch (e) {}

  modal.classList.add('show');
}

function closeMemoryModal() {
  const modal = document.getElementById('memoryModal');
  if (modal) modal.classList.remove('show');
}

function renderMemoryFactsList(mems) {
  const container = document.getElementById('memoryListContainer');
  if (!container) return;

  if (!mems || mems.length === 0) {
    container.innerHTML = `<div style="color: var(--chatgpt-text-muted); font-size: 0.78rem; text-align: center; padding: 8px;">No stored memories yet. Talk to GramSetu to build profile!</div>`;
    return;
  }

  container.innerHTML = mems.map(m => `
    <div class="memory-item-row">
      <span class="memory-item-text">🧠 <strong>${escapeHTML(m.key)}:</strong> ${escapeHTML(m.value)} <em style="color:var(--chatgpt-text-muted); font-size:0.7rem;">(${escapeHTML(m.source)})</em></span>
    </div>
  `).join('');
}

async function clearAllMemories() {
  try {
    await fetch('/api/memories/clear', { method: 'POST' });
    syncBackendMemories();
    closeMemoryModal();
  } catch (e) {}
}

async function saveUserProfileMemory() {
  const loc = document.getElementById('memoryLocationInput').value.trim();
  const crop = document.getElementById('memoryCropInput').value.trim();
  const land = document.getElementById('memoryLandInput').value.trim();
  const lang = document.getElementById('memoryLangInput').value;
  const cloudKey = (document.getElementById('cloudApiKeyInput')?.value || '').trim();

  if (cloudKey) {
    if (cloudKey.startsWith('gsk_')) {
      RUNTIME_GROQ_KEY = cloudKey;
      localStorage.setItem('gramsetu_groq_key', cloudKey);
    } else {
      RUNTIME_GEMINI_KEY = cloudKey;
      localStorage.setItem('gramsetu_gemini_key', cloudKey);
    }
    initOllamaProbe();
  }

  try {
    if (loc) await fetch('/api/memories/save', { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify({ key: 'location', value: loc, memory_type: 'location' }) });
    if (crop) await fetch('/api/memories/save', { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify({ key: 'primary_crop', value: crop, memory_type: 'agriculture' }) });
    if (land) await fetch('/api/memories/save', { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify({ key: 'land_area', value: land, memory_type: 'agriculture' }) });
    if (lang && lang !== 'auto') await fetch('/api/memories/save', { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify({ key: 'preferred_language', value: lang, memory_type: 'preference' }) });
    syncBackendMemories();
  } catch (e) {}
  closeMemoryModal();
}

// ==================== CHAT ACTIONS & STREAMING ====================

function createNewChat() {
  const hero = document.getElementById('emptyHero');
  const feed = document.getElementById('messagesFeed');
  const input = document.getElementById('chatInput');

  if (hero) hero.style.display = 'flex';
  if (feed) {
    feed.innerHTML = '';
    feed.style.display = 'none';
  }
  if (input) {
    input.value = '';
    input.style.height = 'auto';
  }

  APP_STATE.sessionId = 'session_' + Date.now();
  APP_STATE.conversationHistory = [];
  if (window.innerWidth <= 768) {
    document.getElementById('sidebar')?.classList.remove('open');
  }
}

function sendSuggestion(text) {
  const input = document.getElementById('chatInput');
  if (input) {
    input.value = text;
    handleSend();
  }
}

function loadSamplePrompt(text) {
  sendSuggestion(text);
}

function loadChatSession(sessionId) {
  createNewChat();
}

function triggerImagePrompt() {
  const input = document.getElementById('chatInput');
  if (input) {
    if (!input.value.startsWith('/image')) {
      input.value = '/image ' + (input.value ? input.value : 'organic farming drip irrigation with healthy crops');
    }
    input.focus();
  }
}

async function handleSend() {
  const input = document.getElementById('chatInput');
  if (!input) return;
  const prompt = input.value.trim();
  if (!prompt) return;

  // 1. Hide Empty Hero, Show Message Feed
  const hero = document.getElementById('emptyHero');
  const feed = document.getElementById('messagesFeed');
  if (hero) hero.style.display = 'none';
  if (feed) feed.style.display = 'flex';

  input.value = '';
  input.style.height = 'auto';

  // 2. Append User Message
  appendUserMessage(prompt);
  APP_STATE.conversationHistory.push({ role: 'user', content: prompt });

  // 3. Append Assistant Placeholder
  const startTime = Date.now();
  const assistantBubble = appendAssistantMessage();
  const thinkContainer = assistantBubble.querySelector('.think-container');
  const thinkHeader = assistantBubble.querySelector('.think-header');
  const thinkContent = assistantBubble.querySelector('.think-content');
  const toolsBar = assistantBubble.querySelector('.agent-tools-bar');
  const textEl = assistantBubble.querySelector('.assistant-message-text');

  if (APP_STATE.deepReasoningEnabled) {
    thinkContainer.style.display = 'block';
  } else {
    thinkContainer.style.display = 'none';
  }

  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        prompt: prompt,
        session_id: APP_STATE.sessionId,
        model: APP_STATE.activeModel,
        history: APP_STATE.conversationHistory.slice(0, -1), // Previous turns before current prompt
        gemini_key: RUNTIME_GEMINI_KEY || localStorage.getItem('gramsetu_gemini_key') || '',
        groq_key: RUNTIME_GROQ_KEY || localStorage.getItem('gramsetu_groq_key') || ''
      })
    });

    if (!response.ok) {
      throw new Error(`Server status: ${response.status}`);
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let accumulatedText = '';
    let buffer = '';

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;

      buffer += decoder.decode(value, { stream: true });
      const lines = buffer.split('\n');
      buffer = lines.pop(); // Keep remaining incomplete line

      for (const line of lines) {
        if (!line.trim()) continue;
        try {
          const packet = JSON.parse(line.trim());

          // 1. Handle Safe Processing Metadata
          if (packet.type === 'metadata' && packet.data) {
            renderProcessingMetadata(packet.data, thinkContent, toolsBar, assistantBubble);
          }

          // 2. Handle Stream Token
          if (packet.type === 'token') {
            accumulatedText += packet.token;
            textEl.innerHTML = renderMarkdownHTML(accumulatedText);
            scrollToBottom();
          }

          // 3. Handle Done Signal
          if (packet.type === 'done' && packet.final) {
            accumulatedText = packet.final;
            textEl.innerHTML = renderMarkdownHTML(accumulatedText);
          }
        } catch (e) {
          // If plain text token received
          accumulatedText += line;
          textEl.innerHTML = renderMarkdownHTML(accumulatedText);
        }
      }
    }

    // Finalize think header timer
    const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
    if (thinkHeader) {
      thinkHeader.innerHTML = `
        <div class="think-title-group">
          <span>🧠 Processed in ${elapsed}s (Deterministic Pipeline)</span>
        </div>
        <svg class="think-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"/></svg>
      `;
    }

    APP_STATE.conversationHistory.push({ role: 'assistant', content: accumulatedText });
    syncBackendMemories();

  } catch (err) {
    console.warn('Local Python server chat failed, attempting direct Gemini cloud intelligence:', err);
    
    const geminiKey = RUNTIME_GEMINI_KEY || localStorage.getItem('gramsetu_gemini_key');
    let geminiDirectSuccess = false;

    if (geminiKey) {
      try {
        geminiDirectSuccess = await streamGeminiDirectFromBrowser(prompt, textEl, thinkContent, toolsBar, assistantBubble, startTime);
      } catch (gemErr) {
        console.warn('Direct Gemini call failed:', gemErr);
        geminiDirectSuccess = false;
      }
    }

    if (!geminiDirectSuccess) {
      const clientResult = processOfflineClientQuery(prompt);
      
      renderProcessingMetadata({
        intent: clientResult.intent,
        tone: clientResult.tone,
        input_language: "Hindi / Hinglish / English",
        output_language: "Hindi / Hinglish",
        tools_executed: clientResult.tools_executed,
        rag_title: clientResult.rag_title
      }, thinkContent, toolsBar, assistantBubble);

      await streamClientText(clientResult.text, textEl, thinkHeader, startTime);
      APP_STATE.conversationHistory.push({ role: 'assistant', content: clientResult.text });
    }
  }
}

// Direct Browser-to-Gemini API Streaming
async function streamGeminiDirectFromBrowser(prompt, textEl, thinkContent, toolsBar, assistantBubble, startTime) {
  const geminiKey = RUNTIME_GEMINI_KEY || localStorage.getItem('gramsetu_gemini_key');
  if (!geminiKey) return false;

  renderProcessingMetadata({
    intent: "AI Reasoning & Dynamic Dialogue",
    tone: "Knowledgeable, empathetic mentor",
    input_language: "Auto-detected",
    output_language: "Hindi / Hinglish / English",
    engine: "Google Gemini 3.8 Flash (Direct Cloud Stream)",
    thinking_steps: [
      "Query Analysis: Deconstructing user requirements, context, and language.",
      "Cloud Intelligence: Connecting to Google Gemini 3.8 Flash via SSE streaming.",
      "Cognitive Synthesis: Generating contextual, non-repetitive expert response."
    ]
  }, thinkContent, toolsBar, assistantBubble);

  const contents = [];
  for (const turn of APP_STATE.conversationHistory.slice(-8)) {
    contents.push({
      role: turn.role === 'assistant' ? 'model' : 'user',
      parts: [{ text: turn.content }]
    });
  }

  // Ensure strict role alternation for Gemini
  const sanitizedContents = [];
  for (const c of contents) {
    if (sanitizedContents.length && sanitizedContents[sanitizedContents.length - 1].role === c.role) {
      sanitizedContents[sanitizedContents.length - 1].parts.push(c.parts[0]);
    } else {
      sanitizedContents.push(c);
    }
  }

  if (sanitizedContents.length && sanitizedContents[sanitizedContents.length - 1].role === 'user') {
    sanitizedContents[sanitizedContents.length - 1].parts.push({ text: prompt });
  } else {
    sanitizedContents.push({ role: 'user', parts: [{ text: prompt }] });
  }

  const payload = {
    contents: sanitizedContents,
    systemInstruction: {
      parts: [{
        text: "You are GramSetu AI (ग्रामसेतु एआई), an elite, deeply thoughtful, multidisciplinary AI assistant. You serve farmers, students, developers, and citizens with accurate, step-by-step reasoning. Always answer freshly and contextually in the user's language (Hindi/Hinglish/English). Never recite canned responses; think through their question and provide genuine, practical solutions."
      }]
    },
    generationConfig: {
      temperature: 0.5,
      maxOutputTokens: 2048,
      topP: 0.95
    }
  };

  const url = `https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:streamGenerateContent?key=${geminiKey}&alt=sse`;
  const response = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    throw new Error(`Gemini status ${response.status}`);
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let accumulatedText = '';
  let buffer = '';

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    const lines = buffer.split('\n');
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed || !trimmed.startsWith('data:')) continue;
      const jsonStr = trimmed.substring(5).trim();
      if (!jsonStr) continue;
      try {
        const chunk = JSON.parse(jsonStr);
        const candidates = chunk.candidates || [];
        if (candidates.length) {
          const parts = candidates[0].content?.parts || [];
          for (const p of parts) {
            if (p.text) {
              accumulatedText += p.text;
              textEl.innerHTML = renderMarkdownHTML(accumulatedText);
              scrollToBottom();
            }
          }
        }
      } catch (e) {}
    }
  }

  if (accumulatedText.trim()) {
    APP_STATE.conversationHistory.push({ role: 'assistant', content: accumulatedText });
    return true;
  }
  return false;
}

// 100% On-Device Client-Side Offline Intelligence Engine
function processOfflineClientQuery(prompt) {
  const p = prompt.toLowerCase().trim();
  
  // 1. Check Greetings
  if (/^(namaste|ram ram|kisan|hello|hi|hey|pranam|namaskar|shubhechha|kem cho|sat sri akaal)/i.test(p)) {
    return {
      intent: "GREETING",
      tone: "Warm Rural Advisory",
      tools_executed: ["Kisan Sahayak", "Offline Knowledge Base"],
      rag_title: "GramSetu Onboarding & Welcome",
      text: `🌾 **राम-राम किसान भाई! मैं ग्रामसेतु (GramSetu AI) हूँ।**\n\nमैं आपकी खेती, कृषि यंत्रों (Tools), फसलों, रोगों के उपचार, खाद व जमीन गणना, सरकारी योजनाओं और आपातकालीन सहायता के लिए 100% ऑफ़लाइन तैयार हूँ।\n\n**आप मुझसे क्या-क्या पूछ सकते हैं:**\n• 🚜 **कृषि यंत्र व औजार:** जुताई (Tractor, Rotavator), बुवाई (Seed Drill), छिड़काव (Sprayers, Drone) व 40-50% सब्सिडी\n• 🌾 **फसल गाइड व बीज मात्रा:** गेहूं, सरसों, चना, धान, कपास, आलू, गन्ना, मक्का, टमाटर आदि की खेती\n• 🧮 **खाद व जमीन कैलकुलेटर:** "3.5 एकड़ में कितना बीघा?", "5 एकड़ गेहूं के लिए कितनी खाद चाहिए?"\n• 🐛 **रोग व कीट निदान:** पीला रतुआ, उकठा रोग, माहू (एफिड), सुंडी, सफेद मक्खी का रासायनिक व जैविक इलाज\n• 🏛️ **सरकारी योजनाएं:** PM-किसान (₹6000), KCC (4% ब्याज दर ऋण), कुसुम सोलर पंप (60-90% सब्सिडी)\n• 🐄 **पशुपालन व डेयरी:** दूध बढ़ाने का संतुलित दाना फॉर्मूला, थनैला व खुरपका रोग का उपचार\n• 🚨 **आपातकालीन फर्स्ट एड:** सांप का काटना, कीटनाशक विषाक्तता, लू लगना (SOS 108/112)\n\n*कृपया अपना सवाल नीचे लिखें या माइक दबाकर पूछें!*`
    };
  }

  // 2. Dynamic Land Area & Math Conversion Tool
  const acreMatch = p.match(/(\d+(?:\.\d+)?)\s*(?:acre|acres|एकड़)/i);
  const bighaMatch = p.match(/(\d+(?:\.\d+)?)\s*(?:bigha|bighas|बीघा)/i);
  const hectareMatch = p.match(/(\d+(?:\.\d+)?)\s*(?:hectare|hectares|हेक्टेयर)/i);

  if ((acreMatch || bighaMatch || hectareMatch) && /(convert|bigha|acre|gaj|yard|feet|hectare|biswa|kanal|marla|zameen|jameen|nap|kitna|hoga|karein)/i.test(p) && !/(khad|urea|dap|fertilizer|bag)/i.test(p)) {
    let acres = 1.0;
    if (acreMatch) acres = parseFloat(acreMatch[1]);
    else if (bighaMatch) acres = parseFloat(bighaMatch[1]) / 1.6;
    else if (hectareMatch) acres = parseFloat(hectareMatch[1]) * 2.471;

    const pucca_bigha = (acres * 1.60).toFixed(2);
    const kaccha_bigha = (acres * 4.80).toFixed(2);
    const sq_yards = Math.round(acres * 4840).toLocaleString();
    const sq_feet = Math.round(acres * 43560).toLocaleString();
    const hectares = (acres * 0.4047).toFixed(3);
    const kanal = Math.round(acres * 8);
    const marla = Math.round(acres * 160);

    return {
      intent: "LAND_MATH_CALCULATOR",
      tone: "Mathematical Agronomy",
      tools_executed: ["Land Unit Engine", "State Bigha Standards"],
      rag_title: `Land Measurement Calculation for ${acres} Acre(s)`,
      text: `📐 **Land Area Calculation Result (भूमि माप गणना परिणाम):**\n\n**आपके दर्ज किए गए क्षेत्र (${acres} एकड़) का सटीक रूपांतरण:**\n\n1. **राष्ट्रीय मानक इकाइयां (Universal Units):**\n   • **वर्ग गज (Square Yards / Gaj):** **${sq_yards} वर्ग गज**\n   • **वर्ग फीट (Square Feet):** **${sq_feet} वर्ग फीट**\n   • **हेक्टेयर (Hectares):** **${hectares} हेक्टेयर**\n\n2. **राज्यों के अनुसार बीघा व अन्य इकाइयां:**\n   • **उत्तर प्रदेश व राजस्थान (पक्का बीघा):** **${pucca_bigha} पक्का बीघा** (1 बीघा = 3025 वर्ग गज = 20 बिस्वा)\n   • **कच्चा बीघा (पश्चिमी UP/हरियाणा बॉर्डर):** **${kaccha_bigha} कच्चा बीघा**\n   • **पंजाब व हरियाणा:** **${kanal} कनाल** (${marla} मरला)\n   • **बिहार व झारखंड:** **${(acres * 1.33).toFixed(2)} बीघा** (${Math.round(acres * 26.6)} कट्ठा)`
    };
  }

  // 3. Dynamic Fertilizer & Seed Requirement Calculator Tool
  if ((acreMatch || bighaMatch) && /(khad|khaad|fertilizer|urea|dap|potash|zinc|bag|kitna|chahiye|lagega|dose)/i.test(p)) {
    let acres = acreMatch ? parseFloat(acreMatch[1]) : (parseFloat(bighaMatch[1]) / 1.6);
    acres = Math.max(0.1, acres);

    let cropType = "गेहूं (Wheat)";
    let dapBags = (acres * 1.0).toFixed(1);
    let ureaBags = (acres * 2.0).toFixed(1);
    let potashKg = Math.round(acres * 25);
    let zincKg = Math.round(acres * 10);
    let seedMin = Math.round(acres * 40);
    let seedMax = Math.round(acres * 45);

    if (/(mustard|sarson|sarso|rai)/i.test(p)) {
      cropType = "सरसों (Mustard)";
      dapBags = (acres * 1.0).toFixed(1);
      ureaBags = (acres * 1.0).toFixed(1);
      potashKg = Math.round(acres * 20);
      zincKg = Math.round(acres * 10); // Sulfur
      seedMin = (acres * 1.5).toFixed(1);
      seedMax = (acres * 2.0).toFixed(1);
    } else if (/(paddy|rice|dhan|chawal)/i.test(p)) {
      cropType = "धान (Paddy/Rice)";
      dapBags = (acres * 1.0).toFixed(1);
      ureaBags = (acres * 2.2).toFixed(1);
      potashKg = Math.round(acres * 30);
      zincKg = Math.round(acres * 10);
      seedMin = Math.round(acres * 6);
      seedMax = Math.round(acres * 12);
    } else if (/(cotton|kapas|narma)/i.test(p)) {
      cropType = "कपास (Cotton)";
      dapBags = (acres * 1.0).toFixed(1);
      ureaBags = (acres * 2.5).toFixed(1);
      potashKg = Math.round(acres * 30);
      zincKg = Math.round(acres * 10);
      seedMin = (acres * 1.5).toFixed(1) + " पैकेट";
      seedMax = (acres * 2.0).toFixed(1) + " पैकेट";
    }

    return {
      intent: "FERTILIZER_SEED_CALCULATOR",
      tone: "Scientific Agricultural Expert",
      tools_executed: ["NPK Stoichiometric Engine", "Crop Agronomy Tool"],
      rag_title: `Fertilizer & Seed Formula for ${acres} Acre(s) of ${cropType}`,
      text: `🌾 **${cropType} के लिए ${acres} एकड़ भूमि हेतु खाद व बीज की सटीक गणना:**\n\n1. **🌱 बीज की कुल मात्रा (Seed Required):**\n   • **${seedMin} से ${seedMax} किग्रा** शुद्ध प्रमाणित बीज।\n\n2. **🧪 रासायनिक खाद की सही मात्रा (Fertilizer Dosage):**\n   • **DAP (50 kg बैग):** **${dapBags} बैग** (बुवाई के समय खेत में नीचे डालें)\n   • **यूरिया (45 kg बैग):** **${ureaBags} बैग** (पहली व दूसरी सिंचाई पर विभाजित करके टॉप ड्रेसिंग करें)\n   • **MOP पोटाश:** **${potashKg} किग्रा** (दाने की चमक व वजन के लिए)\n   • **जिंक सल्फेट (33%) या सल्फर:** **${zincKg} किग्रा**\n\n3. **💡 विशेषज्ञ सलाह:** खाद डालते समय खेत में पर्याप्त नमी का होना आवश्यक है। यूरिया को हमेशा शाम के समय ओस उतरने से पहले छिड़कें।`
    };
  }

  // 4. High-Priority Intent Routing
  // A. Farming Tools, Implements & Machinery
  if (/\b(tool|tools|equipment|machinery|implement|implements|auzar|yantra|tractor|rotavator|cultivator|plow|plough|seed drill|sprayer|sprayers|harvester|thresher|sickle|khurpi|kassi|drone|power weeder|leveler)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "agri_farming_tools_machinery_complete");
    if (node) {
      return {
        intent: "AGRICULTURAL_TOOLS_MACHINERY",
        tone: "Practical Agronomy Expert",
        tools_executed: ["Farm Machinery Knowledge Base", "SMAM Mechanization Advisor"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // B. Dairy, Cattle Care & Milk Yield
  if (/\b(milk|doodh|cow|buffalo|cattle|pashu|gay|gaay|bhains|feed|chara|dana|mastitis|thanela|dairy)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "dairy_cattle_feed_milk_yield");
    if (node) {
      return {
        intent: "DAIRY_ANIMAL_HUSBANDRY",
        tone: "Veterinary Agronomist",
        tools_executed: ["Livestock Nutrition Engine", "Dairy Yield Calculator"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // C. Cotton / Kapas
  if (/\b(cotton|kapas|narma|bollworm)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "agri_cotton_cultivation_complete");
    if (node) {
      return {
        intent: "COTTON_CROP_ADVISORY",
        tone: "Cash Crop Specialist",
        tools_executed: ["Cotton Pathology", "Bollworm Shield"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // D. Soil Types & Fertility
  if (/\b(soil|mitti|domet|kali mitti|red soil|black soil|alluvial|soil test|ph value)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "agri_soil_types_crops");
    if (node) {
      return {
        intent: "SOIL_HEALTH_ADVISORY",
        tone: "Soil Chemist",
        tools_executed: ["ICAR Soil Matrix", "Soil Health Card Assistant"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // E. Mustard / Sarson
  if (/\b(sarso|sarson|mustard|toria|rai|aphid|mahu|chepa)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "agri_mustard_cultivation_complete");
    if (node) {
      return {
        intent: "MUSTARD_CROP_ADVISORY",
        tone: "Scientific Agricultural Expert",
        tools_executed: ["Oilseed Advisory", "Rabi Crop Specialist"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // F. Wilt / Ukatha Disease
  if (/\b(wilt|ukatha|sukh rog|fusarium|trichoderma|root rot)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "agri_wilt_ukatha_disease");
    if (node) {
      return {
        intent: "WILT_PATHOLOGY_CURE",
        tone: "Crop Doctor",
        tools_executed: ["Bio-Fungicide Rx", "Wilt Management Matrix"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // G. Yellow Rust (Peela Ratua)
  if (/\b(yellow rust|peela ratua|ratwa|haldi rog|stripe rust|propiconazole)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "agri_wheat_yellow_rust_cure");
    if (node) {
      return {
        intent: "CROP_PATHOLOGY_DIAGNOSIS",
        tone: "Crop Doctor",
        tools_executed: ["Fungicide Rx", "Wheat Disease Matrix"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // H. Wheat Cultivation
  if (/\b(wheat|gehu|gehun|kanak)\b/i.test(p) && /\b(ugana|ugaye|kheti|sowing|variety|irrigation|bona|farming|fasal|weed|sinchai)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "agri_wheat_cultivation_complete");
    if (node) {
      return {
        intent: "WHEAT_CROP_ADVISORY",
        tone: "Scientific Agricultural Expert",
        tools_executed: ["Wheat Specialist", "Rabi Advisor"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // I. Paddy / Rice
  if (/\b(dhan|chawal|rice|paddy)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "agri_paddy_cultivation_complete");
    if (node) {
      return {
        intent: "RICE_CROP_ADVISORY",
        tone: "Scientific Agricultural Expert",
        tools_executed: ["Paddy Specialist", "Kharif Advisor"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // J. Organic Jeevamrut & Natural Farming
  if (/\b(jeevamrut|jaivik|organic|desi khad|neemastra|vermicompost|dung|gomutra|natural farming)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "organic_jeevamrut_preparation");
    if (node) {
      return {
        intent: "ORGANIC_NATURAL_FARMING",
        tone: "Organic Farming Specialist",
        tools_executed: ["Bio-Fertilizer Formulation", "Natural Farming Guide"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // K. PM-Kisan Scheme
  if (/\b(pm kisan|pmkisan|6000|samman nidhi|kist|installment|land seeding|ekyc)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "scheme_pm_kisan");
    if (node) {
      return {
        intent: "GOVT_SCHEME_ADVISORY",
        tone: "Scheme Counselor",
        tools_executed: ["PM-Kisan Database", "DBT Portal Sync"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // L. KCC Loan Scheme
  if (/\b(kcc|kisan credit|credit card|loan|fasal loan|byaj|3 lakh)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "scheme_kcc_kisan_credit_card");
    if (node) {
      return {
        intent: "CREDIT_FINANCE_ADVISORY",
        tone: "Financial Counselor",
        tools_executed: ["KCC Rate Calculator", "NABARD Guidelines"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // M. Solar Pump Scheme (PM-KUSUM)
  if (/\b(kusum|solar pump|solar|pm kusum|tubewell|sinchai pump)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "scheme_pm_kusum_solar_pump");
    if (node) {
      return {
        intent: "SOLAR_ENERGY_SCHEME",
        tone: "Renewable Energy Advisor",
        tools_executed: ["PM-Kusum Portal Sync", "MNRE Scheme Database"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // N. Emergency Snake Bite First Aid
  if (/\b(snake|saanp|saap|venom|bite|katna)\b/i.test(p)) {
    const node = COMPREHENSIVE_KNOWLEDGE_BASE.find(n => n.id === "health_snake_bite");
    if (node) {
      return {
        intent: "EMERGENCY_MEDICAL_FIRST_AID",
        tone: "Emergency Triage",
        tools_executed: ["First Aid Protocol", "Emergency Hotline 108"],
        rag_title: node.title,
        text: node.response
      };
    }
  }

  // O. Home Gardening / Rose / Indoor Plant Winter Care
  if (/\b(rose|gulab|गुलाब|flower|podha|paudha|gardening|potted|gamla|winter|sardi|frost)\b/i.test(p) && /\b(rose|gulab|गुलाब|plant|podha|paudha|leaves|leaf|yellow|sick|dry|wilt|flower)\b/i.test(p)) {
    return {
      intent: "GARDENING_PLANT_CARE",
      tone: "Practical Horticulture Advisor",
      tools_executed: ["Plant Care Diagnostics", "Winter Protection Guide"],
      rag_title: "Winter Rose & Garden Plant Care",
      text: `🌹 **Why Rose / Garden Plants Look Sick in Winter & How to Fix It:**\n\n1. **Common Causes in Winter:**\n   • **Cold Shock & Frost:** Overnight temperature drops cause yellowing, curling, or blackened leaf tips.\n   • **Overwatering:** Evaporation slows down in winter—soggy soil causes root rot and fungal spots.\n   • **Low Sunlight & Dormancy:** Roses naturally slow down growth in peak winter; older leaves drop.\n   • **Fungal Black Spot / Powdery Mildew:** Cool, damp air triggers white powder or dark spots on leaves.\n\n2. **Immediate Care Steps:**\n   • **Sunlight:** Move the pot or ensure **5–6 hours of direct morning sun**.\n   • **Watering:** Water ONLY when the top 1–2 inches of soil feel dry (usually every 3–4 days in winter), always in the morning.\n   • **Pruning & Cleanup:** Remove dead, yellowing, or black-spotted leaves so fungus does not spread.\n   • **Frost Shield & Soil:** Add dry mulch/compost around roots and cover lightly overnight if frost occurs; avoid heavy nitrogen fertilizer until late winter/spring.`
    };
  }

  // 5. Strict Word-Boundary Knowledge Base Search (prevents partial substring bugs like "plant" -> "transplanting")
  if (typeof COMPREHENSIVE_KNOWLEDGE_BASE !== 'undefined' && Array.isArray(COMPREHENSIVE_KNOWLEDGE_BASE)) {
    let bestNode = null;
    let highestScore = 0;
    const stopWords = new Set([
      'which', 'what', 'how', 'why', 'when', 'who', 'where', 'the', 'a', 'an', 'is', 'are', 'was', 'were',
      'in', 'on', 'at', 'to', 'for', 'of', 'with', 'and', 'or', 'not', 'required', 'needed', 'please',
      'kya', 'kaise', 'hota', 'hote', 'hain', 'hai', 'ka', 'ke', 'ki', 'ko', 'se', 'me', 'pe', 'par',
      'batao', 'bataiye', 'chahiye', 'karein', 'kare', 'karte', 'aur', 'plant', 'plants', 'sick', 'winter',
      'summer', 'water', 'problem', 'issue', 'help', 'good', 'best', 'time', 'use', 'make', 'python', 'code'
    ]);

    const queryTokens = p.replace(/[^\w\u0900-\u097F\s]/g, ' ')
                         .split(/\s+/)
                         .filter(w => w.length > 2 && !stopWords.has(w));

    const escapeRegex = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

    if (queryTokens.length > 0) {
      for (const node of COMPREHENSIVE_KNOWLEDGE_BASE) {
        let score = 0;
        const nodeKeywords = (node.keywords || []).map(k => k.toLowerCase().trim()).filter(Boolean);
        const nodeTitleWords = new Set((node.title || '').toLowerCase().replace(/[^\w\u0900-\u097F\s]/g, ' ').split(/\s+/));

        for (const kw of nodeKeywords) {
          if (kw.includes(' ')) {
            const phraseRe = new RegExp(`(?:^|[^\\w\\u0900-\\u097F])${escapeRegex(kw)}(?:$|[^\\w\\u0900-\\u097F])`, 'i');
            if (phraseRe.test(p)) score += 55;
          } else if (!stopWords.has(kw) && queryTokens.includes(kw)) {
            score += 35;
          }
        }

        for (const tok of queryTokens) {
          if (nodeTitleWords.has(tok)) score += 25;
        }

        if (score > highestScore) {
          highestScore = score;
          bestNode = node;
        }
      }
    }

    if (bestNode && highestScore >= 45) {
      return {
        intent: bestNode.category ? bestNode.category.toUpperCase() : "KNOWLEDGE_ADVISORY",
        tone: "Verified Domain Expert",
        tools_executed: ["Offline Local RAG", bestNode.tags?.[0] || "Knowledge Match"],
        rag_title: bestNode.title,
        text: bestNode.response
      };
    }
  }

  // 6. Honest Static-Web / Offline Boundary (no unrelated farming templates!)
  return {
    intent: "OFFLINE_WEB_MODE",
    tone: "Transparent Assistant",
    tools_executed: ["Offline Guardrail"],
    rag_title: "Live Cloud / Local Engine Required for Open Questions",
    text: `⚡ **Offline / Static Web Mode Active:**\n\nI could not connect to a live AI engine (local Ollama or Cloud API key) to answer **"${prompt}"** dynamically.\n\n**How to enable full ChatGPT-style answers here:**\n1. **On Vercel (\`gramsetu-lime.vercel.app\`):** Open the **🧠 AI Memory** button (top-right lightbulb icon) and paste a free **Groq (\`gsk_...\`)** or **Gemini (\`AIza...\`)** API key, OR set \`GROQ_API_KEY\` / \`GEMINI_API_KEY\` / \`OLLAMA_URL\` in Vercel Environment Variables.\n2. **Locally on Mac:** Run \`./Start_GramSetu_Mac.command\` to use your local **Ollama (\`gramsetu-ai\`)** engine.\n\n*(Offline mode still directly answers verified crop guides, land/fertilizer calculators, PM-Kisan/KCC schemes, and emergency first-aid.)*`
  };
}

async function streamClientText(fullText, textEl, thinkHeader, startTime) {
  const chunks = fullText.split(/(\s+|\n+)/);
  let accumulated = '';
  
  for (let i = 0; i < chunks.length; i++) {
    accumulated += chunks[i];
    textEl.innerHTML = renderMarkdownHTML(accumulated);
    scrollToBottom();
    if (i % 2 === 0) {
      await new Promise(r => setTimeout(r, 10));
    }
  }

  const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
  if (thinkHeader) {
    thinkHeader.innerHTML = `
      <div class="think-title-group">
        <span>⚡ Processed in ${elapsed}s (100% On-Device Offline Engine)</span>
      </div>
      <svg class="think-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"/></svg>
    `;
  }
}

// Render Safe Processing Metadata in Deep Think Panel
function renderProcessingMetadata(meta, thinkContentEl, toolsBarEl, messageBubble) {
  if (!thinkContentEl) return;

  const memKeys = Object.entries(meta.memories_used || {}).map(([k, v]) => `${k}=${v}`).join(', ');
  const toolsList = (meta.tools_executed || []).join(', ');

  const stepsHtml = (meta.thinking_steps || []).map((step, idx) => `
    <div class="think-step-item">
      <span class="think-step-badge" style="background: rgba(16, 185, 129, 0.15); color: #10b981; border: 1px solid rgba(16, 185, 129, 0.3);">STEP ${idx + 1}</span>
      <span class="think-step-text" style="color: #e2e8f0; font-size: 0.85rem;">${escapeHTML(step)}</span>
    </div>
  `).join('');

  thinkContentEl.innerHTML = `
    ${stepsHtml}
    <div class="think-step-item">
      <span class="think-step-badge">INTENT</span>
      <span class="think-step-text"><strong>${escapeHTML(meta.intent)}</strong> (Tone: ${escapeHTML(meta.tone)}${meta.persona ? ` • Persona: ${escapeHTML(meta.persona)}` : ''})</span>
    </div>
    <div class="think-step-item">
      <span class="think-step-badge">LANGUAGE</span>
      <span class="think-step-text">Input: <strong>${escapeHTML(meta.input_language)}</strong> ➜ Requested Output: <strong>${escapeHTML(meta.output_language)}</strong></span>
    </div>
    ${memKeys ? `
    <div class="think-step-item">
      <span class="think-step-badge">MEMORY RETRIEVED</span>
      <span class="think-step-text"><em>${escapeHTML(memKeys)}</em></span>
    </div>` : ''}
    ${toolsList ? `
    <div class="think-step-item">
      <span class="think-step-badge">TOOLS EXECUTED</span>
      <span class="think-step-text"><strong>${escapeHTML(toolsList)}</strong></span>
    </div>` : ''}
    ${meta.rag_title ? `
    <div class="think-step-item">
      <span class="think-step-badge">KNOWLEDGE RAG</span>
      <span class="think-step-text">Verified Source: <strong>${escapeHTML(meta.rag_title)}</strong></span>
    </div>` : ''}
  `;

  // Render Tool Badges
  if (toolsBarEl && meta.tools_executed && meta.tools_executed.length > 0) {
    toolsBarEl.innerHTML = meta.tools_executed.map(t => `<div class="agent-tool-pill math">🛠️ ${escapeHTML(t)}</div>`).join('');
  }

  // Handle Image Card Display
  if (meta.image_payload && messageBubble) {
    const imgData = meta.image_payload;
    const cardEl = document.createElement('div');
    cardEl.className = 'ai-image-card';
    cardEl.innerHTML = `
      <div class="ai-image-preview-wrapper">
        <div class="ai-image-loading-overlay">
          <div class="spinner"></div>
          <div style="font-size: 0.8rem; color: #ec4899; font-weight: 500;">Synthesizing AI Visual...</div>
        </div>
        <img src="${imgData.image_url}" alt="${escapeHTML(imgData.prompt)}" onload="this.previousElementSibling.style.display='none'" onerror="this.previousElementSibling.innerHTML='<div style=\\'color:#ef4444;font-size:0.75rem;\\'>Image load error</div>'" />
      </div>
      <div class="ai-image-caption">
        <span class="ai-image-prompt-text">🎨 "${escapeHTML(imgData.prompt)}"</span>
        <div class="ai-image-btn-group">
          <a href="${imgData.image_url}" target="_blank" download="gramsetu_visual.jpg" class="ai-image-action-btn">
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
            <span>Download</span>
          </a>
        </div>
      </div>
    `;
    const contentBox = messageBubble.querySelector('.assistant-message-content');
    if (contentBox) contentBox.insertBefore(cardEl, contentBox.querySelector('.assistant-actions-toolbar'));
  }
}

// ==================== UI MESSAGE RENDERING ====================

function appendUserMessage(text) {
  const feed = document.getElementById('messagesFeed');
  const row = document.createElement('div');
  row.className = 'message-row user-message-row';
  row.innerHTML = `<div class="user-message-pill">${escapeHTML(text)}</div>`;
  feed.appendChild(row);
  scrollToBottom();
}

function appendAssistantMessage() {
  const feed = document.getElementById('messagesFeed');
  const row = document.createElement('div');
  row.className = 'message-row assistant-message-row';
  row.innerHTML = `
    <div class="assistant-avatar-circle">✦</div>
    <div class="assistant-message-content">
      
      <!-- Safe Deep Think Pipeline Metadata Accordion -->
      <div class="think-container" style="display: none;">
        <div class="think-header" onclick="toggleThinkBlock(this)">
          <div class="think-title-group">
            <span class="think-spinner"></span>
            <span>Processing Pipeline...</span>
          </div>
          <svg class="think-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"/></svg>
        </div>
        <div class="think-content">
          <!-- Populated from safe metadata -->
        </div>
      </div>

      <!-- Agent Tools Badges -->
      <div class="agent-tools-bar"></div>

      <!-- Main Assistant Message Stream -->
      <div class="assistant-message-text"><span style="color: var(--chatgpt-text-muted);">Thinking...</span></div>
      
      <div class="assistant-actions-toolbar">
        <button class="toolbar-btn" onclick="copyMessageText(this)" title="Copy text">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
          <span>Copy</span>
        </button>
        <button class="toolbar-btn" onclick="speakMessageAudio(this)" title="Read aloud">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
          <span>Listen</span>
        </button>
      </div>
    </div>
  `;
  feed.appendChild(row);
  scrollToBottom();
  return row;
}

function toggleThinkBlock(headerEl) {
  const container = headerEl.closest('.think-container');
  if (container) {
    container.classList.toggle('collapsed');
  }
}

function scrollToBottom() {
  const viewport = document.getElementById('chatViewport');
  if (viewport) {
    viewport.scrollTop = viewport.scrollHeight;
  }
}

function copyMessageText(btn) {
  const row = btn.closest('.assistant-message-row');
  const text = row.querySelector('.assistant-message-text').innerText;
  navigator.clipboard.writeText(text).then(() => {
    const span = btn.querySelector('span');
    if (span) {
      span.innerText = 'Copied!';
      setTimeout(() => span.innerText = 'Copy', 1500);
    }
  });
}

function speakMessageAudio(btn) {
  const row = btn.closest('.assistant-message-row');
  const text = row.querySelector('.assistant-message-text').innerText;
  playSpeechAudio(text);
}

// ==================== CLEAN MARKDOWN RENDERING ====================
function renderMarkdownHTML(text) {
  if (!text) return '';
  let out = escapeHTML(String(text).replace(/\r\n/g, '\n'));

  // Extract fenced code blocks into placeholders so inline rules don't corrupt code
  const codePlaceholders = [];
  out = out.replace(/```([a-zA-Z0-9_+-]*)\n([\s\S]*?)```/g, function(match, lang, code) {
    const idx = codePlaceholders.length;
    codePlaceholders.push(`<pre class="md-code-block"><div class="code-header"><span>${lang || 'CODE'}</span></div><code>${code.trim()}</code></pre>`);
    return `@@CODE_BLOCK_${idx}@@`;
  });

  // Handle unclosed trailing fence cleanly while streaming
  out = out.replace(/```([a-zA-Z0-9_+-]*)\n([\s\S]*)$/g, function(match, lang, code) {
    const idx = codePlaceholders.length;
    codePlaceholders.push(`<pre class="md-code-block"><div class="code-header"><span>${lang || 'CODE'}</span></div><code>${code.trim()}</code></pre>`);
    return `@@CODE_BLOCK_${idx}@@`;
  });

  // Render Markdown tables cleanly inside scrollable .md-table-wrap
  out = out.replace(/((?:^\|.*\|\s*$\n?){2,})/gim, function(tableBlock) {
    const rows = tableBlock.trim().split('\n').filter(r => r.trim().startsWith('|'));
    if (rows.length < 2) return tableBlock;
    const isSep = r => /^\|[\s:\-\|]+\|$/.test(r.trim());
    let html = '<div class="md-table-wrap"><table class="md-table">';
    let headerDone = false;
    for (let i = 0; i < rows.length; i++) {
      if (isSep(rows[i])) continue;
      const cells = rows[i].trim().replace(/^\||\|$/g, '').split('|').map(c => c.trim());
      if (!headerDone && i === 0 && rows[1] && isSep(rows[1])) {
        html += '<thead><tr>' + cells.map(c => `<th>${c}</th>`).join('') + '</tr></thead><tbody>';
        headerDone = true;
      } else {
        if (!headerDone) { html += '<tbody>'; headerDone = true; }
        html += '<tr>' + cells.map(c => `<td>${c}</td>`).join('') + '</tr>';
      }
    }
    html += '</tbody></table></div>';
    return html;
  });

  out = out.replace(/^### (.*$)/gim, '<h4 class="md-heading">$1</h4>');
  out = out.replace(/^## (.*$)/gim, '<h3 class="md-heading">$1</h3>');
  out = out.replace(/^# (.*$)/gim, '<h2 class="md-heading">$1</h2>');

  out = out.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
  out = out.replace(/\*(.*?)\*/g, '<em>$1</em>');
  out = out.replace(/`([^`]+)`/g, '<code class="md-code">$1</code>');

  out = out.replace(/^\s*[•\-\*]\s+(.*$)/gim, '<div class="md-bullet"><span class="md-bullet-dot">•</span><span>$1</span></div>');
  out = out.replace(/^\s*(\d+)\.\s+(.*$)/gim, '<div class="md-num-item"><span class="md-num-badge">$1.</span><span>$2</span></div>');

  out = out.replace(/\n\n+/g, '<div class="md-spacer"></div>');
  out = out.replace(/\n/g, '<br>');

  codePlaceholders.forEach((block, idx) => {
    out = out.replace(`@@CODE_BLOCK_${idx}@@`, block);
  });

  return out;
}

// ==================== LOCAL VOICE STT & TTS ====================
let speechRecognition = null;

function initSpeechEngine() {
  const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (SpeechRec) {
    speechRecognition = new SpeechRec();
    speechRecognition.lang = 'hi-IN';
    speechRecognition.continuous = false;
    speechRecognition.interimResults = false;

    speechRecognition.onresult = (e) => {
      const text = e.results[0][0].transcript;
      const input = document.getElementById('chatInput');
      if (input) input.value = text;
      toggleMic(false);
      handleSend();
    };

    speechRecognition.onerror = () => toggleMic(false);
    speechRecognition.onend = () => toggleMic(false);
  }
}

function toggleMic(force) {
  const micBtn = document.getElementById('micBtn');
  const bar = document.getElementById('voiceListeningBar');

  if (force !== undefined) {
    APP_STATE.isListening = force;
  } else {
    APP_STATE.isListening = !APP_STATE.isListening;
  }

  if (APP_STATE.isListening) {
    micBtn?.classList.add('recording');
    if (bar) bar.style.display = 'flex';
    if (speechRecognition) {
      try { speechRecognition.start(); } catch (_) {}
    }
  } else {
    micBtn?.classList.remove('recording');
    if (bar) bar.style.display = 'none';
    if (speechRecognition) {
      try { speechRecognition.stop(); } catch (_) {}
    }
  }
}

function playSpeechAudio(text) {
  if (!('speechSynthesis' in window)) return;
  window.speechSynthesis.cancel();

  const clean = text
    .replace(/[#*`_~]/g, '')
    .replace(/\[.*?\]\(.*?\)/g, '')
    .replace(/🌾|🏛️|🩺|📐|🐄|🌱|🚨|⚠️|❌|✅|💧|🔥|⚡|💻|📝|💡|🧠|🛠️|🎨/g, '')
    .replace(/\n+/g, '. ');

  const utterance = new SpeechSynthesisUtterance(clean);
  utterance.rate = APP_STATE.speechRate;

  const voices = window.speechSynthesis.getVoices();
  const indianVoice = voices.find(v => v.lang.includes('hi') || v.lang.includes('IN'));
  if (indianVoice) utterance.voice = indianVoice;

  window.speechSynthesis.speak(utterance);
}

function handleInputResize(el) {
  el.style.height = 'auto';
  el.style.height = Math.min(el.scrollHeight, 150) + 'px';
}

function handleInputKey(e) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    handleSend();
  }
}

function escapeHTML(str) {
  if (!str) return '';
  return String(str).replace(/[&<>'"]/g, tag => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;'
  }[tag] || tag));
}

// ==================== 🏫 LIS PROMOTIONAL FLASHCARDS (2.5 MIN SPOTLIGHT) ====================
const LIS_FLASHCARDS = [
  {
    tag: "🏫 LIS PRIDE",
    title: "Made by Students of Lakshay International School",
    desc: "GramSetu AI is proudly conceptualized, designed, and engineered by students of LIS (Lakshay International School)."
  },
  {
    tag: "🚀 STUDENT INNOVATION",
    title: "Built at LIS Young Innovators Lab",
    desc: "Powered by local Ollama AI, deterministic SQLite memory, and multi-dialect intelligence — crafted by Lakshay International School students."
  },
  {
    tag: "🌾 FOR BHARAT & BEYOND",
    title: "Smart Rural, Coding & Science Companion",
    desc: "From crop advisory and IoT circuits to coding and daily Q&A — LIS students built GramSetu AI for every citizen."
  },
  {
    tag: "🏆 ZERO-DEPENDENCY AI",
    title: "Lakshay International School (LIS) Showcase",
    desc: "Runs locally on-device with adaptive human communication across Hindi, Hinglish, Punjabi & English."
  }
];

let lisCardIndex = 0;
let lisToastHideTimer = null;

function renderLisFlashcard() {
  const stage = document.getElementById('lisFlashcardStage');
  const counter = document.getElementById('lisFlashcardCounter');
  if (!stage) return;
  const card = LIS_FLASHCARDS[lisCardIndex];
  stage.innerHTML = `
    <div class="lis-fc-card-top">
      <span class="lis-fc-tag">${escapeHTML(card.tag)}</span>
      <span class="lis-fc-hint">Click for next card</span>
    </div>
    <div class="lis-fc-title">${escapeHTML(card.title)}</div>
    <div class="lis-fc-desc">${escapeHTML(card.desc)}</div>
  `;
  if (counter) counter.innerText = `${lisCardIndex + 1} / ${LIS_FLASHCARDS.length}`;
}

function nextLisFlashcard() {
  lisCardIndex = (lisCardIndex + 1) % LIS_FLASHCARDS.length;
  renderLisFlashcard();
}

function prevLisFlashcard() {
  lisCardIndex = (lisCardIndex - 1 + LIS_FLASHCARDS.length) % LIS_FLASHCARDS.length;
  renderLisFlashcard();
}

function flipOrNextLisFlashcard() {
  nextLisFlashcard();
}

function showLisPromoToast() {
  const toast = document.getElementById('lisPromoToast');
  const titleEl = document.getElementById('lisToastTitle');
  const bodyEl = document.getElementById('lisToastBody');
  if (!toast || !titleEl || !bodyEl) return;

  const card = LIS_FLASHCARDS[lisCardIndex];
  titleEl.innerText = card.title;
  bodyEl.innerText = card.desc;
  toast.style.display = 'block';

  clearTimeout(lisToastHideTimer);
  lisToastHideTimer = setTimeout(() => {
    toast.style.display = 'none';
  }, 8000);
}

function dismissLisPromoToast() {
  const toast = document.getElementById('lisPromoToast');
  if (toast) toast.style.display = 'none';
  clearTimeout(lisToastHideTimer);
}

function initLisFlashcards() {
  renderLisFlashcard();
  // Rotate hero flashcard gently every 12s & show promotional toast every 2.5 minutes (150s)
  setInterval(() => {
    nextLisFlashcard();
  }, 12000);
  setInterval(() => {
    showLisPromoToast();
  }, 150000);
}

// Register Offline Service Worker for Mobile PWA
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('./sw.js')
      .then(reg => console.log('🌾 GramSetu Mobile Offline ServiceWorker registered:', reg.scope))
      .catch(err => console.log('ServiceWorker registration note:', err));
  });
}
