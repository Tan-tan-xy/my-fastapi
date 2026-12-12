from fastapi import APIRouter

from content.seed import PROFILE
from schemas import Profile

router = APIRouter()


@router.get("/profile", response_model=Profile)
def get_profile():
    return PROFILE
