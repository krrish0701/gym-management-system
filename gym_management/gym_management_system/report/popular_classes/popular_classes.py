# Copyright (c) 2025, kdtech  and contributors
# For license information, please see license.txt


import frappe
from frappe import _

def execute(filters=None):
    columns = [
        {
            "label": _("Class"),
            "fieldname": "class",
            "fieldtype": "Link",
            "options": "Gym Class Booking", 
            "width": 300
        },
        {
            "label": _("Total Bookings"),
            "fieldname": "total_bookings",
            "fieldtype": "Int",
            "width": 200
        }
    ]

    data = frappe.db.sql("""
        SELECT
            class,
            COUNT(name) as total_bookings
        FROM
            `tabGym Class Booking`
        GROUP BY
            class
        ORDER BY
            total_bookings DESC
    """, as_dict=True)

    chart_data = {
        "data": {
            "labels": [d.Class for d in data],
            "datasets": [
                {
                    "name": "Popularity",
                    "values": [d.total_bookings for d in data]
                }
            ]
        },
        "type": "bar",
        "height": 300
    }

    return columns, data, None, chart_data
