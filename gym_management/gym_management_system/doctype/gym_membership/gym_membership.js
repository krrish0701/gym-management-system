// Copyright (c) 2025, kdtech  and contributors
// For license information, please see license.txt

frappe.ui.form.on('Gym Membership', {
    member: function(frm) {
        if (frm.doc.member) {
            frappe.call({
                method: 'frappe.client.get',
                args: {
                    doctype: 'Gym Member',
                    name: frm.doc.member
                },
                callback: function(r) {
                    if (r.message) {
                        frm.set_value('member_name', r.message.full_name);
                        frm.set_value('email_id', r.message.email_id);
                    }
                }
            });
        } else {
            frm.set_value('member_name', '');
            frm.set_value('email_id', '');
        }
    },
    start_date: function(frm) {
        calculate_end_date(frm);
    },
    membership_type: function(frm) {
        calculate_end_date(frm);
    }
});

let calculate_end_date = function(frm) {
    if (frm.doc.start_date && frm.doc.membership_type) {
        let start_date = frappe.datetime.str_to_obj(frm.doc.start_date);
        let end_date;
        if (frm.doc.membership_type === 'Monthly') {
            end_date = frappe.datetime.add_months(start_date, 1);
        } else if (frm.doc.membership_type === 'Quarterly') {
            end_date = frappe.datetime.add_months(start_date, 3);
        } else if (frm.doc.membership_type === 'Yearly') {
            end_date = frappe.datetime.add_days(start_date, 365);
        }
        frm.set_value('end_date', frappe.datetime.obj_to_str(end_date));
        frm.set_df_property('end_date', 'read_only', 1);
    }
};
