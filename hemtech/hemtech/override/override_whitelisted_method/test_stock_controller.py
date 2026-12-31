from unittest.mock import MagicMock, patch

import frappe
from frappe.tests import IntegrationTestCase

from hemtech.hemtech.override.override_whitelisted_method.stock_controller import (
	make_quality_inspections,
)

SAVED_ROWS = ("row-1", "row-2")


def saved_row(doctype, filters):
	if doctype == "Purchase Receipt Item" and filters["parent"] == "_Test PR":
		return filters["name"] if filters["name"] in SAVED_ROWS else None


class TestMakeQualityInspections(IntegrationTestCase):
	def get_linked_rows(self, row_key, rows):
		"""Return the row each inspection is created with, for rows of the same item."""
		items = [{"item_code": "_Test Item", "qty": 5, "sample_size": 1, row_key: row} for row in rows]
		meta = MagicMock()
		meta.get_options.return_value = "Purchase Receipt Item"
		with (
			patch.object(frappe, "get_meta", return_value=meta),
			patch.object(frappe.db, "exists", side_effect=saved_row),
			patch.object(frappe, "get_doc", return_value=MagicMock()) as get_doc,
		):
			make_quality_inspections("_Test Company", "Purchase Receipt", "_Test PR", items, "Incoming")

		return [call.args[0]["child_row_reference"] for call in get_doc.call_args_list]

	def test_row_sent_as_child_row_reference_is_kept(self):
		self.assertEqual(self.get_linked_rows("child_row_reference", ["row-2", "row-1"]), ["row-2", "row-1"])

	def test_row_sent_as_docname_is_kept(self):
		self.assertEqual(self.get_linked_rows("docname", ["row-2", "row-1"]), ["row-2", "row-1"])

	def test_unsaved_row_is_left_for_erpnext_to_pick(self):
		self.assertEqual(self.get_linked_rows("docname", ["new-purchase-receipt-item-abc"]), [None])
