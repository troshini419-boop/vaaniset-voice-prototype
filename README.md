# 🔊 VaaniSet
### *Bolne Se Kaam Hota Hai — With Receipts You Can Trust.*

**VaaniSet** is a zero-key, voice-first household and neighborhood receipt engine built for **Build for Bharat (Round 2)** using **Python (Flask + Gunicorn)** and a browser voice UI. Designed for real Indian homes and local shops where speech jumps across **Hinglish, Tenglish, and English**, background noise gets in the way, and every commitment needs clear spoken proof.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=for-the-badge&logo=flask&logoColor=white)
![Gunicorn](https://img.shields.io/badge/Gunicorn-WSGI-499848?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Setup](https://img.shields.io/badge/API%20Keys-0%20Required-0b6e66?style=for-the-badge)

---

## 🔄 How a Voice Turn Works

```text
  [ Mic / Prompt / Text ]
            │
            ▼
  ┌───────────────────┐     unclear / noisy     ┌────────────────────────┐
  │ Python Intent &   │ ──────────────────────► │ Clarification + 1-Tap  │
  │ Language Engine   │                         │ Recovery Chips         │
  └─────────┬─────────┘                         └────────────────────────┘
            │
   ┌────────┴────────┐
   │ instant read    │ needs confirmation
   ▼                 ▼
┌─────────────┐   ┌──────────────────────────────────────────────────────┐
│ Verified    │   │ Confirmation
