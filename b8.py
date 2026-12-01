# PHÂN TÍCH LỖI
#
# 1. 7 // 3 = 2 nhưng còn dư 1 đơn nên phải có 3 trang.
# Công thức làm tròn lên bằng số nguyên:
# (n_orders + size - 1) // size
#
# 6 đơn: (6 + 3 - 1) // 3 = 2
# 7 đơn: (7 + 3 - 1) // 3 = 3
# 0 đơn: (0 + 3 - 1) // 3 = 0
#
# 2. Với page = 1, code cũ tính:
# start = 1 * 3 = 3
# Nhưng đơn mới nhất nằm ở vị trí 0 trong newest_first.
# Phải dùng:
# start = (page - 1) * size
#
# 3. Trang 0 vẫn hiện đơn vì code không kiểm tra page hợp lệ.
# Cần kiểm tra page < 1 hoặc page > tổng số trang thì trả về [].
#
# 4. orders[::-1] tạo một list mới có n phần tử.
# Với 50.000 đơn sẽ tạo thêm 50.000 phần tử.
# Bộ nhớ phụ hiện tại là O(n).
#
# 5. Không được đảo cả list. Có thể lấy trực tiếp từ cuối orders.
# Với trang page:
# end = n - (page - 1) * size
# start = max(0, end - size)
# Sau đó tạo list bằng các phần tử cần thiết.
#
# Với trang 2, 7 đơn, size = 3:
# end = 7 - (2 - 1) * 3 = 4
# start = 4 - 3 = 1
# orders[1], orders[2], orders[3]
# Kết quả theo thứ tự mới nhất: DH8004, DH8003, DH8002.
#
# 6. Độ phức tạp:
#
# get_page trước khi sửa:
# Thời gian: O(n)
# Bộ nhớ phụ: O(n)
#
# get_page sau khi sửa:
# Thời gian: O(size)
# Bộ nhớ phụ: O(size)


def total_pages(n_orders, size):
    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    pages = total_pages(len(orders), size)

    if page < 1 or page > pages:
        return []

    end = len(orders) - (page - 1) * size
    start = max(0, end - size)

    result = []

    for i in range(end - 1, start - 1, -1):
        result.append(orders[i])

    return result


orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]

print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
print("Trang 1:", get_page(orders, 1, 3))
print("Trang 2:", get_page(orders, 2, 3))
print("Trang 3:", get_page(orders, 3, 3))
print("Trang 0:", get_page(orders, 0, 3))
print("Trang 4:", get_page(orders, 4, 3))
print("Số trang của 6 đơn:", total_pages(6, 3), "| của 0 đơn:", total_pages(0, 3))