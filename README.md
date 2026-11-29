

# ⚡ VaaniSet
### Bolne Se Kaam Hota Hai.
**Voice-First Actions, Safe Confirmations & Spoken Receipts for Bharat.**

<p align="center">
  <b>Speak Naturally. Confirm Safely. Get Things Done.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/BUILD%20FOR-BHARAT-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Flask-3.1-black?style=for-the-badge&logo=flask" />
  <img src="https://img.shields.io/badge/Gunicorn-WSGI-499848?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker" />
  <img src="https://img.shields.io/badge/API%20Keys-0%20Required-0b6e66?style=for-the-badge" />
</p>

---

## 🇮🇳 THE VISION

**What if getting everyday things done was as simple as speaking?**

India communicates differently. From Hinglish and Tenglish to regional expressions mixed with English, everyday conversations are naturally multilingual.

Yet, most digital platforms expect people to type, navigate complex interfaces and communicate in rigid languages.

**VaaniSet changes that.**

VaaniSet is a voice-first household and neighborhood receipt engine that transforms everyday spoken requests into structured actions, ensures explicit confirmation before important actions are locked, and generates a persistent **Spoken Receipt Ledger** as proof.

> Not another chatbot. A voice-to-action system with proof.

---

## 🎯 THE PROBLEM

| Challenge | Our Solution |
|---|---|
| Language barriers | Hinglish, Tenglish & English-friendly interaction |
| Background noise | Recovery chips and clarification |
| Misheard instructions | Two-step confirmation gate |
| Complex digital interfaces | Natural voice-first interaction |
| Missing transaction proof | Spoken Receipt Ledger |
| Accessibility barriers | Read-aloud responses |

**Our philosophy:** Technology should adapt to how Bharat communicates, not the other way around.

---

## ⚡ CORE FEATURES

### 🎙️ 01. Voice-First Interaction
Speak naturally, type a request or select a sample prompt. No complicated navigation required.

### 🧠 02. Intent & Code-Mix Router
A Python-powered routing system interprets user requests and directs them to the appropriate workflow.

### 🔄 03. Intelligent Recovery
Unclear, noisy or incomplete inputs trigger recovery chips and clarification instead of blindly proceeding.

### 🛡️ 04. Safe Confirmation Gate
Important actions are never silently finalized.

- Review the interpreted request.
- Verify the details.
- Confirm and issue the receipt.
- Cancel safely without locking the action.

### 🔊 05. Spoken Responses
Read-aloud responses make digital interactions more accessible and convenient.

### 🧾 06. Spoken Receipt Ledger
Successfully confirmed interactions generate structured receipts that users can revisit.

**Every confirmed action deserves a clear record.**

---

## 🔄 HOW VAANISET WORKS

```text
       🎙️ VOICE / ⌨️ TEXT / SAMPLE PROMPT
                       |
                       ▼
              PYTHON INTENT ROUTER
                       |
                       ▼
             LANGUAGE & INTENT ANALYSIS
                       |
          ┌────────────┼────────────┐
          ▼            ▼            ▼
       UNCLEAR       STATUS      ACTION NEEDS
        INPUT        REQUEST     CONFIRMATION
          |            |            |
          ▼            ▼            ▼
      RECOVERY      VERIFIED    CONFIRMATION
       CHIPS         RECEIPT        GATE
          |            |        ┌────┴────┐
          |            |        ▼         ▼
          |            |     CONFIRM   CANCEL
          |            |        |         |
          |            |        ▼         ▼
          |            |     RECEIPT   SAFE ABORT
          |            |        |
          └────────────┴────────┘
                       |
                       ▼
              SPOKEN RECEIPT LEDGER
                       |
                       ▼
                READ-ALOUD RESPONSE
```

---

## 🏗️ SYSTEM ARCHITECTURE

```text
┌──────────────────────────────────────┐
│           USER INTERFACE             │
│     Browser Voice + Text Interface   │
└──────────────────┬───────────────────┘
                   |
                   ▼
┌──────────────────────────────────────┐
│            FLASK BACKEND             │
│                                      │
│  • Request Handling                  │
│  • Intent Classification             │
│  • Code-Mix Routing                  │
│  • Noise Recovery                    │
└──────────────────┬───────────────────┘
                   |
                   ▼
┌──────────────────────────────────────┐
│          ACTION CONTROL LAYER        │
│                                      │
│  • Confirmation Validation           │
│  • Safe Cancellation                 │
│  • Receipt Generation                │
└──────────────────┬───────────────────┘
                   |
                   ▼
┌──────────────────────────────────────┐
│           RECEIPT LEDGER             │
│                                      │
│  • Structured Records                │
│  • Reference Information             │
│  • Confirmed Interaction History     │
└──────────────────────────────────────┘
```

---

## 🌍 REAL-WORLD APPLICATIONS

| Use Case | Example |
|---|---|
| 🏠 Household Coordination | "Milk order confirm cheyyala?" |
| 🏘️ Civic Requests | "Street light complaint register cheyyi." |
| 🛒 Local Shopping | "Two packets rice order cheyyali." |
| 📅 Appointment Coordination | "Tomorrow evening slot check cheyyi." |
| 👨‍👩‍👧 Family Communication | "What was confirmed yesterday?" |

*External purchases, bookings and civic submissions require corresponding service integrations.*

---

## 🛠️ TECHNOLOGY STACK

| Component | Technology |
|---|---|
| Backend | Python 3.12 |
| Framework | Flask 3.1 |
| Application Server | Gunicorn |
| Frontend | HTML, CSS, JavaScript |
| Voice Interface | Browser Speech APIs |
| Deployment | Docker & Docker Compose |
| Application Port | 3000 |

**Lightweight. Deployment-ready. Zero mandatory external API keys.**

---

## 🚀 QUICK START

### Prerequisites
- Python 3.12+
- Git
- Modern web browser
- Docker (optional)

### 1. Clone Repository

```bash
git clone YOUR_REPOSITORY_URL
cd VaaniSet
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Application

```bash
python app.py
```

### 4. Open in Browser

```text
http://localhost:3000
```

### Docker Deployment

```bash
docker compose up --build
```

---

## 🏆 WHY VAANISET?

| Innovation | Impact |
|---|---|
| Bharat-first interaction | Natural multilingual communication |
| Safety-first architecture | Reduced accidental actions |
| Voice accessibility | Easier digital participation |
| Receipt-based accountability | Verifiable interaction history |
| Lightweight architecture | Simple deployment |

### Our Competitive Advantage

**1. Language Inclusivity** — Designed around real Indian communication patterns.

**2. Action Safety** — Explicit confirmation before important actions.

**3. Noise Resilience** — Recovery and clarification for uncertain input.

**4. Digital Accountability** — A structured receipt instead of a disappearing conversation.

**5. Accessibility** — Voice input and spoken responses.

---

## 🔮 FUTURE ROADMAP

- [ ] Expanded Indian regional language support.
- [ ] Improved speech recognition in noisy environments.
- [ ] Permission-controlled family receipt sharing.
- [ ] WhatsApp integration.
- [ ] UPI and local merchant integrations.
- [ ] Civic service integrations.
- [ ] Advanced multilingual intent understanding.

---

## 💡 OUR BIGGER VISION

We imagine a Bharat where accessing digital services does not require technical knowledge, complicated interfaces or perfect English.

A Bharat where people can simply:

**SPEAK → UNDERSTAND → CONFIRM → GET PROOF.**

VaaniSet is a step towards that future.

---

<p align="center">
  <h2>⚡ VAANISET</h2>
  <h3>Bolne Se Kaam Hota Hai.</h3>
  <i>Making every spoken action clearer, safer and accountable.</i>
  <br/><br/>
  <b>Built with ❤️ for Build for Bharat</b>
</p>

## 🇮🇳 THE VISION

**What if getting everyday things done was as simple as speaking?**

India communicates differently. From Hinglish and Tenglish to regional expressions mixed with English, everyday conversations are naturally multilingual.

Yet, most digital platforms expect people to type, navigate complex interfaces and communicate in rigid languages.

**VaaniSet changes that.**

VaaniSet is a voice-first household and neighborhood receipt engine that transforms everyday spoken requests into structured actions, ensures explicit confirmation before important actions are locked, and generates a persistent **Spoken Receipt Ledger** as proof.

> Not another chatbot. A voice-to-action system with proof.

---

## 🎯 THE PROBLEM

| Challenge | Our Solution |
|---|---|
| Language barriers | Hinglish, Tenglish & English-friendly interaction |
| Background noise | Recovery chips and clarification |
| Misheard instructions | Two-step confirmation gate |
| Complex digital interfaces | Natural voice-first interaction |
| Missing transaction proof | Spoken Receipt Ledger |
| Accessibility barriers | Read-aloud responses |

**Our philosophy:** Technology should adapt to how Bharat communicates, not the other way around.

---

## ⚡ CORE FEATURES

### 🎙️ 01. Voice-First Interaction
Speak naturally, type a request or select a sample prompt. No complicated navigation required.

### 🧠 02. Intent & Code-Mix Router
A Python-powered routing system interprets user requests and directs them to the appropriate workflow.

### 🔄 03. Intelligent Recovery
Unclear, noisy or incomplete inputs trigger recovery chips and clarification instead of blindly proceeding.

### 🛡️ 04. Safe Confirmation Gate
Important actions are never silently finalized.

- Review the interpreted request.
- Verify the details.
- Confirm and issue the receipt.
- Cancel safely without locking the action.

### 🔊 05. Spoken Responses
Read-aloud responses make digital interactions more accessible and convenient.

### 🧾 06. Spoken Receipt Ledger
Successfully confirmed interactions generate structured receipts that users can revisit.

**Every confirmed action deserves a clear record.**

---

## 🔄 HOW VAANISET WORKS

```text
       🎙️ VOICE / ⌨️ TEXT / SAMPLE PROMPT
                       |
                       ▼
              PYTHON INTENT ROUTER
                       |
                       ▼
             LANGUAGE & INTENT ANALYSIS
                       |
          ┌────────────┼────────────┐
          ▼            ▼            ▼
       UNCLEAR       STATUS      ACTION NEEDS
        INPUT        REQUEST     CONFIRMATION
          |            |            |
          ▼            ▼            ▼
      RECOVERY      VERIFIED    CONFIRMATION
       CHIPS         RECEIPT        GATE
          |            |        ┌────┴────┐
          |            |        ▼         ▼
          |            |     CONFIRM   CANCEL
          |            |        |         |
          |            |        ▼         ▼
          |            |     RECEIPT   SAFE ABORT
          |            |        |
          └────────────┴────────┘
                       |
                       ▼
              SPOKEN RECEIPT LEDGER
                       |
                       ▼
                READ-ALOUD RESPONSE
```

---

## 🏗️ SYSTEM ARCHITECTURE

```text
┌──────────────────────────────────────┐
│           USER INTERFACE             │
│     Browser Voice + Text Interface   │
└──────────────────┬───────────────────┘
                   |
                   ▼
┌──────────────────────────────────────┐
│            FLASK BACKEND             │
│                                      │
│  • Request Handling                  │
│  • Intent Classification             │
│  • Code-Mix Routing                  │
│  • Noise Recovery                    │
└──────────────────┬───────────────────┘
                   |
                   ▼
┌──────────────────────────────────────┐
│          ACTION CONTROL LAYER        │
│                                      │
│  • Confirmation Validation           │
│  • Safe Cancellation                 │
│  • Receipt Generation                │
└──────────────────┬───────────────────┘
                   |
                   ▼
┌──────────────────────────────────────┐
│           RECEIPT LEDGER             │
│                                      │
│  • Structured Records                │
│  • Reference Information             │
│  • Confirmed Interaction History     │
└──────────────────────────────────────┘
```

---

## 🌍 REAL-WORLD APPLICATIONS

| Use Case | Example |
|---|---|
| 🏠 Household Coordination | "Milk order confirm cheyyala?" |
| 🏘️ Civic Requests | "Street light complaint register cheyyi." |
| 🛒 Local Shopping | "Two packets rice order cheyyali." |
| 📅 Appointment Coordination | "Tomorrow evening slot check cheyyi." |
| 👨‍👩‍👧 Family Communication | "What was confirmed yesterday?" |

*External purchases, bookings and civic submissions require corresponding service integrations.*

---

## 🛠️ TECHNOLOGY STACK

| Component | Technology |
|---|---|
| Backend | Python 3.12 |
| Framework | Flask 3.1 |
| Application Server | Gunicorn |
| Frontend | HTML, CSS, JavaScript |
| Voice Interface | Browser Speech APIs |
| Deployment | Docker & Docker Compose |
| Application Port | 3000 |

**Lightweight. Deployment-ready. Zero mandatory external API keys.**

---

## 🚀 QUICK START

### Prerequisites
- Python 3.12+
- Git
- Modern web browser
- Docker (optional)

### 1. Clone Repository

```bash
git clone YOUR_REPOSITORY_URL
cd VaaniSet
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Application

```bash
python app.py
```

### 4. Open in Browser

```text
http://localhost:3000
```

### Docker Deployment

```bash
docker compose up --build
```

---

## 🏆 WHY VAANISET?

| Innovation | Impact |
|---|---|
| Bharat-first interaction | Natural multilingual communication |
| Safety-first architecture | Reduced accidental actions |
| Voice accessibility | Easier digital participation |
| Receipt-based accountability | Verifiable interaction history |
| Lightweight architecture | Simple deployment |

### Our Competitive Advantage

**1. Language Inclusivity** — Designed around real Indian communication patterns.

**2. Action Safety** — Explicit confirmation before important actions.

**3. Noise Resilience** — Recovery and clarification for uncertain input.

**4. Digital Accountability** — A structured receipt instead of a disappearing conversation.

**5. Accessibility** — Voice input and spoken responses.

---

## 🔮 FUTURE ROADMAP

- [ ] Expanded Indian regional language support.
- [ ] Improved speech recognition in noisy environments.
- [ ] Permission-controlled family receipt sharing.
- [ ] WhatsApp integration.
- [ ] UPI and local merchant integrations.
- [ ] Civic service integrations.
- [ ] Advanced multilingual intent understanding.

---

## 💡 OUR BIGGER VISION

We imagine a Bharat where accessing digital services does not require technical knowledge, complicated interfaces or perfect English.

A Bharat where people can simply:

**SPEAK → UNDERSTAND → CONFIRM → GET PROOF.**

VaaniSet is a step towards that future.

---

<p align="center">
  <h2>⚡ VAANISET</h2>
  <h3>Bolne Se Kaam Hota Hai.</h3>
  <i>Making every spoken action clearer, safer and accountable.</i>
  <br/><br/>
  <b>Built with ❤️ for Build for Bharat — Round 2</b>
</p>
