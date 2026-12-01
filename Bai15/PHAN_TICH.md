# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH02", "KH01"], 2)` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 2 | `(["KH03", "kh03 ", " KH03"], 2)` | `['KH03']` | `[]` | Sai | `['KH03']` / `['KH03']` |
| 3 | `(["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2)` | `['KH02', 'KH09']` | `['KH09', 'KH02']` | Sai | `['KH02', 'KH09']` / `['KH02', 'KH09']` |
| 4 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `['KH01', 'KH03']` | `[]` | Sai | `['KH01', 'KH03']` / `['KH01', 'KH03']` |
| 5 | `(["KH01", "KH01", "kh01 "], 1)` | `['KH01']` | `['KH01']` (ngẫu nhiên đúng do `kh01 ` chỉ có 1 đơn, nhưng nếu `kh01 ` có 2 đơn sẽ bị trùng) | Đúng (ngẫu nhiên) | `['KH01']` / `['KH01']` |
| 6 | `(["KH05", "KH02"], 1)` | `['KH02', 'KH05']` | `[]` | Sai | `['KH02', 'KH05']` / `['KH02', 'KH05']` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1: `(["KH01", "KH02", "KH01"], 2)` | `if buyers.count(b) > min_orders ...` | Dùng dấu `>` (lớn hơn hẳn) thay vì `>=` ("từ `min_orders` đơn trở lên"), nên bỏ sót khách có đúng `min_orders` đơn. |
| 2 | Bộ 2: `(["KH03", "kh03 ", " KH03"], 2)` | `for b in buyers:` và `buyers.count(b)` | Không chuẩn hóa mã khách (`strip().upper()`), nên `"KH03"`, `"kh03 "`, `" KH03"` bị coi là 3 khách khác nhau. |
| 3 | Bộ 3: `(["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2)` | `result.append(b)` và `return result` | Không sắp xếp `result` tăng dần theo mã; kết quả giữ nguyên thứ tự xuất hiện đầu tiên. |

### Chạy tay lỗi 1
Bộ dữ liệu: `buyers = ["KH01", "KH02", "KH01"]`, `min_orders = 2`.
- Lượt 1 (`b = "KH01"`): `buyers.count("KH01") = 2`. Kiểm tra `2 > 2` -> `False` -> không thêm `"KH01"`.
- Lượt 2 (`b = "KH02"`): `buyers.count("KH02") = 1`. Kiểm tra `1 > 2` -> `False` -> không thêm `"KH02"`.
- Lượt 3 (`b = "KH01"`): `buyers.count("KH01") = 2`. Kiểm tra `2 > 2` -> `False`.
- Kết quả trả về `[]` (sai, lẽ ra phải là `['KH01']`).

### Chạy tay lỗi 2
Bộ dữ liệu: `buyers = ["KH03", "kh03 ", " KH03"]`, `min_orders = 2`.
- Lượt 1 (`b = "KH03"`): `buyers.count("KH03") = 1` (vì không khớp `"kh03 "` và `" KH03"`). Không đủ ngưỡng.
- Lượt 2 (`b = "kh03 "`): `buyers.count("kh03 ") = 1`. Không đủ ngưỡng.
- Lượt 3 (`b = " KH03"`): `buyers.count(" KH03") = 1`. Không đủ ngưỡng.
- Kết quả trả về `[]` (sai, lẽ ra phải là `['KH03']`).

### Chạy tay lỗi 3
Bộ dữ liệu: `buyers = ["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"]`, `min_orders = 2`.
- Lượt 1 (`b = "KH09"`): `count = 3 > 2`, chưa có trong `result` -> `result = ['KH09']`.
- Lượt 2 (`b = "KH02"`): `count = 3 > 2`, chưa có trong `result` -> `result = ['KH09', 'KH02']`.
- Các lượt 3..6: đều đã có trong `result`, bỏ qua.
- Hàm trả về `['KH09', 'KH02']` mà không sắp xếp (sai, lẽ ra phải là `['KH02', 'KH09']`).

## 3. Độ phức tạp thật của mã AI

- Số lần so sánh của `count()` với $n$ đơn của $n$ khách khác nhau: mỗi lần gọi `buyers.count(b)` phải duyệt toàn bộ $n$ phần tử của `buyers`. Với $n$ lượt lặp của `for b in buyers`, tổng số lần so sánh là **$n \times n = n^2$**.
- Số lần so sánh của `in result`:
  - Khi `min_orders >= 1` (mỗi khách chỉ có 1 đơn nên điều kiện `count > min_orders` luôn sai): `result` rỗng, `in result` không được gọi (0 lần, do short-circuit `and`).
  - Trong trường hợp tổng quát khi mọi phần tử đều thỏa ngưỡng (ví dụ `min_orders = 0` với $n$ khách khác nhau): `result` tăng dần từ 0 lên $n - 1$ phần tử, nên `in result` thực hiện tối đa $0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$ phép so sánh.
- Big-O thời gian: **$O(n^2)$** ; bộ nhớ phụ: **$O(k)$** với $k$ là số khách đạt ngưỡng (trường hợp xấu nhất $k = n$ nên là **$O(n)$**). Lời giải thích "$O(n)$, bộ nhớ phụ $O(1)$" của AI là **sai**.
- Thời gian đo với 50.000 đơn (25.000 khách, mỗi khách 2 đơn): **66.49 giây** (Python 3.13.14, Windows).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Giữ cấu trúc duyệt tuần tự cho hàm 1 nhưng phải duyệt trên danh sách đã chuẩn hóa (`strip().upper()`) để không sửa list gốc và gom đúng mã khách. |
| `buyers.count(b) > min_orders` | Sửa | Đổi `>` thành `>=` để tính cả khách có đúng `min_orders` đơn; gọi `count()` trên danh sách đã chuẩn hóa. |
| `b not in result` và `append` | Giữ (trên bản đã chuẩn hóa) | Dùng để loại trùng khi thêm vào `result` ở hàm 1; hàm 2 thay bằng đếm nhóm liên tiếp sau khi sắp xếp. |
| Giá trị trả về `result` | Sửa | Phải gọi `result.sort()` trước khi trả về để mã khách xếp tăng dần theo đúng yêu cầu nghiệp vụ. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai hoàn toàn về độ phức tạp: `count()` trong vòng lặp tạo ra độ phức tạp $O(n^2)$, còn `result` tốn bộ nhớ $O(k)$ (tối đa $O(n)$). |

## 5. Giải pháp thứ hai

Ý tưởng:
- Chuẩn hóa toàn bộ mã khách (`b.strip().upper()`) vào một list mới rồi **sắp xếp tăng dần** bằng `sorted(...)` (không sửa list gốc, không dùng `set`/`dict`).
- Sau khi sắp xếp, các đơn của cùng một khách sẽ đứng liền kề nhau. Chỉ cần duyệt tuyến tính **một lượt** để đếm số đơn liên tiếp của từng mã; nếu `count >= min_orders` thì thêm vào `result`. Vì đầu vào đã sắp xếp tăng dần nên `result` tự động đúng thứ tự mà không cần `in result` hay sắp xếp lại.

Mã giả:
```text
HÀM loyal_customers_fast(buyers, min_orders):
    NẾU buyers rỗng:
        TRẢ VỀ []
    normalized <- SẮP_XẾP([b.strip().upper() với mỗi b trong buyers])
    result <- []
    current <- normalized[0]
    count <- 1
    VỚI i TỪ 1 ĐẾN len(normalized) - 1:
        NẾU normalized[i] == current:
            count <- count + 1
        NGƯỢC LẠI:
            NẾU count >= min_orders:
                thêm current vào result
            current <- normalized[i]
            count <- 1
    NẾU count >= min_orders:
        thêm current vào result
    TRẢ VỀ result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ | $O(n \log n)$ |
| Bộ nhớ phụ (Big-O) | $O(n)$ | $O(n)$ |
| Thời gian đo với 50.000 đơn | ~66 giây (hàm đếm `count()` bậc hai) | 0.0122 giây |
| Dễ đọc | Rất ngắn gọn, dễ hiểu | Dễ đọc, rõ ràng (2 bước: sắp xếp rồi đếm nhóm) |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp với 100 đơn; quá chậm với 50.000 đơn | Tốt cho cả 100 đơn và 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do:
- Chọn **Giải pháp thứ hai (`loyal_customers_fast`)** vì gian hàng lớn có tới 50.000 đơn mỗi quý; giải pháp thứ hai chạy trong **0.0122 giây** (nhanh hơn hàng nghìn lần so với ~66.49 giây của cách dùng `count()`), đồng thời vẫn giữ nguyên list đầu vào, không dùng `set`/`dict` và bảo đảm kết quả chính xác tuyệt đối.
