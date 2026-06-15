from sqlalchemy.orm import Session


def list_countries(db: Session) -> dict:
    return {"items": []}
