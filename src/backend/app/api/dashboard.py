from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import require_read
from app.db.session import get_db
from app.models import User
from app.schemas.dashboard import DashboardSummaryOut
from app.services import dashboard as service

router = APIRouter(prefix="/api/v1/dashboard", tags=["Dashboard"])


@router.get("/summary", response_model=DashboardSummaryOut)
def get_summary(db: Session = Depends(get_db), user: User = Depends(require_read)):
    return service.get_summary(db)
