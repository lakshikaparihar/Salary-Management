from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.departments import service
from app.api.departments.schema import DepartmentListResponse
from app.core.database import get_db

router = APIRouter()


@router.get("", response_model=DepartmentListResponse)
def list_departments(db: Session = Depends(get_db)) -> dict:
    return service.list_departments(db=db)
