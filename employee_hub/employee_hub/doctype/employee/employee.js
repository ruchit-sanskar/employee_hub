// Copyright (c) 2026, Sanskar and contributors
// For license information, please see license.txt

frappe.ui.form.on("Employee", {
	setup(frm) {
		frm.set_query("designation", () => {
			return {
				filters: {
					department: frm.doc.department,
				},
			};
		});
	},

	refresh(frm) {
		if (!frm.is_new()) {
			frm.add_custom_button("Create Leave Request", () => {
				frappe.route_options = {
					employee: frm.doc.name,
				};
				frappe.set_route("Form", "Leave Request", "new-leave-request");
			});

			frm.add_custom_button("View Skills Summary", () => {
				show_skills_summary(frm);
			});
		}

		if (frm.doc.employee_status) {
			const color_map = {
				Active: "green",
				"On Leave": "orange",
				Inactive: "gray",
				Terminated: "red",
			};

			frm.dashboard.set_headline_alert(
				`Status: ${frm.doc.employee_status}`,
				color_map[frm.doc.employee_status] || "gray"
			);
		}
	},

	department(frm) {
		frm.set_value("designation", "");
	},

	first_name(frm) {
		set_full_name(frm);
	},

	last_name(frm) {
		set_full_name(frm);
	},
});

function set_full_name(frm) {
	const first_name = frm.doc.first_name || "";
	const last_name = frm.doc.last_name || "";
	frm.set_value("full_name", `${first_name.trim()} ${last_name.trim()}`.trim());
}

function show_skills_summary(frm) {
	const skills = frm.doc.skills || [];

	if (!skills.length) {
		frappe.msgprint("No skills added.");
		return;
	}

	let rows = skills
		.map((row) => {
			return `
				<tr>
					<td>${frappe.utils.escape_html(row.skill || "")}</td>
					<td>${frappe.utils.escape_html(row.proficiency || "")}</td>
					<td>${row.years_of_experience || 0}</td>
				</tr>
			`;
		})
		.join("");

	const dialog = new frappe.ui.Dialog({
		title: "Skills Summary",
		fields: [
			{
				fieldtype: "HTML",
				fieldname: "skills_summary",
				options: `
					<table class="table table-bordered">
						<thead>
							<tr>
								<th>Skill</th>
								<th>Proficiency</th>
								<th>Years</th>
							</tr>
						</thead>
						<tbody>${rows}</tbody>
					</table>
				`,
			},
		],
	});

	dialog.show();
}