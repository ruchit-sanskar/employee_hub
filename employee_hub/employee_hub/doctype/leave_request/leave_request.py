# Copyright (c) 2026, Sanskar and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import date_diff, getdate, now_datetime


class LeaveRequest(Document):
    def validate(self):
        self.calculate_total_days()
        self.validate_dates()
        self.validate_leave_balance()
        self.validate_max_leave_days()
        self.validate_overlapping_leave()

    def on_submit(self):
        self.approval_status = "Approved"
        self.approved_by = frappe.session.user
        self.approval_date = now_datetime()

        employee = frappe.get_doc("Employee", self.employee)
        employee.annual_leave_balance = employee.annual_leave_balance - self.total_days
        # employee.employee_status = "On Leave"
        employee.save(ignore_permissions=True)

        self.db_set("approval_status", "Approved")
        self.db_set("approved_by", frappe.session.user)
        self.db_set("approval_date", now_datetime())

    def on_cancel(self):
        employee = frappe.get_doc("Employee", self.employee)
        employee.annual_leave_balance = employee.annual_leave_balance + self.total_days
        employee.employee_status = "Active"
        employee.save(ignore_permissions=True)

        if self.rejection_reason:
            self.db_set("approval_status", "Rejected")

    def calculate_total_days(self):
        if self.from_date and self.to_date:
            self.total_days = date_diff(self.to_date, self.from_date) + 1

    def validate_dates(self):
        if not self.from_date or not self.to_date:
            return

        if getdate(self.to_date) < getdate(self.from_date):
            frappe.throw(_("To Date cannot be before From Date"))

        config = frappe.get_single("Leave Configuration")

        if not config.allow_backdated_leave:
            if getdate(self.from_date) < getdate():
                frappe.throw(_("From Date cannot be in the past"))

    def validate_leave_balance(self):
        if not self.employee or not self.total_days:
            return

        employee = frappe.get_doc("Employee", self.employee)

        if self.total_days > employee.annual_leave_balance:
            frappe.throw(
                _("Leave days cannot be greater than employee annual leave balance")
            )

    def validate_max_leave_days(self):
        if not self.total_days:
            return

        config = frappe.get_single("Leave Configuration")

        if config.max_leave_days_per_request:
            if self.total_days > config.max_leave_days_per_request:
                frappe.throw(
                    _("Maximum {0} leave days are allowed per request").format(
                        config.max_leave_days_per_request
                    )
                )

    def validate_overlapping_leave(self):
        if not self.employee or not self.from_date or not self.to_date:
            return

        overlapping_leave = frappe.db.exists(
            "Leave Request",
            {
                "employee": self.employee,
                "approval_status": "Approved",
                "docstatus": 1,
                "name": ["!=", self.name],
                "from_date": ["<=", self.to_date],
                "to_date": [">=", self.from_date],
            },
        )

        if overlapping_leave:
            frappe.throw(
                _("Approved leave request already exists for this date range")
            )