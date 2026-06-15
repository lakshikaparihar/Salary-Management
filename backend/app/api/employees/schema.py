from datetime import date
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmployeeBase(BaseModel):
    employee_code: str = Field(min_length=1, max_length=30)
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    department_id: UUID
    country_id: UUID
    job_title: str = Field(min_length=1, max_length=120)
    level: str = Field(min_length=1, max_length=30)
    employment_status: str = Field(min_length=1, max_length=30)
    hire_date: date
    currency: str = Field(min_length=3, max_length=3)
    annual_salary: Decimal = Field(gt=0, max_digits=12, decimal_places=2)


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=1, max_length=100)
    last_name: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None
    department_id: UUID | None = None
    country_id: UUID | None = None
    job_title: str | None = Field(default=None, min_length=1, max_length=120)
    level: str | None = Field(default=None, min_length=1, max_length=30)
    employment_status: str | None = Field(default=None, min_length=1, max_length=30)
    hire_date: date | None = None
    currency: str | None = Field(default=None, min_length=3, max_length=3)
    annual_salary: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)


class EmployeeRead(EmployeeBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)


class EmployeeListResponse(BaseModel):
    items: list[EmployeeRead]
    total: int
    page: int
    page_size: int


class SalaryInsightResponse(BaseModel):
    headcount: int
    total_payroll: Decimal
    average_salary: Decimal
    median_salary: Decimal
    minimum_salary: Decimal
    maximum_salary: Decimal


class SalaryInsightGroup(BaseModel):
    group: str
    headcount: int
    total_payroll: Decimal
    average_salary: Decimal
    median_salary: Decimal
    minimum_salary: Decimal
    maximum_salary: Decimal


class SalaryInsightGroupResponse(BaseModel):
    items: list[SalaryInsightGroup]
