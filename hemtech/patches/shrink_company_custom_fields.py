import re

import frappe
from frappe.custom.doctype.property_setter.property_setter import make_property_setter

# Frappe never creates a varchar column shorter than this.
LENGTH = 64

FIELDS = ("range", "division", "pan_no", "cin_no", "default_package_series")

# Exim's fixture resets the length of its own custom fields on every migrate,
# so these also need a Property Setter to stay short.
EXIM_FIELDS = ("iec_code", "msme_registration_number")


def execute():
	"""Free row space in tabCompany so that ERPNext can add its new Company fields.

	tabCompany is at MariaDB's 65,535 byte row limit, so migrate fails with
	"Row size too large". Model sync adds new columns before it shrinks old ones,
	so this has to run in [pre_model_sync] and alter the table itself.
	"""
	column_types = {d.name: d.type for d in frappe.db.get_table_columns_description("tabCompany")}

	for fieldname in FIELDS + EXIM_FIELDS:
		custom_field = frappe.db.exists("Custom Field", {"dt": "Company", "fieldname": fieldname})
		if not custom_field or not can_shrink(fieldname, column_types.get(fieldname)):
			continue

		frappe.db.set_value("Custom Field", custom_field, "length", LENGTH)
		if fieldname in EXIM_FIELDS:
			make_property_setter(
				"Company", fieldname, "length", LENGTH, "Int", validate_fields_for_doctype=False
			)

		frappe.db.change_column_type("Company", fieldname, f"varchar({LENGTH})", nullable=True)

	frappe.clear_cache(doctype="Company")


def can_shrink(fieldname, column_type):
	match = re.fullmatch(r"varchar\((\d+)\)", column_type or "")
	if not match or int(match[1]) <= LENGTH:
		return False

	longest = frappe.db.sql(f"select max(char_length(`{fieldname}`)) from `tabCompany`")[0][0] or 0
	if longest > LENGTH:
		print(f"Company.{fieldname} not shortened: it has a value of {longest} characters")
		return False

	return True
