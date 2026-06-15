from decimal import Decimal


def empty_salary_insights() -> dict[str, Decimal | int]:
    zero = Decimal("0.00")
    return {
        "headcount": 0,
        "total_payroll": zero,
        "average_salary": zero,
        "median_salary": zero,
        "minimum_salary": zero,
        "maximum_salary": zero,
    }


def empty_grouped_salary_insights() -> dict[str, list]:
    return {"items": []}
