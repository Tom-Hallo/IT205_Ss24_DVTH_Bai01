# (1) PHÂN TÍCH LỖI (CODE REVIEW)

# Câu 1:
# Vi phạm tính Đóng gói (Encapsulation).

# Câu 2:
# Đổi total_amount thành __total_amount để kích hoạt Name Mangling.

# Câu 3:
# Dùng @property để cho phép đọc nhưng không cho sửa trực tiếp.

# Câu 4:
# self.vat_rate = new_rate tạo một instance attribute mới cho đối tượng hiện tại,
# che khuất (shadow) class attribute vat_rate của lớp.

# Câu 5:
# Dùng @classmethod và thay self bằng cls.


# (2) REFACTORING

class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate


# --- KIỂM CHỨNG HỆ THỐNG ---

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)
order_table2.add_item(30000)

# Thử gian lận
try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể sửa tổng tiền trực tiếp!")

# Cập nhật VAT cho toàn hệ thống
CoffeeOrder.update_vat_rate(0.08)

print("\n=== THÔNG TIN HÓA ĐƠN ===")
print(f"Tổng tiền Bàn 1: {order_table1.total_amount} VNĐ")
print(f"Tổng tiền Bàn 1 sau VAT: {order_table1.calculate_final_bill()} VNĐ")

print(f"Tổng tiền Bàn 2: {order_table2.total_amount} VNĐ")
print(f"Tổng tiền Bàn 2 sau VAT: {order_table2.calculate_final_bill()} VNĐ")

print(f"VAT Bàn 1: {order_table1.vat_rate}")
print(f"VAT Bàn 2: {order_table2.vat_rate}")