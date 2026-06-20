from tabulate import tabulate

class Product():
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.__total_revenue = 0
        self.__revenue_type = ""
    
    @property
    def total_revenue(self):
        return self.__total_revenue
    
    @property
    def revenue_type(self):
        return self.__revenue_type    

    def calculate_revenue(self):
        revenue = (self.price * self.quantity_sold - self.discount)
        self.__total_revenue = max(0, revenue)
        return self.__total_revenue

    def classify_revenue(self):
        if self.__total_revenue >= 50000000:
            self.__revenue_type = "Cao"
        elif self.__total_revenue >= 20000000:
            self.__revenue_type = "Khá"
        elif self.__total_revenue >= 5000000:
            self.__revenue_type = "Trung Bình"
        else:
            self.__revenue_type = "Thấp"
        return self.__revenue_type


class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self):
        while True:
            product_id = input("Nhập mã sản phẩm muốn thêm: ").strip().upper()
            if not product_id:
                print("Mã sản phẩm không được để trống")
                continue
            if any(product.id == product_id for product in self.products):
                print("Sản phẩm đã tồn tại vui lòng nhập mã khác")
                continue
            break
        while True:
            product_name = input("Nhập tên sản phẩm cần thêm: ").strip().title()
            if not product_name:
                print("Vui lòng nhập tên cho sản phẩm muốn thêm")
                continue
            break
        while True:
            try:
                price = int(input("Nhập giá bán sản phẩm: ").strip())
                if price <= 0:
                    print("Giá bán không hợp lệ yêu cầu lớn hơn 0")
                    continue
                quantity = int(input("Nhập số lượng sản phẩm đã bán (0 - 10,000): ").strip())
                if quantity < 0 or quantity > 10000:
                    print("Số lượng sản phẩm không hợp lệ vui lòng nhập đúng số lượng định mức")
                    continue
                discount = int(input("Nhập giá muốn giảm cho sản phẩm: ").strip())
                if discount < 0:
                    print("Giảm giá không được âm")
                    continue
            except ValueError:
                print("Vui lòng nhập số")
                continue
            break
        product = Product(product_id, product_name, price, quantity, discount)
        total_revenue = product.calculate_revenue()
        type_revenue = product.classify_revenue()
        self.products.append(product)
        print(f"Tổng doanh thu: {total_revenue:,}VND")
        print(f"Loại doanh thu: {type_revenue}")
        print("Thêm sản phẩm thành công")

    def show_all(self):
        if not self.products:
            print("Dánh sách sản phẩm đang rỗng!")
            return
        data = []
        for product in self.products:
            product_price = f"{product.price:,}VND"
            product_discount = f"{product.discount:,}VND"
            product_total_revenue = f"{product.total_revenue:,}VND"
            data.append([product.id, product.name, product_price, product.quantity_sold, product_discount, product_total_revenue, product.revenue_type])
        headers = ["Mã Sản Phẩm", "Tên Sản Phẩm", "Giá Bán", "Số lượng", "Giảm Giá", "Tổng Doanh Thu", "Loại Doanh Thu"]
        print("\n--- Danh Sách Sản Phẩm ---")
        print(tabulate(data, headers=headers, tablefmt="grid"))

    def update_product(self):
        while True:
            product_id = input("Nhâp mã sản phẩm cần cập nhật: ").strip().upper()
            if not product_id:
                print("Mã sản phẩm không được để trống")
                continue
            break
        for product in self.products:
            if product.id == product_id:
                while True:
                    try:
                        price = int(input("Nhập giá bán sản phẩm: ").strip())
                        if price <= 0:
                            print("Giá bán không hợp lệ yêu cầu lớn hơn 0")
                            continue
                        quantity = int(input("Nhập số lượng sản phẩm đã bán (0 - 10,000): ").strip())
                        if quantity < 0 or quantity > 10000:
                            print("Số lượng sản phẩm không hợp lệ vui lòng nhập đúng số lượng định mức")
                            continue
                        discount = int(input("Nhập giá muốn giảm cho sản phẩm: ").strip())
                        if discount < 0:
                            print("Giảm giá không được âm")
                            continue
                    except ValueError:
                        print("Vui lòng nhập số")
                        continue
                    break
                product.price = price
                product.quantity_sold = quantity
                product.discount = discount
                product.calculate_revenue()
                product.classify_revenue()
                print("Cập nhật sản phẩm thành công!")
                return
        print("Không tìm thấy sản phẩm")

    def delete_product(self):
        while True:
            product_id = input("Nhâp mã sản phẩm cần cập nhật: ").strip().upper()
            if not product_id:
                print("Mã sản phẩm không được để trống")
                continue
            break
        found = None
        for product in self.products:
            if product.id == product_id:
                found = product
                break
        if found is None:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
        while True:
            confirm = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N):").strip().upper()
            if confirm == "N":
                print("Đã hủy thao tác xóa!")
                return
            elif confirm == "Y":
                self.products.remove(found)
                print("Thông báo khi xóa thành công: Xóa sản phẩm thành công!")
                return
            else:
                print("Vui lòng nhập đúng ký tự đề xuất")
                continue
            
    def search_product(self):
        while True:
            product_name = input("Nhập tên sản phẩm cần tìm: ").strip().upper()
            if not product_name:
                print("Tên sản phẩm không được để trống")
                continue
            break
        data = []
        for product in self.products:
            if product_name.lower() in product.name.lower():
                data.append([product.id, product.name, product.price, product.quantity_sold, product.discount, product.total_revenue, product.revenue_type])
                
        if not data:
            print("Không tìm thấy sản phẩm phù hợp!")
            return
        
        headers = ["Mã Sản Phẩm", "Tên Sản Phẩm", "Giá Bán", "Số lượng", "Tổng Doanh Thu", "Loại Doanh Thu"]
        print("\n--- Danh Sách Sản Phẩm Tìm Thấy ---")
        print(tabulate(data, headers=headers, tablefmt="grid"))
    
    def statistics(self):
        count_weak = 0
        count_mid = 0
        count_good = 0
        count_high = 0
        for product in self.products:
            if product.revenue_type == "Thấp":
                count_weak += 1
            elif product.revenue_type == "Trung Bình":
                count_mid += 1
            elif product.revenue_type == "Khá":
                count_good += 1
            elif product.revenue_type == "Cao":
                count_high += 1
        print("\n--- Thống Kê Doanh Thu ---")
        print(f"""1. Doanh thu thấp: {count_weak}
2. Doanh thu trung bình: {count_mid}
3. Doanh thu khá: {count_good}
4. Doanh thu cao: {count_high}""")

def main():
    manager = ProductManager()
    while True:
        choice = input("""================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn: """).strip()
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_product()
            case "3":
                manager.update_product()
            case "4":
                manager.delete_product()
            case "5":
                manager.search_product()
            case "6":
                manager.statistics()
            case "7":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()



