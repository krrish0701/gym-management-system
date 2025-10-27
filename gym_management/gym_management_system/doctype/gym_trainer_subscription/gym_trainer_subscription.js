frappe.ui.form.on('Gym Trainer Subscription', {
    member: function(frm) {
        if (frm.doc.member) {
            frappe.client.get({
                doctype: 'Gym Member',
                name: frm.doc.member,
                fieldname: 'full_name'
            }).then(r => {
                frm.set_value('member_name', r.message.full_name);
            });
        } else {
            frm.set_value('member_name', '');
        }
    },
    
    trainer: function(frm) {
        if (frm.doc.trainer) {
            frappe.client.get({
                doctype: 'Gym Trainer',
                name: frm.doc.trainer,
                fieldname: 'trainer_name'
            }).then(r => {
                frm.set_value('trainer_name', r.message.trainer_name);
            });
        } else {
            frm.set_value('trainer_name', '');
        }
    },
    
    start_date: function(frm) {
        calculate_end_date(frm);
    },
    plan: function(frm) {
        calculate_end_date(frm);
    }
});

let calculate_end_date = function(frm) {
    if (frm.doc.start_date && frm.doc.plan) {
        let start_date = frappe.datetime.str_to_obj(frm.doc.start_date);
        let end_date;
        if (frm.doc.plan === 'Monthly') {
            end_date = frappe.datetime.add_months(start_date, 1);
        } else if (frm.doc.plan === 'Quarterly') {
            end_date = frappe.datetime.add_months(start_date, 3);
        } else if (frm.doc.plan === 'Yearly') {
            end_date = frappe.datetime.add_days(start_date, 365);
        }
        frm.set_value('end_date', frappe.datetime.obj_to_str(end_date));
        frm.set_df_property('end_date', 'read_only', 1);
    }
};