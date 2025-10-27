import frappe

def execute():
    if "experience_level" in frappe.db.get_table_columns("Gym Trainer"):
        frappe.db.sql("""
            UPDATE `tabGym Trainer`
            SET `experience_level` = 'Junior'
            WHERE `experience_level` IS NULL OR `experience_level` = ''
        """)