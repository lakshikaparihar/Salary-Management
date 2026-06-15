from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.api.employees.helper import empty_grouped_salary_insights, empty_salary_insights
from app.api.employees.schema import EmployeeCreate, EmployeeUpdate


def list_employees(db: Session, page: int, page_size: int) -> dict:
    return {"items": [], "total": 0, "page": page, "page_size": page_size}


def create_employee(db: Session, payload: EmployeeCreate) -> None:
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Employee creation will be implemented with database persistence.",
    )


def get_employee(db: Session, employee_id: UUID) -> None:
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail=f"Employee lookup is not implemented yet for id {employee_id}.",
    )


def update_employee(db: Session, employee_id: UUID, payload: EmployeeUpdate) -> None:
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail=f"Employee update is not implemented yet for id {employee_id}.",
    )


def delete_employee(db: Session, employee_id: UUID) -> None:
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail=f"Employee delete is not implemented yet for id {employee_id}.",
    )


def get_salary_insights(db: Session) -> dict:
    return empty_salary_insights()


def get_salary_insights_by_group(db: Session, group_by: str) -> dict:
    return empty_grouped_salary_insights()
