from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db
from app.security import get_current_user

router = APIRouter(prefix="/api/v1", tags=["Announcements & Settings"])


@router.get("/announcements", response_model=list[schemas.AnnouncementResponse])
def list_announcements(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return list(db.scalars(select(models.Announcement).order_by(models.Announcement.published_at.desc())).all())


@router.get("/store-settings", response_model=schemas.StoreSettingResponse | None)
def get_store_settings(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return db.scalar(select(models.StoreSetting).where(models.StoreSetting.id == 1))
