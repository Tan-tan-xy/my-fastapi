"""接口数据模型：前后端共享的形状定义（snake_case）。"""
from typing import Literal

from pydantic import BaseModel, Field


class SocialLink(BaseModel):
    label: str
    url: str


class Profile(BaseModel):
    name: str
    avatar_url: str = ""
    tagline: str = ""
    bio: str = ""
    location: str = ""
    email: str = ""
    socials: list[SocialLink] = Field(default_factory=list)


class Project(BaseModel):
    id: int
    title: str
    summary: str
    cover_url: str | None = None
    tags: list[str] = Field(default_factory=list)
    repo_url: str | None = None
    demo_url: str | None = None
    featured: bool = False


class ProjectPage(BaseModel):
    items: list[Project]
    total: int


class DiaryItem(BaseModel):
    id: int
    title: str
    excerpt: str
    published_at: str
    tags: list[str] = Field(default_factory=list)


class DiaryDetail(DiaryItem):
    content_md: str


class DiaryPage(BaseModel):
    items: list[DiaryItem]
    total: int


class ContactIn(BaseModel):
    name: str
    email: str
    message: str


class ContactOut(BaseModel):
    ok: bool
    id: int


class Health(BaseModel):
    status: Literal["ok"]
    time: str
