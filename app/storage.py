import json
import os
from datetime import datetime, timezone
from app.models import Lead

LEADS_FILE = "data/leads.json"

def _load() -> list:
    if not os.path.exists(LEADS_FILE):
        return []
    with open(LEADS_FILE) as f:
        return json.load(f)

def _save(leads: list):
    os.makedirs("data", exist_ok=True)
    with open(LEADS_FILE, "w") as f:
        json.dump(leads, f, indent=2, ensure_ascii=False)

def save_lead(lead_data: dict, session_id: str) -> Lead:
    leads = _load()
    lead = Lead(
        **lead_data,
        session_id=session_id,
        timestamp=datetime.now(timezone.utc).isoformat(),
    )
    leads.append(lead.model_dump())
    _save(leads)
    return lead

def get_all_leads() -> list:
    return _load()