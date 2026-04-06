import frappe
from frappe.model.document import Document

class Orders(Document):
 def before_insert(self):
    if not self.status:
        self.status = "Pending"

 def validate(self):
    if self.items and self.status == "Pending":
        self.status = "Preparing"
                  