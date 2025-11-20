products = [
    ("A001", "Bút bi", 50, 1000),
    ("A002", "Vở 200 trang", 30, 15000),
    ("A003", "Tẩy", 100, 500),
    ("A004", "Thước kẻ", 40, 7000),
    ("A005", "Bút chì", 60, 2000)
]

def add_product():
    code = input("Nhập mã sản phẩm: ")
    for product in products:
        if product[0] == code:
            print("Mã sản phẩm đã tồn tại")
            return

    name = input("Nhập tên sản phẩm: ")

    try:
        quantity = int(input("Nhập số lượng sản phẩm: "))
        price = float(input("Nhập giá sản phẩm: "))
    except ValueError:
        print("Số lượng và giá phải là số.")
        return

    products.append((code, name, quantity, price))
    print("Thêm sản phẩm thành công")   


def show_products():
    for product in products:
        print(product)


def search_product():
    code = input("Nhập mã sản phẩm cần tìm: ")

    found = False
    for product in products:
        if product[0] == code:
            print("Thông tin sản phẩm:")
            print("Mã sản phẩm:", product[0])
            print("Tên sản phẩm:", product[1])
            print("Số lượng:", product[2])
            print("Giá:", product[3])
            found = True
            break

    if not found:
        print("Sản phẩm không tồn tại")


def update_product():
    code = input("Nhập mã sản phẩm cần sửa: ")

    for i, product in enumerate(products):
        if product[0] == code:
            editProductName = input("Nhập tên mới (Enter để giữ nguyên): ")
            editQuantity = input("Nhập số lượng mới (Enter để giữ nguyên): ")
            editPrice = input("Nhập giá mới (Enter để giữ nguyên): ")

            if editProductName == "":
                editProductName = product[1]
            if editQuantity == "":
                editQuantity = product[2]
            else:
                editQuantity = int(editQuantity)
            if editPrice == "":
                editPrice = product[3]
            else:
                editPrice = float(editPrice)

            products[i] = (product[0], editProductName, editQuantity, editPrice)

            print("Cập nhật thông tin sản phẩm thành công")
            return

    print("Sản phẩm không tồn tại")


def delete_product():
    code = input("Nhập mã sản phẩm cần xóa: ")

    for product in products:
        if product[0] == code:
            products.remove(product)   
            print("Xóa sản phẩm thành công")
            return

    print("Sản phẩm không tồn tại")


def menu():
    while True:
        print("\nMenu Quản lý:")
        print("1. Thêm sản phẩm mới.")
        print("2. Hiển thị danh sách sản phẩm.")
        print("3. Tìm kiếm sản phẩm theo mã sản phẩm.")
        print("4. Cập nhật thông tin sản phẩm.")
        print("5. Xóa sản phẩm theo mã sản phẩm.")
        print("0. Thoát chương trình.")
        choice = input("Chọn chức năng: ").strip()
        
        if choice == "1":
            add_product()
        elif choice == "2":
            show_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            delete_product()
        elif choice == "0":
            print("Thoát chương trình.")
            break
        else:
            print("Khác: Vui lòng nhập lại.")

menu()
