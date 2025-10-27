import frappe
from frappe.tests.utils import FrappeTestCase

class TestGymMember(FrappeTestCase):
    def setUp(self):
        self.create_test_member()

    def tearDown(self):
        frappe.db.rollback()

    def create_test_member(self):
        """Helper function to create a test member for reuse."""
        if not frappe.db.exists("Gym Member", {"email_id": "test.member@example.com"}):
            self.member = frappe.get_doc({
                "doctype": "Gym Member",
                "full_name": "Test Member",
                "email_id": "test.member@example.com",
                "phone_number": "9999988888",
                "dob": "1995-01-01",
                "emergency_contact_name": "Test Contact",
                "emergency_contact_phone": "1111122222"
            }).insert()
        else:
            self.member = frappe.get_doc("Gym Member", {"email_id": "test.member@example.com"})

    def test_member_creation(self):
        """Test 1: Check if the Gym Member was created successfully."""
        self.assertTrue(frappe.db.exists("Gym Member", "Test Member"))
        self.assertEqual(self.member.email_id, "test.member@example.com")

    def test_duplicate_email_is_prevented(self):
        """Test 2: Ensure a member with a duplicate email cannot be created."""
        with self.assertRaises(frappe.UniqueValidationError):
            duplicate_member = frappe.get_doc({
                "doctype": "Gym Member",
                "full_name": "Duplicate Test Member",
                "email_id": "test.member@example.com", 
                "phone_number": "1234567890",
                "dob": "1990-01-01",
                "emergency_contact_name": "Test Contact",
                "emergency_contact_phone": "1111122222"
            }).insert()