def count_veg(veg_list,veg_type):
    veg_count = 0
    for item in veg_list:
        if item["type"] == veg_type:
            veg_count += item["quantity"]
    return veg_count
print(count_veg([
  {"name": "Parsnip", "type": "root", "quantity": 4},
  {"name": "Broccoli", "type": "brassica", "quantity": 1},
  {"name": "Carrot", "type": "root", "quantity": 5},
  {"name": "Onion", "type": "bulb", "quantity": 3},
  {"name": "Chard", "type": "leaf", "quantity": 3},
  {"name": "Runner beans", "type": "legume", "quantity": 8}
], "root"))
    
    

