from datetime import datetime

from fastapi import APIRouter

from schemas import Health

router = APIRouter()


@router.get("/health", response_model=Health)
def get_health():
    return {
        "status": "ok",
        "time": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
