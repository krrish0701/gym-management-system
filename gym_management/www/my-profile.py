import frappe

def get_context(context):
    if frappe.session.user == "Guest":
        frappe.throw(_("You must be logged in to view this page"), frappe.PermissionError)

    try:
        member_name = frappe.get_value("Gym Member", {"user_id": frappe.session.user}, "name")
        member = frappe.get_doc("Gym Member", member_name)
    except frappe.DoesNotExistError:
        member = None 

    context.member = member
    context.active_plan = None
    context.trainer_info = None

    if member:
        active_plan = frappe.get_all(
            "Gym Membership",
            filters={"member": member.name, "status": "Active"},
            fields=["name", "end_date"]
        )
        if active_plan:
            context.active_plan = active_plan[0]
            context.active_plan.remaining_days = frappe.utils.date_diff(active_plan[0].end_date, frappe.utils.today())

        trainer_sub = frappe.get_all(
            "Gym Trainer Subscription",
            filters={"member": member.name, "status": "Active"},
            fields=["trainer"]
        )
        if trainer_sub:
            trainer_doc = frappe.get_doc("Gym Trainer", trainer_sub[0].trainer)
            context.trainer_info = trainer_doc

    return context