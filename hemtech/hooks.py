# -*- coding: utf-8 -*-

app_name = "hemtech"
app_title = "Hemtech"
app_publisher = "FinByz Tech Pvt Ltd"
app_description = "Custom App for Hemtech"
app_email = "info@finbyz.com"
app_license = "GPL 3.0"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/hemtech/css/hemtech.css"
app_include_js = "hemtech.bundle.js"


# include js, css files in header of web template
# web_include_css = "/assets/hemtech/css/hemtech.css"
# web_include_js = "/assets/hemtech/js/hemtech.js"

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {"Material Request" : "public/js/material_request.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Website user home page (by function)
# get_website_user_home_page = "hemtech.utils.get_home_page"

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Installation
# ------------

# before_install = "hemtech.install.before_install"
# after_install = "hemtech.install.after_install"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "hemtech.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"Payment Entry": {
# 		"validate": "hemtech.hemtech.doc_events.payment_entry.validate",
# 		# "on_cancel": "method",
# 		# "on_trash": "method"
# 	}
# }

# e invoice hemtech
# import erpnext
# from hemtech.e_invoice_hemtech import get_party_details, make_einvoice
# erpnext.regional.india.e_invoice.utils.get_party_details = get_party_details
# erpnext.regional.india.e_invoice.utils.make_einvoice = make_einvoice

fixtures = ["Custom Field"]
override_doctype_class = {
	"Stock Entry": "hemtech.hemtech.override.doctype.stock_entry.StockEntry",
	"Work Order":"hemtech.hemtech.override.doctype.work_order.WorkOrder",
	"Period Closing Voucher": "hemtech.hemtech.override.doctype.period_closing_voucher.PeriodClosingVoucher",
	"Delivery Note": "hemtech.hemtech.override.doctype.delivery_note.DeliveryNote",
}
override_whitelisted_methods = {
	"frappe.core.page.permission_manager.permission_manager.get_roles_and_doctypes": "hemtech.permission.get_roles_and_doctypes",
	"frappe.core.page.permission_manager.permission_manager.get_permissions": "hemtech.permission.get_permissions",
	"frappe.core.page.permission_manager.permission_manager.add": "hemtech.permission.add",
	"frappe.core.page.permission_manager.permission_manager.update": "hemtech.permission.update",
	"frappe.core.page.permission_manager.permission_manager.remove": "hemtech.permission.remove",
	"frappe.core.page.permission_manager.permission_manager.reset": "hemtech.permission.reset",
	"frappe.core.page.permission_manager.permission_manager.get_users_with_role": "hemtech.permission.get_users_with_role",
	"frappe.core.page.permission_manager.permission_manager.get_standard_permissions": "hemtech.permission.get_standard_permissions",
	"erpnext.controllers.stock_controller.make_quality_inspections": "hemtech.hemtech.override.override_whitelisted_method.stock_controller.make_quality_inspections",
 }

doc_events = {
	"Manufacturer": {
		"validate": "hemtech.api.mn_validate",
		"onload": "hemtech.api.mn_onload",
		"on_trash": "hemtech.api.mn_on_trash"
	},
	# "Stock Reconciliation":{
	# 	"validate":"hemtech.api.stock_reconciliation_validate"
	# },
	"Delivery Note": {
		"on_submit": "hemtech.hemtech.doc_events.delivery_note.send_qc_notification"
	},
	"Payment Entry": {
 		"validate": "hemtech.hemtech.doc_events.payment_entry.validate",
	},
	"Sales Order": {
        "validate": "hemtech.hemtech.doc_events.sales_order.fetch_gst_treatment_from_item_group",
    },
	# "Sales Invoice": {
	# 	"before_naming": "hemtech.api.before_naming"
	# },
	# "Purchase Invoice": {
	# 	"before_naming": "hemtech.api.before_naming"
	# },
	# "Purchase Order": {
	# 	"before_naming": "hemtech.api.before_naming"
	# },
	# "Purchase Receipt": {
	# 	"before_naming": "hemtech.api.before_naming"
	# },
	# "Lead":{
	# 	"before_naming": "finbyzerp.api.before_naming",
	# }
}

# Scheduled Tasks
# ---------------
scheduler_events = {
	"hourly": [
		"hemtech.api.change_email_queue_status"
		],
	"cron": {
		"5 17 * * Sun": [
			"hemtech.api.delete_email_queue",
		]
	},
}

# scheduler_events = {
# 	"all": [
# 		"hemtech.tasks.all"
# 	],
# 	"daily": [
# 		"hemtech.tasks.daily"
# 	],
# 	"hourly": [
# 		"hemtech.tasks.hourly"
# 	],
# 	"weekly": [
# 		"hemtech.tasks.weekly"
# 	]
# 	"monthly": [
# 		"hemtech.tasks.monthly"
# 	]
# }

# Testing
# -------

# before_tests = "hemtech.install.before_tests"

# Overriding Whitelisted Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "hemtech.event.get_events"
# }



# pyrefly: ignore [missing-import]
from hemtech.hemtech.override.doctype.payment_reconciliation import reconcile_dr_cr_note
# posting date change
# pyrefly: ignore [missing-import]
import erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation as payment_reconciliation_module
payment_reconciliation_module.reconcile_dr_cr_note = reconcile_dr_cr_note
