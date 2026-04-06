import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime

class Orders(Document):
    
 def before_insert(self):
    if self.items and self.status=="pending":
        self.status = "preparing"
                
        
    if not self.order_time:
        self.order_time= now_datetime()
        

    # to join first,middle and last name
    self.full_name = " ".join(
        [n for n in[self.first_name, self.middle_name, self.last_name] if n]
    )