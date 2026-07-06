frappe.listview_settings["Employee"] = {
	add_fields: [
		"full_name",
		"department",
		"designation",
		"employee_status",
		"date_of_joining",
	],

	get_indicator(doc) {
		const color_map = {
			Active: "green",
			"On Leave": "orange",
			Inactive: "gray",
			Terminated: "red",
		};

		return [
			doc.employee_status,
			color_map[doc.employee_status] || "gray",
			`employee_status,=,${doc.employee_status}`,
		];
	},
};