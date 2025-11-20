products = {"A": 10, "B": 120, "C": 300, "D": 440}

if "A" in products:
    print(f"Giá của sản phẩm A là: {products['A']}")
else:
    print("Sản phẩm A đã bị xóa")
sorted_products = sorted(products.items(), key=lambda x: x[1])
print("Danh sách sản phẩm sau khi sắp xếp theo giá:")
for key, value in sorted_products:
    print(f"{key}: {value}")
total_value = sum(products.values())
print(f"Tổng giá trị các sản phẩm còn lại: {total_value}")
for key, value in list(products.items()): 
    if value > 200:
        del products[key]

print("Danh sách sản phẩm sau khi xóa các sản phẩm giá > 200:")
for key, value in products.items():
    print(f"{key}: {value}")
