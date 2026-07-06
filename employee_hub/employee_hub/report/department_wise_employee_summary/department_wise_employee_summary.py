import frappe
from frappe import _


def execute(filters=None):
	filters = filters or {}

	columns = get_columns()
	data = get_data(filters)
	chart = get_chart(data)

	return columns, data, None, chart


def get_columns():
	return [
		{"label": _("Department"), "fieldname": "department", "fieldtype": "Link", "options": "Department", "width": 180},
		{"label": _("Total Employees"), "fieldname": "total_employees", "fieldtype": "Int", "width": 140},
		{"label": _("Active Employees"), "fieldname": "active_employees", "fieldtype": "Int", "width": 140},
		{"label": _("Inactive/Terminated"), "fieldname": "inactive_terminated", "fieldtype": "Int", "width": 160},
		{"label": _("Avg Leave Balance"), "fieldname": "avg_leave_balance", "fieldtype": "Float", "width": 150},
		{"label": _("Top Skill"), "fieldname": "top_skill", "fieldtype": "Data", "width": 160},
	]


def get_data(filters):
	conditions = ""
	values = {}

	if filters.get("department"):
		conditions += " AND e.department = %(department)s"
		values["department"] = filters.get("department")

	if filters.get("employee_status"):
		conditions += " AND e.employee_status = %(employee_status)s"
		values["employee_status"] = filters.get("employee_status")

	data = frappe.db.sql(
		f"""
		SELECT
			e.department,
			COUNT(e.name) AS total_employees,
			SUM(CASE WHEN e.employee_status = 'Active' THEN 1 ELSE 0 END) AS active_employees,
			SUM(CASE WHEN e.employee_status IN ('Inactive', 'Terminated') THEN 1 ELSE 0 END) AS inactive_terminated,
			AVG(e.annual_leave_balance) AS avg_leave_balance
		FROM `tabEmployee` e
		WHERE e.docstatus < 2 {conditions}
		GROUP BY e.department
		ORDER BY e.department
		""",
		values,
		as_dict=True,
	)

	for row in data:
		row.top_skill = get_top_skill(row.department)

	return data


def get_top_skill(department):
	result = frappe.db.sql(
		"""
		SELECT es.skill, COUNT(es.skill) AS skill_count
		FROM `tabEmployee` e
		INNER JOIN `tabEmployee Skill` es ON es.parent = e.name
		WHERE e.department = %s
		GROUP BY es.skill
		ORDER BY skill_count DESC
		LIMIT 1
		""",
		department,
		as_dict=True,
	)

	return result[0].skill if result else ""


def get_chart(data):
	return {
		"data": {
			"labels": [row.department for row in data],
			"datasets": [
				{
					"name": "Employees",
					"values": [row.total_employees for row in data],
				}
			],
		},
		"type": "bar",
	}