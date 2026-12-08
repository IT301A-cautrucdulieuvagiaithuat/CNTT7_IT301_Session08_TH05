# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thông báo mới nhất | Số lượng k (chuỗi số nguyên dương) | Danh sách k thông báo, đánh số từ 1 | `Lỗi: Số thông báo phải là số nguyên dương` |
| Thêm thông báo | Chuỗi thông báo 1-60 ký tự | `Đã thêm. Có <size> thông báo.` | `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| Xem theo thứ tự | Vị trí i, đếm từ 1 | Nội dung thông báo tại vị trí i | `Lỗi: Thứ tự phải từ 1 đến <size>` |
| Đo so sánh | Chọn loại phép đo 1 hoặc 2 | Bảng kết quả n, thời gian list và danh sách liên kết | `Lựa chọn không hợp lệ.` |
| Thoát | Chọn 5 | `Cảm ơn bạn đã mua sắm trên Tiki!` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo bảng thông báo mẫu bằng danh sách liên kết.
2. In menu và đọc lựa chọn người dùng.
3. Lựa chọn 1 đọc k, gọi `latest`, rồi in từng thông báo có đánh số.
4. Lựa chọn 2 đọc chuỗi, gọi `push`, rồi in số lượng sau khi thêm.
5. Lựa chọn 3 đọc i, gọi `notice_at`, rồi in thông báo tương ứng.
6. Lựa chọn 4 chọn phép đo, gọi hàm benchmark và in kết quả.
7. Lựa chọn 5 in lời cảm ơn và kết thúc vòng lặp.

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | O(n) | O(1) | `insert(0)` phải dịch các phần tử; danh sách liên kết chỉ đổi `head` và `size` |
| Đọc vị trí i | O(1) | O(n) | list truy cập trực tiếp bằng chỉ số; danh sách liên kết phải duyệt từ `head` |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo:

Phiên bản Python: 3.14.5  
Hệ thống: Windows AMD64  
CPU: AMD64 Family 25 Model 117 Stepping 2

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm vào đầu | 10000 | 17.0631 | 3.6473 |
| Thêm vào đầu | 20000 | 70.8402 | 5.9487 |
| Thêm vào đầu | 40000 | 231.1278 | 11.7837 |
| Đọc theo vị trí | 2000 | 0.0092 | 3.5113 |
| Đọc theo vị trí | 4000 | 0.0048 | 7.2783 |
| Đọc theo vị trí | 8000 | 0.0061 | 16.1343 |

## 5. Kết luận

- Danh sách liên kết phù hợp hơn để chèn thông báo mới nhất vào đầu, vì thao tác luôn O(1).
- List Python truy cập chỉ số nhanh hơn khi đọc theo vị trí, trong khi danh sách liên kết cần duyệt từ đầu nên có thể chậm tăng dần theo n.
