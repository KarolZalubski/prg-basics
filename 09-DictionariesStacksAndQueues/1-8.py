price_list = {
      'T-shirt': 19.99,
      'Jeans': 49.99,
      'Jacket': 89.99,
      'Sneakers': 59.99,
      'Hat': 15.99
   }
total_price = 0
print("Normal prices: ")
for key, value in price_list.items():
    print(f"{key}, {value}")
    total_price += value
print(f"Total price: {total_price}")
print("Sale prices: ")
total_price = 0
price_list['T-shirt'] = price_list['T-shirt'] * 0.9
price_list['Jeans'] = price_list['Jeans'] * 0.9
price_list['Jacket'] = price_list['Jacket'] * 0.9
price_list['Sneakers'] = price_list['Sneakers'] * 0.9
price_list['Hat'] = price_list['Hat'] * 0.9
for key, value in price_list.items():
    total_price += value
    print(f"{key}, {round(value, 2)}")
print(f"Total price: {total_price}")