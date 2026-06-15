# Salary Management Requirements

## Goal

Build a web-based salary management application for ACME's HR team so they can replace spreadsheet-driven salary tracking for 10,000 employees across multiple countries.

The product should help an HR Manager:

- Maintain accurate employee salary records in one place.
- Search and filter salary data without manually combining Excel files.
- Answer practical compensation questions about how the organization pays people.
- Review high-level salary patterns by country, department, role, and level.

## Primary User

- **Persona:** HR Manager at ACME.
- **Current pain:** Salary data is spread across spreadsheets, making updates, validation, reporting, and analysis slow and error-prone.
- **Primary need:** A reliable operational tool for managing salary records and understanding pay distribution across the organization.

## In Scope For Version 1

- **Employee salary directory**
  - Seed 10,000 realistic employee records.
  - Store employee ID, name, country, department, job title or level, employment status, hire date, currency, and annual base salary.
  - Support search, filters, sorting, and pagination so the UI remains usable at large data volume.

- **Salary record management**
  - Create, view, update, and delete employee salary records.
  - Validate required fields, salary amounts, supported currencies, and consistent record structure.
  - Show clear success and error states so HR can trust whether an action was completed.

- **Salary insights**
  - Show total payroll cost, average salary, median salary, minimum salary, and maximum salary.
  - Show headcount and salary summaries by department, country, and level.
  - Allow insights to reflect selected filters where practical, so HR can compare segments.

- **End-to-end application**
  - Backend API backed by a relational database.
  - React or Next.js UI focused on the HR manager workflow.
  - Seed script for repeatable local setup.
  - Fast, deterministic tests for core logic, validation, API behavior, and salary calculations.

## Success Criteria

- HR can load the app and inspect the seeded 10,000-employee dataset.
- HR can quickly find an employee or a group of employees using search and filters.
- HR can make salary record changes through the UI.
- HR can answer basic pay-distribution questions without exporting to Excel.
- The app remains responsive with realistic data volume.
- The codebase is clear enough to extend with future enterprise features.

## Deliberately Out Of Scope

- **Payroll execution, taxes, benefits, and bank integrations**
  - Reason: These require country-specific compliance, financial controls, and legal review. They are outside the core assessment goal.

- **Approval workflows and compensation planning cycles**
  - Reason: Useful later, but they would expand the product into planning and governance rather than salary data management.

- **Bonus, equity, and performance-review management**
  - Reason: These are adjacent compensation domains with separate data models and business rules.

- **Enterprise authentication, SSO, and detailed role-based permissions**
  - Reason: Mandatory for production HR software, but not required to demonstrate the core salary-management workflow in this assessment.

- **Arbitrary Excel import support**
  - Reason: Real-world spreadsheets vary heavily. Supporting messy imports would add a large data-cleaning surface that distracts from the first release.

## Key Assumptions

- Salary means annual base salary.
- Salary values are stored in the employee record's local currency.
- Multi-currency reporting will group or label amounts by currency unless a future exchange-rate strategy is added.
- Seeded employees should be realistic enough to test country, department, salary, and headcount analytics, but they do not represent real ACME employees.
