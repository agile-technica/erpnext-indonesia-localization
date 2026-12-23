import unittest
from types import SimpleNamespace
import frappe
from erpnext_indonesia_localization.erpnext_indonesia_localization.doc_events.customer import (
    validate_customer_tax_ids,
)


class TestCustomerTaxIdValidation(unittest.TestCase):
    def test_valid_16_digit_npwp_and_22_digit_nitku(self):
        doc = SimpleNamespace(
            tax_id="0123456789012345",
            customers_nitku="0123456789012345000001",
            nik="3171010101900001",
        )
        validate_customer_tax_ids(doc)

    def test_invalid_npwp_length_raises(self):
        doc = SimpleNamespace(tax_id="12345", customers_nitku="", nik="")
        with self.assertRaises(frappe.ValidationError):
            validate_customer_tax_ids(doc)

    def test_invalid_nitku_length_raises(self):
        doc = SimpleNamespace(tax_id="0123456789012345", customers_nitku="1234567890", nik="")
        with self.assertRaises(frappe.ValidationError):
            validate_customer_tax_ids(doc)
