// Copyright (c) 2025, kdtech  and contributors
// For license information, please see license.txt

frappe.ui.form.on('Gym Locker Booking', {
    locker: function(frm) {
        if (frm.doc.locker) {
            frappe.db.get_value('Gym Locker', frm.doc.locker, 'status')
                .then(r => {
                    if (r.message.status !== 'Available') {
                        frappe.msgprint(__("This locker is already occupied. Please select another."));
                        frm.set_value('locker', '');
                    }
                });
        }
    }
});
