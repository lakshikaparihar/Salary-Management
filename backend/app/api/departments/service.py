from sqlalchemy.orm import Session


def list_departments(db: Session) -> dict:
    return {"items": []}
