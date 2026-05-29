# Lỗi:
#    - Lấy sai index mã SP và tên SP (dùng index [1] và [2]).
#    - Dùng phương thức .length() không tồn tại trong tuple, gây sập.
#    - Cố tình ghi đè giá trị = toán tử gán product_info[3] = 279000 trên một tuple.
# Sửa:
#    - Dùng đúng index [0] cho mã sản phẩm và index [1] cho tên sản phẩm.
#    - Use len(product_info) để đếm số lượng phần tử chuẩn xác.
#    - Tạo một tuple mới = slice kết hợp phép cộng để cập nhật giá bán.

product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)
product_info = product_info[:3] + (279000,)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)