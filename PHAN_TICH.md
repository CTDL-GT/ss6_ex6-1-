# Phân tích lỗi chèn điểm dừng

## 1. Chạy tay mã cũ khi chèn "Chợ Lớn" ở chỉ số 1

Trước khi chèn, `_data = ["Đón khách", "Bến Thành", "Sân bay", None]`, `_size = 3`.
Vòng lặp cũ đi từ đầu ra cuối (`j` tăng):

| Vòng | Phép gán | `_data` sau vòng |
|---|---|---|
| `j = 1` | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", None]` |
| `j = 2` | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Bến Thành", "Bến Thành"]` |

"Sân bay" bị mất ngay ở vòng `j = 1`, vì ô `[2]` bị ghi đè trước khi giá trị cũ được dời đi. Sau vòng lặp, ghi "Chợ Lớn" vào ô `[1]` tạo ra danh sách sai `["Đón khách", "Chợ Lớn", "Bến Thành", "Bến Thành"]`.

## 2. Vòng dịch đúng

Dời từ cuối về đầu, với `j` chạy từ `_size` xuống `index + 1`:

| Vòng | Phép gán | `_data` sau vòng |
|---|---|---|
| `j = 3` | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Sân bay", "Sân bay"]` |
| `j = 2` | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", "Sân bay"]` |

Ghi "Chợ Lớn" vào ô `[1]` được `["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]`. Có **2 lần dịch tham chiếu**.

## 3. Nguyên nhân `IndexError` ở lần chèn thứ hai

Sau lần chèn đầu, lộ trình có `_size = 4` và `_capacity = 4` (mã cũ không mở rộng trước khi chèn). Khi chèn tiếp, vòng cũ cố ghi vào `_data[4]`, vượt chỉ số cuối hợp lệ `3`, nên phát sinh `IndexError`. Chỉ số `-1` còn không được chuẩn hóa, khiến vòng lặp bắt đầu từ `j = -1` và xử lý sai các phần tử trước khi chạm chỉ số vượt giới hạn. Bản sửa chuẩn hóa chỉ số, sau đó mở rộng mảng khi đầy và trước khi dịch.

## 4. Chuẩn hóa chỉ số

Mã cũ chỉ chặn chỉ số lớn hơn `_size`; `-1` được đưa nguyên vào `range`, thay vì chuyển thành chỉ số `_size - 1`. Theo đặc tả, với 3 điểm, `-1` thành `2` (chèn trước điểm cuối). Với `-99`, `size + index` âm nên chặn về `0`, tức chèn đầu. Chỉ số dương lớn hơn `size` được chặn về `size`, tức chèn cuối.

## 5. Số tham chiếu phải dịch với lộ trình 6 điểm

| Chỉ số chèn | Số tham chiếu dịch |
|---:|---:|
| `0` | `6` |
| `2` | `4` |
| `len` (`6`) | `0` |

Trường hợp xấu nhất là chèn đầu danh sách và dịch `n` phần tử, nên thời gian là **O(n)**. Trường hợp tốt nhất là chèn cuối khi còn chỗ, không dịch phần tử nào, nên là **O(1)**. Nếu phải mở rộng mảng, riêng lần chèn đó cần chép các phần tử hiện có; chèn cuối có độ phức tạp khấu hao **O(1)** qua nhiều lần chèn.

## 6. Bộ dữ liệu thử và kết quả mong đợi

1. **Lộ trình rỗng:** chèn `"Nhà"` ở chỉ số `0` → `["Nhà"]`, số điểm `1`.
2. **Chèn khi đầy:** lộ trình `["A", "B"]` (dung lượng 2), chèn `"X"` ở chỉ số `1` → `["A", "X", "B"]`; mảng tăng dung lượng trước khi dịch.
3. **Chỉ số âm:** lộ trình `["A", "B", "C"]`, chèn `"X"` ở `-1` → `["A", "B", "X", "C"]`.
4. **Chỉ số vượt:** lộ trình `["A", "B"]`, chèn `"X"` ở `99` → `["A", "B", "X"]`.
