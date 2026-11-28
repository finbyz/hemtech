import frappe
from erpnext.accounts.doctype.period_closing_voucher.period_closing_voucher import (
	PeriodClosingVoucher as _PeriodClosingVoucher,
)
from frappe import _


class PeriodClosingVoucher(_PeriodClosingVoucher):
	def before_submit(self):
		# Finbyz Changes Start
		# ERPNext v16 blocks the PCV when Stock Asset accounts do not match the
		# stock ledger (more than 1%) or when no Stock Closing Entry exists.
		# Skip both checks only when "Skip Stock Value Validation" is ticked
		# on this voucher, and record it on the timeline for audit.
		if self.get("custom_skip_stock_validation"):
			self.add_comment(
				"Comment",
				_("Stock value and Stock Closing Entry validations were skipped on submit by {0}.").format(
					frappe.session.user
				),
			)
			return
		# Finbyz Changes End

		super().before_submit()
