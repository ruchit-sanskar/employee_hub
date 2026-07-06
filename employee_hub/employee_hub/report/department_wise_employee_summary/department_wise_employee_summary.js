// Copyright (c) 2026, Sanskar and contributors
// For license information, please see license.txt

frappe.query_reports["Department Wise Employee Summary"] = {
	filters: [
		{
			fieldname: "department",
			label: __("Department"),
			fieldtype: "Link",
			options: "Department",
		},
		{
			fieldname: "employee_status",
			label: __("Employee Status"),
			fieldtype: "Select",
			options: "\nActive\nInactive\nOn Leave\nTerminated",
		},
	],
};