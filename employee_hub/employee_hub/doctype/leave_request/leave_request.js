// Copyright (c) 2026, Sanskar and contributors
// For license information, please see license.txt

frappe.ui.form.on("Leave Request", {
    employee(frm) {
        show_leave_balance(frm);
    },
    from_date(frm) {
        calculate_total_days(frm);
    },

    to_date(frm) {
        calculate_total_days(frm);
    },

    validate(frm) {
        validate_max_leave_days(frm);
    },

    before_submit(frm) {
        if (frm._leave_submit_confirmed) {
            return;
        }
        frappe.validated = false;
        const message = `
        <p>please confirm leave request details</p>
        <ul>
		 <li><b>Employee:</b> ${frappe.utils.escape_html(frm.doc.employee_name || frm.doc.employee || "")}</li>
		 <li><b>Leave Type:</b> ${frappe.utils.escape_html(frm.doc.leave_type || "")}</li>
		 <li><b>From Date:</b> ${frappe.utils.escape_html(frm.doc.from_date || "")}</li>
		 <li><b>To Date:</b> ${frappe.utils.escape_html(frm.doc.to_date || "")}</li>
		 <li><b>Total Days:</b> ${frm.doc.total_days || 0}</li>
		</ul>
        `
        frappe.confirm(message, () => {
			frm._leave_submit_confirmed = true;
			frm.savesubmit();
		});
    }
});

function show_leave_balance(frm) {
    if (!frm.doc.employee) {
		frm.set_intro("");
		return;
	}
    frappe.db.get_value("Employee", frm.doc.employee, "annual_leave_balance").then((response) => {
		const balance = response.message ? response.message.annual_leave_balance : 0;
		frm.set_intro(`Available Annual Leave Balance: <b>${balance}</b> days`, "blue");
	});
}

function calculate_total_days(frm) {
	if (!frm.doc.from_date || !frm.doc.to_date) {
		frm.set_value("total_days", 0);
		return;
	}

	const from_date = frappe.datetime.str_to_obj(frm.doc.from_date);
	const to_date = frappe.datetime.str_to_obj(frm.doc.to_date);

	if (to_date < from_date) {
		frappe.msgprint("To Date cannot be before From Date.");
		frm.set_value("total_days", 0);
		return;
	}

	const days = frappe.datetime.get_day_diff(frm.doc.to_date, frm.doc.from_date) + 1;
	frm.set_value("total_days", days);
}

function validate_max_leave_days(frm) {
	if (!frm.doc.total_days) {
		return;
	}

	frappe.db.get_single_value("Leave Configuration", "max_leave_days_per_request").then((max_days) => {
		if (max_days && frm.doc.total_days > max_days) {
			frappe.msgprint({
				title: "Warning",
				indicator: "orange",
				message: `Total days cannot be more than ${max_days} days per request.`,
			});
		}
	});
}