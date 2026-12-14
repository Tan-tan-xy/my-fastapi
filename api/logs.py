from fastapi import APIRouter, HTTPException

from content.seed import LOGS
from schemas import LogDetail, LogPage

router = APIRouter()


@router.get("/logs", response_model=LogPage)
def list_logs(limit: int = 10, offset: int = 0):
    ordered = sorted(LOGS, key=lambda item: item["published_at"], reverse=True)
    items = [{k: v for k, v in item.items() if k != "content_md"} for item in ordered]
    return {"items": items[offset : offset + limit], "total": len(items)}


@router.get("/logs/{log_id}", response_model=LogDetail)
def get_log(log_id: int):
    for item in LOGS:
        if item["id"] == log_id:
            return item
    raise HTTPException(status_code=404, detail="这篇日志不存在")
