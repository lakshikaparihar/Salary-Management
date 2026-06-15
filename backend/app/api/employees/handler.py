from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.employees import service
from app.api.employees.schema import (
    EmployeeCreate,
    EmployeeListResponse,
    EmployeeRead,
    EmployeeUpdate,
    SalaryInsightGroupResponse,
    SalaryInsightResponse,
)
from app.core.database import get_db

router = APIRouter()


@router.get("", response_model=EmployeeListResponse)
def list_employees(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db),
) -> dict:
    return service.list_employees(db=db, page=page, page_size=page_size)


@router.post("", response_model=EmployeeRead, status_code=status.HTTP_201_CREATED)
def create_employee(payload: EmployeeCreate, db: Session = Depends(get_db)) -> None:
    return service.create_employee(db=db, payload=payload)


@router.get("/insights", response_model=SalaryInsightResponse)
def get_salary_insights(db: Session = Depends(get_db)) -> dict:
    return service.get_salary_insights(db=db)


@router.get("/insights/by-department", response_model=SalaryInsightGroupResponse)
def get_salary_insights_by_department(db: Session = Depends(get_db)) -> dict:
    return service.get_salary_insights_by_group(db=db, group_by="department")


@router.get("/insights/by-country", response_model=SalaryInsightGroupResponse)
def get_salary_insights_by_country(db: Session = Depends(get_db)) -> dict:
    return service.get_salary_insights_by_group(db=db, group_by="country")


@router.get("/insights/by-level", response_model=SalaryInsightGroupResponse)
def get_salary_insights_by_level(db: Session = Depends(get_db)) -> dict:
    return service.get_salary_insights_by_group(db=db, group_by="level")


@router.get("/{employee_id}", response_model=EmployeeRead)
def get_employee(employee_id: UUID, db: Session = Depends(get_db)) -> None:
    return service.get_employee(db=db, employee_id=employee_id)


@router.put("/{employee_id}", response_model=EmployeeRead)
def update_employee(
    employee_id: UUID, payload: EmployeeUpdate, db: Session = Depends(get_db)
) -> None:
    return service.update_employee(db=db, employee_id=employee_id, payload=payload)


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: UUID, db: Session = Depends(get_db)) -> None:
    return service.delete_employee(db=db, employee_id=employee_id)
