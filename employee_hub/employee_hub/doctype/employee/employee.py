# Copyright (c) 2026, Sanskar and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate, today, validate_email_address, add_years


class Employee(Document):
	def before_save(self):
		self.set_full_name()

	def validate(self):
		self.validate_age()
		self.validate_joining_date()
		self.validate_email()
		self.set_default_leave_balance()

	def set_full_name(self):
		first_name = self.first_name or ""
		last_name = self.last_name or ""
		self.full_name = f"{first_name.strip()} {last_name.strip()}".strip()

	def validate_age(self):
		if not self.date_of_birth:
			return

		min_allowed_dob = add_years(getdate(today()), -18)

		if getdate(self.date_of_birth) > min_allowed_dob:
			frappe.throw(_("Employee must be at least 18 years old."))

	def validate_joining_date(self):
		if not self.date_of_joining:
			return

		if getdate(self.date_of_joining) > getdate(today()):
			frappe.throw(_("Date of Joining cannot be in the future."))

		if self.date_of_birth and getdate(self.date_of_joining) <= getdate(self.date_of_birth):
			frappe.throw(_("Date of Joining must be after Date of Birth."))

	def validate_email(self):
		if self.employee_email:
			validate_email_address(self.employee_email, throw=True)

	def set_default_leave_balance(self):
		if self.annual_leave_balance is None:
			self.annual_leave_balance = 24


def set_full_name(doc, method=None):
	doc.set_full_name()
