products = {"A": 10, "B": 120, "C": 300, "D": 440}
for key, value in list(products.items()):
    if value < 100:
        del products[key]

print(products)
