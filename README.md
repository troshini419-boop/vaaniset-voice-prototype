# VaaniSet — Voice-First Care, Civic & Kirana Receipt Engine

**VaaniSet** is a voice-first household and neighborhood co-pilot built for **Build for Bharat (Round 2)** using **Python (Flask + Gunicorn)** and a browser voice interface. It helps families and local shops handle everyday coordination in Hinglish, Tenglish, and English with explicit spoken confirmation and auditable read-back receipts.

## What It Covers
* **Healthcare Access:** Check lab report readiness (such as blood/lipid or thyroid panels) and check clinic slots for general/BP or specialist visits with confirmation before locking.
* **Public Infrastructure & Civic Services:** Look up utility/meter or municipal civic windows (such as electricity bill/meter or ward checks) and confirm actions with a receipt code.
* **Livelihoods & Small Business:** Confirm local kirana ration/ledger (`khata`) orders or chemist refills with clear amount, slot, and receipt tracking.
* **Noisy Speech & Safety Guardrails:** Detects unclear or clipped voice inputs, offers quick recovery options, and requires explicit confirmation before issuing booking/order receipts.

## Run With Docker (No API Keys Required)

1. Make sure **Docker** is running and you are in the project root directory.
2. Start the application:
   ```bash
   docker compose up --build
