price_dict={"apple":100,"mobile":40000,"bat":20000,"vegetables":100,"car":1000000,"accesories":5000}
price_dict["petrol"]=(110)
print(price_dict)
price_dict.pop("mobile")
print(price_dict)
total=0
for items in price_dict.values():
   total+=items
   average=total/len(price_dict)
print(average)
