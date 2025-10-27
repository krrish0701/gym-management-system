import frappe
from frappe.model.document import Document

class GymLockerBooking(Document):
    def on_submit(self):
        locker = frappe.get_doc("Gym Locker", self.locker)
        if locker.status == "Available":
            locker.status = "Occupied"
            locker.save(ignore_permissions=True)
            frappe.db.commit()
        else:
            frappe.throw(f"Locker {self.locker} is already occupied.")

    def on_cancel(self):
        locker = frappe.get_doc("Gym Locker", self.locker)
        locker.status = "Available"
        locker.save(ignore_permissions=True)
        frappe.db.commit()