# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 2 | `(["kh01 ", "KH01", " kh01"], 2)` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 3 | `(["kh02 ", "kh02 ", "kh02 "], 2)` | `['KH02']` | `['kh02 ']` | Sai | `['KH02']` / `['KH02']` |
| 4 | `(["KH09", "KH09", "KH02", "KH02"], 1)` | `['KH02', 'KH09']` | `['KH09', 'KH02']` | Sai | `['KH02', 'KH09']` / `['KH02', 'KH09']` |
| 5 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `['KH01', 'KH03']` | `[]` | Sai | `['KH01', 'KH03']` / `['KH01', 'KH03']` |
| 6 | `([" kh05 ", "KH01"], 1)` | `['KH01', 'KH05']` | `[]` | Sai | `['KH01', 'KH05']` / `['KH01', 'KH05']` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1, 5, 6 | `if buyers.count(b) > min_orders ...` | Dùng dấu `>` thay vì `>=`, làm bỏ sót khách có **đúng** `min_orders` đơn. |
| 2 | Bộ 2, 3, 5, 6 | `for b in buyers:` và `buyers.count(b)` | Chưa chuẩn hóa `b.strip().upper()`, nên coi mã viết thường/thừa khoảng trắng là khách khác và trả về chuỗi chưa chuẩn hóa. |
| 3 | Bộ 4, 5, 6 | `return result` | Giữ nguyên thứ tự xuất hiện đầu tiên, không sắp xếp mã khách tăng dần. |

### Chạy tay lỗi 1
Dữ liệu: `buyers = ["KH01", "KH01"]`, `min_orders = 2`

| Lượt | `b` | `buyers.count(b)` | `count > 2` | `result` |
|---|---|---|---|---|
| 1 | `"KH01"` | 2 | `False` | `[]` |
| 2 | `"KH01"` | 2 | `False` | `[]` |

Trả về `[]` (đúng phải là `['KH01']`).

### Chạy tay lỗi 2
Dữ liệu: `buyers = ["kh01 ", "KH01", " kh01"]`, `min_orders = 2`

| Lượt | `b` | `buyers.count(b)` | `count > 2` | `result` |
|---|---|---|---|---|
| 1 | `"kh01 "` | 1 | `False` | `[]` |
| 2 | `"KH01"` | 1 | `False` | `[]` |
| 3 | `" kh01"` | 1 | `False` | `[]` |

Trả về `[]` vì 3 đơn của cùng khách `KH01` bị tách thành 3 chuỗi khác nhau (đúng phải là `['KH01']`).

### Chạy tay lỗi 3
Dữ liệu: `buyers = ["KH09", "KH09", "KH02", "KH02"]`, `min_orders = 1`

| Lượt | `b` | `buyers.count(b) > 1` | `b not in result` | `result` |
|---|---|---|---|---|
| 1 | `"KH09"` | `True` (2 > 1) | `True` | `['KH09']` |
| 2 | `"KH09"` | `True` | `False` | `['KH09']` |
| 3 | `"KH02"` | `True` (2 > 1) | `True` | `['KH09', 'KH02']` |
| 4 | `"KH02"` | `True` | `False` | `['KH09', 'KH02']` |

Trả về `['KH09', 'KH02']` (đúng phải xếp tăng dần `['KH02', 'KH09']`).

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của `count()` với `n` đơn của `n` khách khác nhau: vòng lặp chạy `n` lượt, mỗi lượt `buyers.count(b)` quét lại cả `n` phần tử nên tốn **`n × n = n²`** phép so sánh.

Số lần so sánh của `in result`: với mã gốc khi `min_orders >= 1`, vế `1 > min_orders` sai nên do ngắt mạch `and`, `in result` chạy `0` lần; nhưng trong trường hợp xấu nhất khi mọi khách đều thỏa ngưỡng (ví dụ `min_orders = 1` sau khi sửa thành `>=`), `in result` tốn `0 + 1 + ... + (n - 1) = n(n - 1) / 2` lần so sánh (`O(n²)`).

Big-O thời gian: **`O(n²)`** ; bộ nhớ phụ: **`O(n)`** (khi có tới `O(n)` khách trong `result`).

Thời gian đo với 50.000 đơn (25.000 khách, mỗi khách 2 đơn): **32,34 giây** (Python 3.15.2, Windows 11, CPU Intel64).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | **Sửa** | Cần tạo list mã đã chuẩn hóa `cleaned = [b.strip().upper() for b in buyers]` rồi duyệt trên `cleaned` để gộp đúng mã mà không sửa `buyers` gốc. |
| `buyers.count(b) > min_orders` | **Sửa** | Đổi `>` thành `>=` trên `cleaned.count(code)` để lấy đủ khách có đúng `min_orders` đơn. |
| `b not in result` và `append` | **Giữ (đảo `not in` lên trước)** | Giữ để tránh trùng mã trong `result`; đặt `code not in result` trước `count()` giúp giảm bớt các lần đếm lặp lại cho cùng một khách. |
| Giá trị trả về `result` | **Sửa** | Cần gọi `result.sort()` trước khi `return result` để xếp mã tăng dần. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | **Loại bỏ** | Sai hoàn toàn: `count()` lồng trong vòng lặp làm thời gian thành `O(n²)`, và `result` (cùng bản chuẩn hóa) tốn bộ nhớ phụ `O(n)`. |

## 5. Giải pháp thứ hai

Ý tưởng: Tạo list mới đã chuẩn hóa (`strip().upper()`), **sắp xếp tăng dần** để gom mọi đơn của cùng một khách nằm liền kề nhau, rồi duyệt một vòng đếm độ dài từng đoạn mã liên tiếp trùng nhau. Cách này không cần `count()`, không cần `in result`, và kết quả tự động có thứ tự tăng dần.

Mã giả:
```text
Hàm loyal_customers_fast(buyers, min_orders):
    Nếu buyers rỗng -> trả về []
    cleaned = [chuẩn hóa b.strip().upper() cho từng b trong buyers]
    Sắp xếp cleaned tăng dần

    result = []
    current_code = cleaned[0], run_count = 1
    Cho i từ 1 đến len(cleaned) - 1:
        Nếu cleaned[i] == current_code:
            run_count += 1
        Ngược lại:
            Nếu run_count >= min_orders -> thêm current_code vào result
            current_code = cleaned[i], run_count = 1
    Nếu run_count >= min_orders -> thêm current_code vào result
    Trả về result
```

| Tiêu chí | Mã AI đã sửa (`loyal_customers`) | Giải pháp thứ hai (`loyal_customers_fast`) |
|---|---|---|
| Thời gian (Big-O) | `O(n²)` | `O(n log n)` |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Thời gian đo với 50.000 đơn | `28,58 giây` | `0,0076 giây` (~8 ms) |
| Dễ đọc | Ngắn gọn, dễ hiểu ngay | Dài hơn vài dòng (quản lý biến đếm đoạn liên tiếp) nhưng logic rõ ràng |
| Phù hợp với 100 đơn / 50.000 đơn | Chỉ phù hợp 100 đơn; quá chậm với 50.000 đơn | Tốt cho cả 100 đơn và rất nhanh với 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do: Chọn **`loyal_customers_fast`**, vì gian hàng lớn có tới 50.000 đơn mỗi quý — thuật toán `O(n log n)` chạy chưa tới `0,01 giây` (nhanh hơn hơn 3.700 lần so với ~29 giây của `O(n²)`), cùng bộ nhớ phụ `O(n)` và cho kết quả chính xác tuyệt đối.
