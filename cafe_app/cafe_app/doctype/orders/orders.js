frappe.ui.form.on('Order Items', {

    item: function(frm, child_type, row_name) {
        calculate_row(frm, child_type, row_name);
        calculate_total(frm);
    },
    
    quantity: function(frm, child_type, row_name) {
        calculate_row(frm, child_type, row_name);
        calculate_total(frm);
    },

    rate: function(frm, child_type, row_name) {
        calculate_row(frm, child_type, row_name);
        calculate_total(frm);
    }

});

function calculate_row(frm, child_type, row_name) {

    let row = locals[child_type][row_name];
    
    if (row.quantity && row.rate) {
        row.amount = row.quantity * row.rate;
    }

    frm.refresh_field('items');  
}

function calculate_total(frm) {

    let total_amount = 0;
    let total_time = 0;
    
    (frm.doc.items || []).forEach(row => {

        total_amount += row.amount || 0;

        let prep_time = parseFloat(row.preparation_time) || 0;

        
        if (prep_time > total_time) {
            total_time = prep_time;
        }
    });

    frm.set_value('total_amount', total_amount);
    frm.set_value('estimated_time', total_time);
}
 

frappe.ui.form.on('Orders', {
    customer: function(frm) {

        if (frm.doc.customer) {

            frappe.db.get_value('Customer', frm.doc.customer, 'mobile_no')
            .then(r => {

                if (r.message) {
                    frm.set_value('mobile_no', r.message.mobile_no);
                }

            });
        }

    }
});