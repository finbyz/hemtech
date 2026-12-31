from unittest.mock import MagicMock, patch

import frappe
from frappe.tests import IntegrationTestCase

from hemtech.hemtech.override.override_whitelisted_method.stock_controller import (
	make_quality_inspections,
)


class TestMakeQualityInspections(IntegrationTestCase):
	def get_inspections_for(self, row_key):
		"""Return the values used to create inspections for two rows of the same item."""
		items = [
			{"item_code": "_Test Item", "qty": 5, "sample_size": 1, row_key: row}
			for row in ("row-2", "row-1")
		]
		with patch.object(frappe, "get_doc", return_value=MagicMock()) as get_doc:
			make_quality_inspections("_Test Company", "Purchase Receipt", "_Test PR", items, "Incoming")

		return [call.args[0] for call in get_doc.call_args_list]

	def test_row_sent_as_child_row_reference_is_kept(self):
		inspections = self.get_inspections_for("child_row_reference")
		self.assertEqual([d["child_row_reference"] for d in inspections], ["row-2", "row-1"])

	def test_row_sent_as_docname_is_kept(self):
		inspections = self.get_inspections_for("docname")
		self.assertEqual([d["child_row_reference"] for d in inspections], ["row-2", "row-1"])
