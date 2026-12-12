from fastapi import APIRouter, HTTPException

from content.seed import DIARIES
from schemas import DiaryDetail, DiaryPage

router = APIRouter()


@router.get("/diaries", response_model=DiaryPage)
def list_diaries(limit: int = 10, offset: int = 0):
    ordered = sorted(DIARIES, key=lambda d: d["published_at"], reverse=True)
    items = [{k: v for k, v in d.items() if k != "content_md"} for d in ordered]
    return {"items": items[offset : offset + limit], "total": len(items)}


@router.get("/diaries/{diary_id}", response_model=DiaryDetail)
def get_diary(diary_id: int):
    for diary in DIARIES:
        if diary["id"] == diary_id:
            return diary
    raise HTTPException(status_code=404, detail="这篇日记不存在")
