# Copyright (c) 2026, srushti and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils.data import now


class Customer(Document):
    
    # mobile number validation
    
    def validate(self):
        self.order_time=now()
        # return
        self.validate_mobile_no()
        
    def validate_mobile_no(self):
        if not self.mobile_no:
            return
        
        mobile = str(self.mobile_no).strip()
        
        if not mobile.isdigit():
            frappe.throw("Mobile number must contain only digits")
        
        if len(mobile)!=10:
            frappe.throw("Mobile number must be exactly 10 digits")
            
        if mobile == mobile[0] *10:
            frappe.throw("Invalid mobile number")
        
	
 
