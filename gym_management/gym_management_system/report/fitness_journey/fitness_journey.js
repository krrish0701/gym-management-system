// Copyright (c) 2025, kdtech  and contributors
// For license information, please see license.txt

frappe.query_reports["Fitness Journey"] = {
    "filters": [
        {
            "fieldname": "gym_member",
            "label": __("Gym Member"),
            "fieldtype": "Link",
            "options": "Gym Member",
            "reqd": 1
        }
    ]
};
