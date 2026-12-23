import re
import frappe
from frappe import _


def validate_customer_tax_ids(doc, method=None):
    """Validate CoreTax 16-digit NPWP/NIK and 22-digit NITKU formats on Customer."""
    tax_id = (getattr(doc, "tax_id", None) or "").strip()
    if tax_id:
        digits = re.sub(r"[\s.\-]", "", tax_id)
        if not digits.isdigit() or len(digits) not in (15, 16):
            frappe.throw(
                _("Customer Tax ID (NPWP) must be 16 digits for CoreTax DJP (or legacy 15 digits)."),
                title=_("Invalid NPWP Format"),
            )

    nitku = (getattr(doc, "customers_nitku", None) or "").strip()
    if nitku:
        nitku_digits = re.sub(r"[\s.\-]", "", nitku)
        if not nitku_digits.isdigit() or len(nitku_digits) != 22:
            frappe.throw(
                _("Customer's NITKU must be exactly 22 digits for CoreTax DJP."),
                title=_("Invalid NITKU Format"),
            )

    nik = (getattr(doc, "nik", None) or "").strip()
    if nik:
        nik_digits = re.sub(r"[\s.\-]", "", nik)
        if not nik_digits.isdigit() or len(nik_digits) != 16:
            frappe.throw(
                _("Customer NIK must be exactly 16 digits."),
                title=_("Invalid NIK Format"),
            )
