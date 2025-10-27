# Copyright (c) 2025, kdtech  and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class GymTrainerSubscription(Document):
    def on_submit(self):
        self.status = "Active"
        self.save()

