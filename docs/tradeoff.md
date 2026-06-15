# Tradeoffs And Design Decisions

This document records the product and engineering tradeoffs made during the build. The goal is to show practical judgment: build the salary management workflow well without turning the assessment into an over-complex HR platform.

## 1. Python, FastAPI, PostgreSQL, And Next.js

**Decision:** Use Python + FastAPI for the backend, PostgreSQL for persistence, and Next.js for the UI.

**Why this is a good fit:**

- Python is readable and strong for data-heavy business logic such as salary calculations and seed scripts.
- Python is readable and strong for data-heavy business logic such as salary calculations and seed scripts. We use Faker for the seed generator.
- FastAPI gives typed request validation, clear API structure, and generated OpenAPI documentation with low framework overhead.
- PostgreSQL is a production-grade relational database that supports filtering, sorting, pagination, indexes, and aggregate salary queries.
- Next.js gives a maintainable React structure for an operational HR dashboard.

**Tradeoff:**

- PostgreSQL adds more local setup than SQLite, but it better reflects how real salary data would be stored and queried.
- FastAPI and Next.js are enough for this assessment without introducing a larger enterprise framework.

## 2. Three Main Database Tables

**Decision:** Start with only `employees`, `departments`, and `countries`.

**Why this is a good fit:**

- The product goal is to manage current salary records and answer compensation questions.
- Employees naturally reference departments and countries.
- A small schema is easier to seed, test, review, and extend.

**Tradeoff:**

- We will not store salary history, approval state, payroll runs, benefits, or compensation cycles in V1.
- If auditability becomes a requirement, we can add a `salary_history` table later without changing the core employee directory concept.

## 3. API Folders Match Database Tables

**Decision:** Keep only three feature folders under `api/`: `employees`, `departments`, and `countries`.

```text
api/
  employees/
    handler.py
    service.py
    helper.py
    schema.py
  departments/
    handler.py
    service.py
    schema.py
  countries/
    handler.py
    service.py
    schema.py
```

**Why this is a good fit:**

- The structure is easy to compare with the database model.
- Reviewers can quickly find where each product capability lives.
- Salary insights belong under `employees` because salary is stored on employee records in V1.

**Tradeoff:**

- `employees` will carry both employee CRUD and salary insights.
- If analytics grows into a larger domain, we can split it into a separate `salary_insights` module later.

## 4. Service Layer Handles Database Interaction

**Decision:** Let each feature's `service.py` handle database queries and orchestration.

**Why this is a good fit:**

- It keeps the backend simple and avoids adding a repository layer before there is enough complexity to justify it.
- `handler.py` can stay thin and route-focused.
- `helper.py` can hold pure salary calculation and query helper functions that are easy to unit test.

**Tradeoff:**

- A separate repository layer would improve isolation in a larger system.
- If queries become more complex or reused across features, we can extract repositories later.

## 5. Salary Insights Under Employees

**Decision:** Expose salary insight endpoints under `/api/employees`.

Example endpoints:

- `GET /api/employees/insights`
- `GET /api/employees/insights/by-department`
- `GET /api/employees/insights/by-country`
- `GET /api/employees/insights/by-level`

**Why this is a good fit:**

- The insight data is computed from employee salary records.
- It avoids creating a fourth API folder that does not map to a database table.
- It keeps the first version easier to understand.

**Tradeoff:**

- Analytics is conceptually a separate product capability.
- If future requirements include trends, salary history, equity, bonuses, or compensation planning, a dedicated analytics module may become cleaner.

## 6. Current Salary Only

**Decision:** Store one current annual salary on each employee record.

**Why this is a good fit:**

- It directly supports the required workflow: manage salary data and answer how the organization pays people today.
- It keeps CRUD, seeding, and analytics straightforward.

**Tradeoff:**

- We cannot answer historical questions such as "how did salary change over the last year?"
- Future support for audits and historical reporting would need salary history records.

## 7. Local Currency Storage

**Decision:** Store salary in the employee's local currency and clearly label/group currency in reporting.

**Why this is a good fit:**

- Employees are across multiple countries.
- Local salary amounts are the source data HR usually manages.
- It avoids external exchange-rate dependencies in V1.

**Tradeoff:**

- Cross-country totals are not directly comparable unless grouped by currency.
- Future global reporting could add exchange-rate tables and converted reporting currency fields.

## 8. Backend Pagination And Aggregation

**Decision:** Paginate employee lists in the backend and calculate salary summaries in backend queries.

**Why this is a good fit:**

- The dataset has 10,000 employees, which is small for PostgreSQL but too large to push wholesale into the browser for every interaction.
- The UI stays responsive and receives data already shaped for display.

**Tradeoff:**

- Backend query logic becomes more important and needs tests.
- This is still simpler and safer than client-side processing of the full dataset.

## 9. Future Decisions To Revisit

- Whether delete should be a hard delete or an employment-status change to `inactive`.
- Whether to add authentication and role-based permissions after the core workflow works.
- Whether to support Excel import/export after the first end-to-end version is complete.
- Whether to add a salary history table once audit or trend reporting becomes a requirement.
