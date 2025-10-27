import frappe

def execute(filters=None):
    if not filters.get("gym_member"):
        return [], []

    columns = [
        {"label": "Date", "fieldname": "date", "fieldtype": "Date", "width": 120},
        {"label": "Weight (kg)", "fieldname": "weight", "fieldtype": "Float", "width": 120},
        {"label": "Calories Intake", "fieldname": "calories", "fieldtype": "Int", "width": 150},
    ]

    data = frappe.db.get_all(
        "Fitness Metric",
        filters={"parent": filters.get("gym_member"), "parenttype": "Gym Member"},
        fields=["date", "weight", "calories_intake as calories"],
        order_by="date asc"
    )

    chart = {
        "data": {
            "labels": [d.date.strftime("%b %d") for d in data],
            "datasets": [
                {"name": "Weight (kg)", "values": [d.weight for d in data]},
            ]
        },
        "type": "line",
        "height": 300
    }

    report_summary = [
        {"value": len(data), "label": "Total Entries", "datatype": "Int"},
    ]


    return columns, data, "Fitness Journey Report", chart, report_summary
