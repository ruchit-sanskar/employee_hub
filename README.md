# Employee Hub

Employee Hub is a custom Frappe app for managing departments, designations, employees, skills, leave requests, leave approval workflow, print formats, and basic HR reporting.

## Features

- Department, Designation, and Skill master DocTypes
- Employee DocType with Employee Skill child table
- Leave Request submittable DocType with leave balance validation
- Leave Configuration Single DocType
- Client scripts for form interactivity and list indicators
- Leave Approval Workflow with HR Admin approval/rejection
- Employee ID Card print format
- Department Wise Employee Summary script report
- Fixtures for roles, workflow, workflow states, workflow actions, custom fields, and property setters
- App-level JS and CSS included through hooks

## Installation

```bash
cd hr-bench
bench --site hr.localhost install-app employee_hub
bench --site hr.localhost migrate
bench --site hr.localhost clear-cache
```

Start the bench:

```bash
bench start
```

Open the site:

```text
http://hr.localhost:8000
```

## DocTypes

- Department
- Designation
- Skill
- Employee
- Employee Skill
- Leave Request
- Leave Configuration

## Workflow

The Leave Approval Workflow is configured on Leave Request using `approval_status` as the workflow state field.

States:

- Pending
- Approved
- Rejected
- Cancelled

Transitions:

- Pending -> Approved by HR Admin
- Pending -> Rejected by HR Admin
- Approved -> Cancelled by HR Admin

## Print Format

`Employee ID Card` is a custom Jinja print format for the Employee DocType. It shows the employee photo, full name, employee ID, department, designation, date of joining, email, and phone.

## Script Report

`Department Wise Employee Summary` shows:

- Department
- Total Employees
- Active Employees
- Inactive/Terminated Employees
- Average Leave Balance
- Top Skill

Filters:

- Department
- Employee Status

The report includes a bar chart for employees per department.

## Fixtures

Fixtures are configured in `employee_hub/hooks.py` and exported under `employee_hub/fixtures`.

Export fixtures:

```bash
cd hr-bench
bench --site hr.localhost export-fixtures
```

## Assumptions

- `custom_blood_group` is generated through Frappe Customize Form as the Blood Group custom field.
- Leave Request approval deducts leave balance on submit and restores it on cancel.
- Client-side checks improve user experience, while server-side controllers enforce business rules.

## License

mit
