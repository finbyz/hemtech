import frappe
from erpnext.stock.doctype.delivery_note.delivery_note import DeliveryNote as _DeliveryNote
from frappe import _


class DeliveryNote(_DeliveryNote):
	def validate_inspection(self):
		"""Accept Quality Inspections made against a Work Order.

		Hemlon inspects the yarn once, at the Work Order, and uses that inspection in the
		Delivery Notes. ERPNext only accepts inspections made against the same Delivery Note.
		"""
		work_order_inspections = self.get_work_order_inspections()
		if not work_order_inspections:
			return super().validate_inspection()

		items = self.items
		rows = [row for row in items if row.quality_inspection in work_order_inspections]

		# every other row goes through the standard checks
		self.items = [row for row in items if row.quality_inspection not in work_order_inspections]
		try:
			super().validate_inspection()
		finally:
			self.items = items

		for row in rows:
			self.validate_work_order_inspection(row, work_order_inspections[row.quality_inspection])

	def get_work_order_inspections(self):
		names = {row.quality_inspection for row in self.items if row.quality_inspection}
		if not names:
			return {}

		return dict(
			frappe.get_all(
				"Quality Inspection",
				filters={"name": ("in", names), "reference_type": "Work Order"},
				fields=["name", "item_code"],
				as_list=True,
			)
		)

	def validate_work_order_inspection(self, row, inspected_item):
		if inspected_item != row.item_code:
			frappe.throw(
				_("Row #{0}: Quality Inspection {1} is for Item {2}, not {3}").format(
					row.idx,
					frappe.bold(row.quality_inspection),
					frappe.bold(inspected_item),
					frappe.bold(row.item_code),
				)
			)

		inspection_required = frappe.get_cached_value(
			"Item", row.item_code, "inspection_required_before_delivery"
		) and not frappe.get_single_value(
			"Stock Settings", "allow_to_make_quality_inspection_after_purchase_or_delivery"
		)
		if inspection_required and self.docstatus == 1:
			self.validate_qi_submission(row)
			self.validate_qi_rejection(row)
