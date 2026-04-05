from fastapi import APIRouter
from fastapi.responses import JSONResponse
from app.models import ChatRequest, ChatResponse
from app.llm import chat
from app.storage import save_lead, get_all_leads

router = APIRouter()

# In-memory session store: {session_id: [{"role":..,"content":..}]}
sessions: dict[str, list] = {}

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    # Build or restore session history
    if req.session_id not in sessions:
        sessions[req.session_id] = []

    history = sessions[req.session_id]
    history.append({"role": "user", "content": req.message})

    reply, lead = chat(history)

    history.append({"role": "assistant", "content": reply})
    sessions[req.session_id] = history

    # Persist lead if captured
    saved_lead = None
    if lead:
        lead["language"] = lead.get("language", "unknown")
        saved = save_lead(lead, req.session_id)
        saved_lead = saved.model_dump()

    return ChatResponse(
        reply=reply,
        lead_captured=saved_lead,
        session_id=req.session_id,
    )

@router.get("/leads")
async def get_leads():
    return JSONResponse(content=get_all_leads())

@router.get("/health")
async def health():
    return {"status": "ok"}