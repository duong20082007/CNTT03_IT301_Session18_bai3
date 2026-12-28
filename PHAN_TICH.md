# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|Xem xuất chiếu |str |In từng dòng và cuối cùng 'xếp xong sau <k> lượt' |Menu phụ khác 1, 2: '...' Không sửa list gốc |
|Thêm xuất chiếu |code, film, time_text, seats_text: str |Đã thêm suất <MÃ> |Lỗi: Mã suất trống hoặc đã có: <mã>, Lỗi: Tên phim không được để trống, ... |
|Đặt vé |code, qty_text: str |Đặt vé thành công. Còn <k> ghế |Lỗi: Không có suất <MÃ>, Lỗi: Suất <MÃ> chỉ còn <k> ghế,... .Lỗi không đổi số ghế |
|Thoát |str |Tạm biệt! |Menu chính khác 1-4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4 |

## 2. Luồng chương trình (cả menu phụ)
1. Khởi tạo shows = make_shows()
2. Lặp vô hạn:
   - Gọi show_menu() và đọc choice
   - Nếu choice == '1':
     - In menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống), đọc sub
     - Nếu sub == "1": gọi sort_shows(shows, 'gio')
     - Nếu sub == "2": gọi sort_shows(shows, 'ghe')
     - Khác 1, 2: in Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2 và quay lại vòng lặp.
     - In danh sách suất và số lượt (xếp xong sau <passes> lượt)
   - Nếu choice == '2': nhập mã suất, tên phim, giờ chiếu, số ghế; gọi add_show() trong try...except ValueError
   - Nếu choice == '3': nhập mã suất, số vé; gọi book() trong try...except ValueError
   - Nếu choice == '4': in Tạm biệt! và break
   - Khác 1-4: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4

## 3. Hàm so sánh cho hai cách xếp
Ta viết hàm _compare_shows(a, b, mode) trả True khi suất a phải đứng sau suất b:
- mode == 'gio':
  - Nếu a[2] != b[2] thì trả a[2] > b[2]
  - Nếu cùng giờ thì trả a[0] > b[0]
- mode == "ghe` (ghế trống giảm dần, cùng số ghế theo mã):
  - Nếu a[3] != b[3] thì trả a[3] < b[3]
  - Nếu cùng số ghế thì trả a[0] > b[0]

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay
GIẢI THUẬT: 
1. Nếu shows rỗng trả ([], 0)
2. Sao chép data = shows[:] để không làm thay đổi shows gốc
3. Gán n = len(data), passes = 0
4. Lặp i từ 0 đến n - 2:
   - Đặt swapped = False
   - Lặp j từ 0 đến n - 2 - i:
     - Nếu _compare_shows(data[j], data[j + 1], mode) là True: đổi chỗ data[j] và data[j + 1], đặt swapped = True
   - Tăng`passes += 1
   - Nếu not swapped: break (dừng sớm)
5. Trả (data, passes)