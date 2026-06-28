# Copyright (c) 2026, Sanskar and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class LeaveConfiguration(Document):
	def validate(self):
		if self.default_annual_balance < 0:
			frappe.throw(_("Default Annual Balance cannot be negative"))

		if self.max_leave_days_per_request <= 0:
			frappe.throw(_("Max Leave Days Per Request must be greater than zero"))