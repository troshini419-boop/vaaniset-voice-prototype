const stateBadge = document.getElementById('voice-state-badge');
const micTrigger = document.getElementById('mic-trigger');
const micText = document.getElementById('mic-text');
const voiceInput = document.getElementById('voice-input');
const voiceSubmit = document.getElementById('voice-submit');
const confirmCard = document.getElementById('confirm-card');
const confirmPrompt = document.getElementById('confirm-prompt');
const confirmYes = document.getElementById('confirm-yes');
const confirmNo = document.getElementById('confirm-no');
const recoveryChips = document.getElementById('recovery-chips');
const themeTag = document.getElementById('theme-tag');
const spokenReply = document.getElementById('spoken-reply');
const intentMeta = document.getElementById('intent-meta');
const speakAgainBtn = document.getElementById('speak-again-btn');
const receiptList = document.getElementById('receipt-list');
const keyBadge = document.getElementById('key-status-badge');
const keyCheckBtn = document.getElementById('key-check-btn');
const langSelect = document.getElementById('lang-select');

let activeRole = 'caregiver';
let pendingAction = null;
let lastSpoken = spokenReply.textContent;

function setState(nextState) {
  stateBadge.textContent = nextState.toUpperCase();
  stateBadge.className = `state-badge ${nextState.toLowerCase()}`;
  if (nextState === 'Listening') {
    micTrigger.classList.add('listening');
    micText.textContent = 'Listening...';
  } else {
    micTrigger.classList.remove('listening');
    micText.textContent = 'Tap to Speak';
  }
}

function speakAloud(text) {
  lastSpoken = text;
  if ('speechSynthesis' in window) {
    window.speechSynthesis.cancel();
    const msg = new SpeechSynthesisUtterance(text);
    msg.rate = 0.98;
    msg.onstart = () => setState('Speaking');
    msg.onend = () => setState('Idle');
    window.speechSynthesis.speak(msg);
  }
}

async function loadState() {
  const res = await fetch('/api/state');
  const data = await res.json();

  receiptList.innerHTML = data.receipts
    .map(
      (r) => `
      <div class="receipt-item">
        <div class="receipt-top">
          <span>${r.receipt_code} • ${r.status}</span>
          <span>${r.theme}</span>
        </div>
        <div class="receipt-meta">${r.actor} • ${r.time}</div>
        <div class="receipt-body">${r.spoken_proof}</div>
      </div>
    `
    )
    .join('');

  const status = data.keyStatus?.OPENAI_API_KEY || 'key not set';
  keyBadge.textContent = `Cloud NLU: ${status}`;
}

async function runVoiceTurn(utterance) {
  const clean = (utterance || '').trim();
  if (!clean) return;

  confirmCard.classList.add('hidden');
  recoveryChips.classList.add('hidden');
  pendingAction = null;
  setState('Processing');

  const res = await fetch('/api/voice/run', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      utterance: clean,
      role: activeRole,
      languageStyle: langSelect.value
    })
  });

  const data = await res.json();
  themeTag.textContent = `Theme: ${data.theme || 'Everyday access for all'}`;
  spokenReply.textContent = data.reply;
  intentMeta.textContent = `Intent: ${data.intent} • Language: ${data.lang}`;

  if (data.status === 'pending_confirmation') {
    pendingAction = data;
    confirmPrompt.textContent = data.confirmText;
    confirmCard.classList.remove('hidden');
    setState('Confirming');
  } else if (data.status === 'needs_clarification' && Array.isArray(data.recoveryChips)) {
    recoveryChips.innerHTML = data.recoveryChips
      .map((chip) => `<button class="chip-btn rec-opt" type="button">${chip}</button>`)
      .join('');
    recoveryChips.classList.remove('hidden');
    recoveryChips.querySelectorAll('.rec-opt').forEach((btn) => {
      btn.addEventListener('click', () => {
        voiceInput.value = btn.textContent;
        runVoiceTurn(btn.textContent);
      });
    });
    setState('Idle');
  } else {
    setState('Idle');
    await loadState();
  }

  speakAloud(data.reply);
}

async function handleConfirm(confirmed) {
  if (!pendingAction) return;
  const reqBody = {
    intent: pendingAction.intent,
    theme: pendingAction.theme,
    payload: pendingAction.payload,
    role: activeRole,
    confirmed
  };
  pendingAction = null;
  confirmCard.classList.add('hidden');
  setState('Processing');

  const res = await fetch('/api/voice/confirm', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(reqBody)
  });

  const data = await res.json();
  spokenReply.textContent = data.reply;
  setState('Idle');
  await loadState();
  speakAloud(data.reply);
}

micTrigger.addEventListener('click', () => {
  const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRec) {
    setState('Idle');
    spokenReply.textContent =
      'SpeechRecognition API is not active in this browser window—type a voice prompt or tap a sample voice chip below.';
    return;
  }

  const rec = new SpeechRec();
  rec.lang = langSelect.value.includes('Telugu') ? 'te-IN' : 'hi-IN';
  rec.interimResults = false;

  setState('Listening');
  rec.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    voiceInput.value = transcript;
    runVoiceTurn(transcript);
  };
  rec.onerror = () => {
    setState('Idle');
    spokenReply.textContent = 'Microphone capture stopped or was blocked—use a sample voice chip or type below.';
  };
  rec.start();
});

voiceSubmit.addEventListener('click', () => runVoiceTurn(voiceInput.value));
voiceInput.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') runVoiceTurn(voiceInput.value);
});

confirmYes.addEventListener('click', () => handleConfirm(true));
confirmNo.addEventListener('click', () => handleConfirm(false));
speakAgainBtn.addEventListener('click', () => speakAloud(lastSpoken));

document.querySelectorAll('.role-btn').forEach((btn) => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.role-btn').forEach((b) => b.classList.remove('active'));
    btn.classList.add('active');
    activeRole = btn.dataset.role;
  });
});

document.querySelectorAll('.chip-btn').forEach((btn) => {
  btn.addEventListener('click', () => {
    voiceInput.value = btn.dataset.prompt;
    runVoiceTurn(btn.dataset.prompt);
  });
});

keyCheckBtn.addEventListener('click', async () => {
  const res = await fetch('/api/cloud-key-check', { method: 'POST' });
  const data = await res.json();
  keyBadge.textContent = `Cloud NLU: ${data.status}`;
  spokenReply.textContent = data.message;
});

loadState();
