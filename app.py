```python
import os
import re
import random
from datetime import datetime
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

PORT = int(os.environ.get("PORT", "3000"))
OPENAI_KEY = os.environ.get("OPENAI_API_KEY", "key_not_set")
GEMINI_KEY = os.environ.get("GEMINI_API_KEY", "key_not_set")


def is_key_configured(val: str) -> bool:
    if not val:
        return False
    cleaned = val.strip().lower()
    if not cleaned:
        return False
    blocked_markers = ("key_not_set", "your_", "placeholder", "changeme", "none")
    return not any(marker in cleaned for marker in blocked_markers)


STATE = {
    "household": "Secunderabad & RK Puram Family Mesh",
    "clinics": [
        {
            "id": "cl-1",
            "doctor": "Dr. Kavitha Rao",
            "specialty": "General Physician & BP",
            "clinic_name": "Narayanguda Care Clinic",
            "slot": "Tomorrow 9:30 AM",
            "fee": 400,
        },
        {
            "id": "cl-2",
            "doctor": "Dr. Vikram Kulkarni",
            "specialty": "ENT Specialist",
            "clinic_name": "Secunderabad ENT Centre",
            "slot": "Tomorrow 11:15 AM",
            "fee": 550,
        },
    ],
    "labs": [
        {
            "id": "lab-1",
            "patient": "Amma",
            "test": "Blood & Lipid Panel",
            "status": "Ready",
            "detail": "Fasting sugar 104 mg/dL, BP logged; summary ready to read aloud.",
        },
        {
            "id": "lab-2",
            "patient": "Tataji",
            "test": "Thyroid TSH Panel",
            "status": "Pending",
            "detail": "Sample collected at 7:30 AM; report expected today by 4:30 PM.",
        },
    ],
    "civic_services": [
        {
            "id": "civ-1",
            "service_type": "Electricity Meter & Bill Grievance",
            "reference_code": "TSSPDCL-SEC-8841",
            "window": "Tomorrow 10:00 AM - 12:00 PM",
            "status": "Open Ticket Drafted",
            "amount_due": 1420,
        },
        {
            "id": "civ-2",
            "service_type": "Ward Water Supply & Streetlight Check",
            "reference_code": "GHMC-RKP-3092",
            "window": "Today 5:00 PM Slot",
            "status": "Scheduled Check",
            "amount_due": 0,
        },
    ],
    "livelihoods": [
        {
            "id": "liv-1",
            "merchant": "Lakshmi Kirana & Provision",
            "item": "Monthly Rice, Dal & Oil Restock + Ledger Entry",
            "amount": 1860,
            "credit_status": "Khata Confirmed",
            "slot": "Today 6:15 PM Delivery/Pickup",
        },
        {
            "id": "liv-2",
            "merchant": "Arogya Chemist & Refill Desk",
            "item": "Telmisartan 40mg (BP Tablet) Refill",
            "amount": 185,
            "credit_status": "Ready for Dispatch",
            "slot": "Tomorrow 8:30 AM",
        },
    ],
    "receipts": [
        {
            "id": "rcp-seed-1",
            "receipt_code": "VS-2026-901",
            "theme": "Healthcare access",
            "actor": "Amma (Voice)",
            "time": "Today, 8:20 AM",
            "spoken_proof": "Verified Blood & Lipid Panel status is Ready; shared summary with caregiver log.",
            "status": "VERIFIED",
        },
        {
            "id": "rcp-seed-2",
            "receipt_code": "VS-2026-902",
            "theme": "Livelihoods and small business",
            "actor": "Roshini (Voice)",
            "time": "Yesterday, 7:35 PM",
            "spoken_proof": "Logged monthly provision order with Lakshmi Kirana for ₹1,860 with spoken confirmation.",
            "status": "CONFIRMED",
        },
    ],
}


def get_key_status() -> dict:
    return {
        "OPENAI_API_KEY": "configured" if is_key_configured(OPENAI_KEY) else "key not set",
        "GEMINI_API_KEY": "configured" if is_key_configured(GEMINI_KEY) else "key not set",
    }


def detect_language(utterance: str, fallback: str) -> str:
    q = (utterance or "").lower()
    if re.search(r"\b(repu|poddu|naku|cheyandi|undi|kavali|current|bill|kirana|amma|nanna)\b", q):
        return "Telugu / Tenglish"
    if re.search(r"\b(kal|subah|shaam|bijli|bill|dawai|goli|aayi kya|batao|karo|kirana|khata)\b", q):
        return "Hindi / Hinglish"
    return fallback or "Hinglish / Tenglish / English"


def make_spoken_reply(lang: str, en_msg: str, hi_msg: str, te_msg: str) -> str:
    if "Telugu" in lang:
        return f"{te_msg} ({en_msg})"
    if "Hindi" in lang:
        return f"{hi_msg} ({en_msg})"
    return en_msg


def next_receipt_code() -> str:
    num = random.randint(100, 999)
    stamp = datetime.utcnow().strftime("%m%d")
    return f"VS-{stamp}-{num}"


def analyze_voice_input(utterance: str, role: str, lang_pref: str) -> dict:
    raw = (utterance or "").strip()
    q = raw.lower()
    lang = detect_language(raw, lang_pref)
    words = [w for w in q.split() if w]

    is_noisy = bool(re.search(r"\b(noise|muffled|unclear|traffic|horn|cut off|shor|barking|crowd)\b", q))
    has_domain_word = bool(
        re.search(r"\b(report|bp|slot|doctor|bill|bijli|current|kirana|khata|refill|tablet)\b", q)
    )
    if is_noisy or (len(words) <= 2 and not has_domain_word):
        return {
            "status": "needs_clarification",
            "theme": "Everyday access for all",
            "intent": "noise_recovery",
            "lang": lang,
            "reply": make_spoken_reply(
                lang,
                "Background noise clipped part of your voice. Did you mean a doctor slot, lab report, electricity/civic issue, or kirana/medicine order?",
                "Aas-paas ke shor se poori baat saaf nahi aayi. Kya aapko doctor slot, lab report, bijli/civic complaint, ya kirana/dawai order chahiye?",
                "Background noise valla konchem clear ga vinapadaledu. Doctor slot, lab report, electricity/civic issue, leda kirana/medicine order kavala?",
            ),
            "recoveryChips": [
                "Book BP doctor slot tomorrow morning",
                "Check electricity bill complaint status",
                "Log kirana ration order for ₹1860",
            ],
        }

    if re.search(r"\b(bill|bijli|current|electricity|water|ghmc|tsspdcl|civic|complaint|streetlight|meter)\b", q):
        civ = (
            STATE["civic_services"][1]
            if re.search(r"\b(water|street|ghmc)\b", q)
            else STATE["civic_services"][0]
        )
        due_part = f" — Bill ₹{civ['amount_due']}" if civ["amount_due"] else ""
        spoken_due = f", pending bill ₹{civ['amount_due']}" if civ["amount_due"] else ""
        hi_due = f", bill ₹{civ['amount_due']} hai" if civ["amount_due"] else ""
        te_due = f", bill ₹{civ['amount_due']}" if civ["amount_due"] else ""
        return {
            "status": "pending_confirmation",
            "theme": "Public infrastructure and civic services",
            "intent": "confirm_civic_action",
            "lang": lang,
            "payload": civ,
            "confirmText": f"Confirm filing/updating {civ['service_type']} ({civ['reference_code']}) for {civ['window']}{due_part}?",
            "reply": make_spoken_reply(
                lang,
                f"Found {civ['service_type']} under reference {civ['reference_code']} for {civ['window']}{spoken_due}. Should I lock this civic action and generate a receipt?",
                f"{civ['service_type']} ({civ['reference_code']}) ke liye {civ['window']} ka slot mila{hi_due}. Kya main iski voice receipt confirm kar doon?",
                f"{civ['service_type']} ({civ['reference_code']}) kosam {civ['window']} slot undi{te_due}. Confirm chesi receipt generate cheyala?",
            ),
        }

    if re.search(r"\b(kirana|khata|merchant|shop|dukaan|order|ration|refill|tablet|dawai|goli|chemist)\b", q):
        liv = (
            STATE["livelihoods"][1]
            if re.search(r"\b(tablet|dawai|goli|refill|chemist|bp)\b", q)
            else STATE["livelihoods"][0]
        )
        return {
            "status": "pending_confirmation",
            "theme": "Livelihoods and small business",
            "intent": "confirm_livelihood_order",
            "lang": lang,
            "payload": liv,
            "confirmText": f"Confirm {liv['item']} with {liv['merchant']} for ₹{liv['amount']} ({liv['slot']})?",
            "reply": make_spoken_reply(
                lang,
                f"{liv['merchant']} has {liv['item']} listed at ₹{liv['amount']} for {liv['slot']}. Should I confirm this spoken order and save a receipt?",
                f"{liv['merchant']} par {liv['item']} ₹{liv['amount']} mein {liv['slot']} ke liye tayyar hai. Kya main order confirm kar doon?",
                f"{liv['merchant']} lo {liv['item']} ₹{liv['amount']} ki {liv['slot']} ki undi. Order confirm chesi receipt ivvala?",
            ),
        }

    if re.search(r"\b(report|lab|blood|lipid|thyroid|test|aayi|vachinda|result)\b", q):
        lab = STATE["labs"][1] if re.search(r"\b(thyroid|tataji)\b", q) else STATE["labs"][0]
        actor = "Amma (Voice)" if role == "older_adult" else "Roshini (Voice)"
        return {
            "status": "completed",
            "theme": "Healthcare access",
            "intent": "check_lab_report",
            "lang": lang,
            "payload": lab,
            "receipt": {
                "theme": "Healthcare access",
                "actor": actor,
                "spoken_proof": f"Read aloud {lab['patient']}'s {lab['test']} status ({lab['status']}): {lab['detail']}",
            },
            "reply": make_spoken_reply(
                lang,
                f"{lab['patient']}'s {lab['test']} is {lab['status']}. {lab['detail']}",
                f"{lab['patient']} ki {lab['test']} report {lab['status']} hai. {lab['detail']}",
                f"{lab['patient']} {lab['test']} report ippudu {lab['status']} ga undi. {lab['detail']}",
            ),
        }

    clinic = STATE["clinics"][1] if re.search(r"\b(ent|ear|nose|throat|kulkarni)\b", q) else STATE["clinics"][0]
    return {
        "status": "pending_confirmation",
        "theme": "Healthcare access",
        "intent": "confirm_clinic_slot",
        "lang": lang,
        "payload": clinic,
        "confirmText": f"Confirm appointment with {clinic['doctor']} ({clinic['specialty']}) at {clinic['clinic_name']} for {clinic['slot']} — Fee ₹{clinic['fee']}?",
        "reply": make_spoken_reply(
            lang,
            f"Available slot: {clinic['doctor']} ({clinic['specialty']}) at {clinic['clinic_name']}, {clinic['slot']}, fee ₹{clinic['fee']}. Should I book this and issue a voice receipt?",
            f"{clinic['clinic_name']} mein {clinic['doctor']} ({clinic['specialty']}) ka slot {clinic['slot']} par hai, fee ₹{clinic['fee']}. Kya main book kar doon?",
            f"{clinic['clinic_name']} lo {clinic['doctor']} ({clinic['specialty']}) slot {clinic['slot']} ki undi, fee ₹{clinic['fee']}. Book cheyala?",
        ),
    }


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/health")
def health():
    return jsonify(
        {
            "status": "ok",
            "app": "VaaniSet",
            "runtime": "python-flask",
            "port": PORT,
            "keys": get_key_status(),
        }
    )


@app.get("/api/state")
def get_state():
    return jsonify(
        {
            **STATE,
            "keyStatus": get_key_status(),
        }
    )


@app.post("/api/voice/run")
def voice_run():
    data = request.get_json(silent=True) or {}
    utterance = (data.get("utterance") or "").strip()
    if not utterance:
        return jsonify({"error": "Please speak or enter a voice request."}), 400

    role = data.get("role") or "caregiver"
    lang_style = data.get("languageStyle") or "Hinglish / Tenglish / English"
    output = analyze_voice_input(utterance, role, lang_style)

    if output.get("status") == "completed" and output.get("receipt"):
        STATE["receipts"].insert(
            0,
            {
                "id": f"rcp-{int(datetime.utcnow().timestamp() * 1000)}",
                "receipt_code": next_receipt_code(),
                "time": "Just now",
                "status": "VERIFIED",
                **output["receipt"],
            },
        )

    return jsonify(output)


@app.post("/api/voice/confirm")
def voice_confirm():
    data = request.get_json(silent=True) or {}
    confirmed = bool(data.get("confirmed"))
    role = data.get("role") or "caregiver"
    actor = "Amma (Voice)" if role == "older_adult" else "Roshini (Voice)"

    if not confirmed:
        return jsonify(
            {
                "confirmed": False,
                "reply": "Cancelled safely. Nothing was booked or charged. Speak another request whenever you are ready.",
            }
        )

    intent = data.get("intent")
    theme = data.get("theme") or "Everyday access for all"
    payload = data.get("payload") or {}

    proof_text = "Spoken action confirmed."
    if intent == "confirm_clinic_slot" and payload:
        proof_text = (
            f"Booked {payload.get('doctor')} ({payload.get('specialty')}) at "
            f"{payload.get('clinic_name')} for {payload.get('slot')} (Fee ₹{payload.get('fee')})."
        )
    elif intent == "confirm_civic_action" and payload:
        proof_text = (
            f"Confirmed {payload.get('service_type')} [{payload.get('reference_code')}] "
            f"for {payload.get('window')}."
        )
    elif intent == "confirm_livelihood_order" and payload:
        proof_text = (
            f"Confirmed {payload.get('item')} with {payload.get('merchant')} "
            f"for ₹{payload.get('amount')} ({payload.get('slot')})."
        )

    code = next_receipt_code()
    STATE["receipts"].insert(
        0,
        {
            "id": f"rcp-{int(datetime.utcnow().timestamp() * 1000)}",
            "receipt_code": code,
            "theme": theme,
            "actor": actor,
            "time": "Just now",
            "spoken_proof": proof_text,
            "status": "CONFIRMED",
        },
    )

    return jsonify(
        {
            "confirmed": True,
            "receipt_code": code,
            "reply": f"Confirmed! Receipt {code} issued: {proof_text}",
        }
    )


@app.post("/api/cloud-key-check")
def cloud_key_check():
    ready = is_key_configured(OPENAI_KEY) or is_key_configured(GEMINI_KEY)
    return jsonify(
        {
            "configured": ready,
            "status": "configured" if ready else "key not set",
            "message": (
                "Optional cloud model key is configured."
                if ready
                else "key not set — VaaniSet runs completely without keys using its built-in Python voice intent & receipt engine."
            ),
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
