# 🎙️ VaaniSet — Zero-Key Voice Receipt Engine for Bharat

> **Speak in Hinglish, Tenglish, or English. Get explicit confirmation before anything locks. Walk away with a spoken read-back receipt.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![Gunicorn](https://img.shields.io/badge/Gunicorn-WSGI-499848)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![API Keys Required](https://img.shields.io/badge/API%20Keys%20Required-None-0b6e66)

Everyday life in Indian households and local shops rarely happens in one clean language or a calm room—it happens over noisy streets, quick Hinglish or Tenglish phrases, shared family care, and neighborhood `khata` or clinic coordination. **VaaniSet** turns spoken requests into clear confirmation prompts, noisy-speech recovery chips, and an auditable **Spoken Receipt Ledger**—running immediately on port `3000` with zero secret keys required.

---

## ⚡ Why VaaniSet Hits Different

* **Code-Mixed Voice Intelligence:** Understands Hinglish, Tenglish, and English cues across healthcare, civic services, and local trade.
* **Confirmation Before Commitment:** High-stakes actions—booking clinic slots, locking civic/utility tickets, or confirming kirana/chemist orders—pause for explicit **Confirm & Issue Receipt** or **Cancel** so nothing is locked by accident.
* **Noisy-Speech Recovery:** Clipped or noisy inputs trigger clarifying prompts and one-tap recovery chips instead of dead ends.
* **Role-Aware Profiles:** Switch between **Caregiver / Household Lead** and **Senior / Elder (Amma, 66)** plus language mix preferences on the fly.
* **Read-Aloud + Spoken Receipt Ledger:** Speaks replies aloud via browser speech synthesis and records every verified or confirmed action with a receipt code, theme, actor, timestamp, and spoken proof.
* **Runs Out of the Box (`key not set`):** Works completely standalone without `.env` files or cloud API keys.

---

## 🧭 Three Core Workflows

| Theme | What You Can Ask or Tap | How VaaniSet Responds |
| :--- | :--- | :--- |
| **Healthcare Access** | Clinic slots (BP/general physician or ENT) & lab reports (blood/lipid or thyroid panels) | Reads report readiness aloud with a verified receipt, or asks for confirmation with doctor, slot, and fee details before booking. |
| **Public Infrastructure & Civic Services** | Electricity meter/bill grievances or ward water/streetlight checks | Surfaces the service, reference code, time window, and pending amount (when applicable) for confirmation and receipt generation. |
| **Livelihoods & Small Business** | Kir
