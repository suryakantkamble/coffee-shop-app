# Copyright (c) 2026, srushti and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class OrderItems(Document):
    pass
    # def validate(self):
    #     if self.qty and self.rate:
    #         self.amount = self.qty * self.rate