import frappe
from frappe import _

def execute(filters=None):
    columns = [
        {
            "label": _("Month"),
            "fieldname": "month",
            "fieldtype": "Data",
            "width": 300
        },
        {
            "label": _("Total Revenue"),
            "fieldname": "total_revenue",
            "fieldtype": "Currency",
            "width": 200
        }
    ]

    data = frappe.db.sql("""
        SELECT
            DATE_FORMAT(start_date, '%%Y-%%m') as month,
            SUM(total_amount) as total_revenue  -- <-- UPDATED THIS FIELD NAME
        FROM
            `tabGym Membership`
        WHERE
            docstatus = 1  -- Only count submitted (i.e., paid) memberships
        GROUP BY
            month
        ORDER BY
            month ASC
    """, as_dict=True)

    chart_data = {
        "data": {
            "labels": [d.month for d in data],
            "datasets": [
                {
                    "name": "Revenue",
                    "values": [d.total_revenue for d in data]
                }
            ]
        },
        "type": "line", 
        "height": 300
    }

    return columns, data, None, chart_data