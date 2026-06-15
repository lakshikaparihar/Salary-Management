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
        Routers[API Routers]
        Schemas[Pydantic Schemas]
        Services[Business Services]
        Repositories[Database Repositories]
        Routers --> Schemas
        Routers --> Services
        Services --> Repositories
    end

    subgraph Database[PostgreSQL]
        Employees[employees]
        Departments[departments]
        Countries[countries]
    end

    ApiClient --> Routers
    Repositories --> Employees
    Repositories --> Departments
    Repositories --> Countries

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
        -> API routers
        -> Pydantic validation schemas
        -> business services
        -> database repositories
          -> PostgreSQL tables: employees, departments, countries

Seed script writes 10,000 employees into PostgreSQL.
Automated tests cover backend services and API behavior.
```

## Backend Modules

- **API routers**
  - `employees`: list, search, filter, create, update, delete, and fetch employee records.
  - `salary_insights`: return aggregate compensation metrics and grouped summaries.
  - `metadata`: return filter options such as departments, countries, levels, and currencies.

- **Schemas and validation**
  - Validate required employee fields.
  - Validate salary as a positive numeric amount.
  - Validate supported countries, currencies, employment statuses, and levels.
  - Return consistent error responses for invalid requests.

- **Services**
  - Hold business rules for salary calculations, filtering behavior, and update workflows.
  - Keep controllers thin so API routes stay easy to read.

- **Repositories**
  - Encapsulate SQL queries and persistence details.
  - Provide paginated employee queries and aggregate salary queries.
  - Keep database access separate from business logic.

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

- `GET /api/salary-insights`
  - Return total payroll, average salary, median salary, min/max salary, and grouped summaries.

- `GET /api/metadata`
  - Return supported departments, countries, currencies, levels, and statuses for filters and forms.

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
