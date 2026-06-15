from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.countries import service
from app.api.countries.schema import CountryListResponse
from app.core.database import get_db

router = APIRouter()


@router.get("", response_model=CountryListResponse)
def list_countries(db: Session = Depends(get_db)) -> dict:
    return service.list_countries(db=db)
