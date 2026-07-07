# Copyright (c) 2026, Sanskar and contributors
# For license information, please see license.txt
from frappe import _
import frappe
from frappe.model.document import Document


class Department(Document):
	def validate(self):
		self.validate_duplicate_department_name()
		
	def validate_duplicate_department_name(self):
		if not self.department_name:
			return
		existing_department = frappe.db.sql(
			"""
			SELECT name
			FROM `tabDepartment`
			WHERE LOWER(department_name) = LOWER(%s)
			  AND name != %s
			LIMIT 1
			""",
			(self.department_name, self.name),
			as_dict=True,
		)
		if existing_department:
			frappe.throw(
				_("Department Name already exists with different case: {0}").format(
					existing_department[0].name
				)
			)