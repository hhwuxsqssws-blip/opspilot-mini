items = [
    {"name": "鼠标", "qty": 10},
    {"name": "键盘", "qty": 0},
    {"name": "显示器", "qty": 5},
    {"name": "排插", "qty": -1},
]

def audit_inventory(items):
    total_valid_qty=0
    invalid_items=[]     
    out_of_stock_items = [] 
   
    for item in items:
        raw_qty = item.get("qty")
        if raw_qty < 0:
            
            invalid_items.append(item)
        elif raw_qty == 0:
            
            out_of_stock_items.append(item["name"])
        else:
            total_valid_qty +=raw_qty
    return {
        "total_valid_qty": total_valid_qty,
        "out_of_stock": out_of_stock_items,
        "invalid_records": invalid_items     
        
    }
print(audit_inventory(items))