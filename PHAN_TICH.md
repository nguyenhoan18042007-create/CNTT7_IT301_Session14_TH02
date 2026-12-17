# Phân tích Phúc Long

| Chức năng | Đầu vào và kết quả |
|---|---|
| Xem thực đơn | In mã, tên và giá từng món theo thứ tự thực đơn. |
| Bán món | Cắt khoảng trắng và đổi mã sang chữ hoa. Kiểm tra mã và số ly nguyên từ 1 đến 20, rồi cộng vào sales. Mã lạ hoặc số ly sai báo lỗi và giữ nguyên ca. |
| Thống kê | In các món có lượt bán theo thứ tự thực đơn, tính thành tiền bằng số ly nhân đơn giá. Ca rỗng chỉ in tổng 0đ. |
| Bán chạy nhất | Tìm số ly lớn nhất, liệt kê tất cả món cùng số ly theo thứ tự thực đơn. Ca rỗng báo lỗi. |
| Thoát | In lời chào và kết thúc. |

Mỗi lượt, CLI đọc lựa chọn, gọi hàm nghiệp vụ tương ứng, in kết quả hoặc thông báo lỗi, rồi hiện lại menu.

Sales khởi đầu là {}. Bán td02 ba ly tạo {TD02: 3}. Mã XX99 và số ly sai không đổi dữ liệu. Bán CF03 ba ly tạo {TD02: 3, CF03: 3}. Bán TD02 thêm một ly tạo {TD02: 4, CF03: 3}. Tổng là 4 × 50.000 + 3 × 45.000 = 335.000đ.

List ghi giao dịch mất O(1) khấu hao mỗi lần, nhưng nếu duyệt n lượt bán cho từng mã trong m món thì cuối ca cần O(mn), hoặc O(n²) khi thực hiện vòng lồng theo từng giao dịch. Dict cập nhật trung bình O(1), và báo cáo quét m món một lần, O(m).
