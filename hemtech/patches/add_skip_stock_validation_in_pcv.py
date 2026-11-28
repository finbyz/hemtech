from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def execute():
	create_custom_fields(
		{
			"Period Closing Voucher": [
				{
					"fieldname": "custom_skip_stock_validation",
					"label": "Skip Stock Value Validation",
					"fieldtype": "Check",
					"insert_after": "closing_account_head",
					"default": "0",
					"no_copy": 1,
					"description": "Submit even if Stock Asset accounts do not match the stock ledger, or no Stock Closing Entry exists. Tick only after the difference has been reviewed and approved.",
				}
			]
		},
		update=True,
	)
