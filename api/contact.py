from datetime import datetime

from fastapi import APIRouter

from content.seed import MESSAGES
from schemas import ContactIn, ContactOut

router = APIRouter()


@router.post("/contact", response_model=ContactOut, status_code=201)
def create_message(payload: ContactIn):
    message = {
        "id": len(MESSAGES) + 1,
        "name": payload.name,
        "email": payload.email,
        "message": payload.message,
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    MESSAGES.append(message)
    return {"ok": True, "id": message["id"]}
