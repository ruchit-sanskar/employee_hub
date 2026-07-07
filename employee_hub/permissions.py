import frappe


def is_hr_user(user=None):
	user = user or frappe.session.user
	roles = frappe.get_roles(user)

	return "System Manager" in roles or "HR Admin" in roles


def employee_query(user):
	if is_hr_user(user):
		return ""

	return f"`tabEmployee`.employee_email = {frappe.db.escape(user)}"


def leave_request_query(user):
	if is_hr_user(user):
		return ""

	return f"""
		`tabLeave Request`.employee in (
			select name
			from `tabEmployee`
			where employee_email = {frappe.db.escape(user)}
		)
	"""


def has_employee_permission(doc, ptype=None, user=None):
	user = user or frappe.session.user

	if is_hr_user(user):
		return True

	return doc.employee_email == user


def has_leave_request_permission(doc, ptype=None, user=None):
	user = user or frappe.session.user

	if is_hr_user(user):
		return True

	employee_email = frappe.db.get_value("Employee", doc.employee, "employee_email")
	return employee_email == user
