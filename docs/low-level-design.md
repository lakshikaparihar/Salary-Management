# Low-Level Design

## Technology Stack

- **Frontend:** Next.js with React
- **Backend:** Python with FastAPI
- **Database:** PostgreSQL
- **Testing:** pytest for backend tests and a React/Next.js test runner for UI behavior

## Why These Frameworks

- **Python**
  - Strong fit for data-heavy business applications and analytics-style salary calculations.
  - Readable syntax helps keep business rules understandable for reviewers and future maintainers.
  - Mature testing, validation, database, and scripting ecosystem for building seed scripts and deterministic tests.

- **FastAPI**
  - Well-suited for typed REST APIs with automatic request validation through Pydantic models.
  - Generates OpenAPI documentation, which makes backend behavior easier to inspect and test.
  - Lightweight enough for the assessment while still being production-friendly for modular routers, services, and dependency injection.

- **PostgreSQL**
  - Relational data is a natural fit for employees, departments, countries, salaries, and aggregate reporting.
  - Supports indexing, filtering, sorting, pagination, and grouped analytics over 10,000 employee records comfortably.
  - Better production choice than an in-memory or file-only store because it models how real HR systems persist sensitive operational data.

- **Next.js**
  - Provides a strong React foundation for building a responsive HR dashboard and data-management workflow.
  - Supports maintainable routing, component structure, and deployment options.
  - Works well with API-backed applications and can evolve later toward server-side rendering or protected routes if needed.

## Application Diagram

VS Code may need the `bierner.markdown-mermaid` extension to render this preview locally. GitHub Markdown should render the diagram automatically.

```mermaid
flowchart LR
    HR[HR Manager] --> UI[Next.js Web App]

    subgraph Frontend[Frontend: Next.js]
        Pages[Dashboard and Employee Directory]
        Components[Filters, Table, Forms, Insight Cards]
        ApiClient[Typed API Client]
        Pages --> Components
        Components --> ApiClient
    end

    subgraph Backend[Backend: FastAPI]
        EmployeesApi[api employees]
        DepartmentsApi[api departments]
        CountriesApi[api countries]
        Services[service.py per feature]
        Helpers[helper.py for pure logic]
        Schemas[Pydantic schemas]
        EmployeesApi --> Services
        DepartmentsApi --> Services
        CountriesApi --> Services
        Services --> Helpers
        Services --> Schemas
    end

    subgraph Database[PostgreSQL]
        Employees[employees]
        Departments[departments]
        Countries[countries]
    end

    ApiClient --> EmployeesApi
    ApiClient --> DepartmentsApi
    ApiClient --> CountriesApi
    Services --> Employees
    Services --> Departments
    Services --> Countries

    Seed[Seed Script: 10000 Employees] --> Database
    Tests[Automated Tests] --> Backend
```

Plain-text fallback:

```text
HR Manager
  -> Next.js web app
    -> dashboard, employee directory, filters, table, forms, insight cards
    -> typed API client
      -> FastAPI backend
        -> api/employees, api/departments, api/countries
        -> Pydantic validation schemas
        -> feature service.py modules
        -> helper.py modules for pure logic
          -> PostgreSQL tables: employees, departments, countries

Seed script writes 10,000 employees into PostgreSQL.
Automated tests cover backend services and API behavior.
```

## Backend Modules

- **API folders**
  - `employees`: list, search, filter, create, update, delete, fetch employee records, and salary insights.
  - `departments`: list departments for employee forms, filters, and grouped reporting.
  - `countries`: list countries for employee forms, filters, currencies, and grouped reporting.

- **Schemas and validation**
  - Validate required employee fields.
  - Validate salary as a positive numeric amount.
  - Validate supported countries, currencies, employment statuses, and levels.
  - Return consistent error responses for invalid requests.

- **Services**
  - Hold database interaction, business rules, filtering behavior, and update workflows.
  - Keep handlers thin so API routes stay easy to read.

- **Helpers**
  - Hold pure functions for salary summaries, pagination parsing, and reusable query helpers.
  - Keep calculation logic easy to unit test.

## Core Data Model

- **employees**
  - `id`
  - `employee_code`
  - `first_name`
  - `last_name`
  - `email`
  - `department_id`
  - `country_id`
  - `job_title`
  - `level`
  - `employment_status`
  - `hire_date`
  - `currency`
  - `annual_salary`
  - `created_at`
  - `updated_at`

- **departments**
  - `id`
  - `name`

- **countries**
  - `id`
  - `name`
  - `country_code`
  - `default_currency`

## Key API Endpoints

- `GET /api/employees`
  - Paginated employee list with search, sort, department, country, level, status, and salary range filters.

- `POST /api/employees`
  - Create an employee salary record.

- `GET /api/employees/{employee_id}`
  - Fetch one employee salary record.

- `PUT /api/employees/{employee_id}`
  - Update employee and salary fields.

- `DELETE /api/employees/{employee_id}`
  - Delete or deactivate an employee salary record.

- `GET /api/employees/insights`
  - Return total payroll, average salary, median salary, min/max salary, and grouped summaries.

- `GET /api/employees/insights/by-department`
  - Return headcount and salary summaries grouped by department.

- `GET /api/employees/insights/by-country`
  - Return headcount and salary summaries grouped by country.

- `GET /api/employees/insights/by-level`
  - Return headcount and salary summaries grouped by level.

- `GET /api/departments`
  - Return departments for filters and employee forms.

- `GET /api/countries`
  - Return countries and default currencies for filters and employee forms.

## Performance Considerations

- Use backend pagination instead of loading all 10,000 employees into the browser.
- Add indexes for common filters such as department, country, level, status, salary, and employee code.
- Keep aggregate queries in the backend so the UI receives already-computed insight data.
- Seed data deterministically so tests and demos are repeatable.

## Testing Strategy

- Unit test salary calculations such as average, median, min, max, and grouped totals.
- Test validation for salary records and unsupported values.
- Test API endpoints for pagination, filtering, sorting, create, update, and delete behavior.
- Keep tests independent of external services and use deterministic seed data.
