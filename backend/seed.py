from decimal import Decimal
import random

from faker import Faker
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.country import Country
from app.models.department import Department
from app.models.employee import Employee

fake = Faker()

COUNTRIES = [
    ("India", "IN", "INR"),
    ("United States", "US", "USD"),
    ("United Kingdom", "GB", "GBP"),
    ("Germany", "DE", "EUR"),
    ("Canada", "CA", "CAD"),
]

DEPARTMENTS = [
    "Engineering",
    "Product",
    "HR",
    "Finance",
    "Sales",
    "Marketing",
]

JOB_TITLES = [
    "Software Engineer",
    "Senior Software Engineer",
    "Engineering Manager",
    "Product Manager",
    "HR Business Partner",
    "Finance Analyst",
    "Sales Manager",
    "Marketing Specialist",
]

LEVELS = [
    "Junior",
    "Mid",
    "Senior",
    "Lead",
]

EMPLOYMENT_STATUSES = [
    "ACTIVE",
    "ACTIVE",
    "ACTIVE",
    "ACTIVE",
    "ACTIVE",
    "ON_LEAVE",
]


def seed_countries(db: Session) -> None:
    if db.query(Country).count() > 0:
        return

    countries = [
        Country(
            name=name,
            country_code=country_code,
            default_currency=currency,
        )
        for name, country_code, currency in COUNTRIES
    ]

    db.add_all(countries)
    db.commit()

    print("Seeded countries")


def seed_departments(db: Session) -> None:
    if db.query(Department).count() > 0:
        return

    departments = [
        Department(name=name)
        for name in DEPARTMENTS
    ]

    db.add_all(departments)
    db.commit()

    print("Seeded departments")


def get_salary_for_country(country_code: str) -> int:
    if country_code == "IN":
        return random.randint(600_000, 5_000_000)

    if country_code == "US":
        return random.randint(70_000, 250_000)

    if country_code == "GB":
        return random.randint(50_000, 180_000)

    if country_code == "DE":
        return random.randint(55_000, 200_000)

    if country_code == "CA":
        return random.randint(60_000, 190_000)

    return random.randint(50_000, 150_000)


def seed_employees(db: Session, count: int = 10_000) -> None:
    if db.query(Employee).count() > 0:
        print("Employees already seeded")
        return

    countries = db.query(Country).all()
    departments = db.query(Department).all()

    employees = []

    for i in range(count):
        country = random.choice(countries)
        department = random.choice(departments)

        salary = get_salary_for_country(country.country_code)

        employees.append(
            Employee(
                employee_code=f"EMP{i + 1:05d}",
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                email=f"employee{i + 1}@acme.com",
                department_id=department.id,
                country_id=country.id,
                job_title=random.choice(JOB_TITLES),
                level=random.choice(LEVELS),
                employment_status=random.choice(
                    EMPLOYMENT_STATUSES
                ),
                hire_date=fake.date_between(
                    start_date="-10y",
                    end_date="today",
                ),
                currency=country.default_currency,
                annual_salary=Decimal(str(salary)),
            )
        )

    db.bulk_save_objects(employees)
    db.commit()

    print(f"Seeded {count:,} employees")


def main() -> None:
    db = SessionLocal()

    try:
        seed_countries(db)
        seed_departments(db)
        seed_employees(db)
    finally:
        db.close()


if __name__ == "__main__":
    main()