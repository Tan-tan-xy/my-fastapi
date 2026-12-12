from fastapi import APIRouter

from content.seed import PROJECTS
from schemas import ProjectPage

router = APIRouter()


@router.get("/projects", response_model=ProjectPage)
def list_projects(limit: int = 12, offset: int = 0, featured: bool | None = None):
    items = PROJECTS if featured is None else [p for p in PROJECTS if p["featured"] is featured]
    return {"items": items[offset : offset + limit], "total": len(items)}
