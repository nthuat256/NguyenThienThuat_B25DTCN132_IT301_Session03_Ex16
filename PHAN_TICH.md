# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

Hai hàm đếm nhận `n` và `k` là số nguyên: `n` là tổng số ô, `k` là số ô cần chọn. Kết quả là số nguyên không âm, không dùng số thực.

| Hàm | Đầu vào | Trường hợp thường | Trường hợp biên / bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | Hai số nguyên `n`, `k` | Trả về số tổ hợp C(n, k) | `k < 0`, `k > n` hoặc `n < 0`: trả về `0`; `k == 0` hoặc `k == n`: trả về `1` |
| `choose_count_v2(n, k)` | Hai số nguyên `n`, `k` | Trả về cùng kết quả với v1 bằng phép nhân và chia nguyên | Xử lý các trường hợp biên giống v1 |
| `prize_message(n, k)` | Hai số nguyên `n`, `k` | Chuỗi thông báo có số cách chọn | `n <= 0` hoặc `k <= 0`: dữ liệu không hợp lệ; `k > n`: thông báo không đủ ô |

Lưu ý: hàm đếm vẫn coi chọn 0 ô là 1 cách theo toán tổ hợp. Riêng trò chơi yêu cầu số ô và số ô chọn phải lớn hơn 0 nên `prize_message` báo dữ liệu không hợp lệ khi `k <= 0` hoặc `n <= 0`.

## 2. Giải pháp 1 — Đệ quy có ghi nhớ (Memoization)

**Ý tưởng:** Xét ô cuối cùng: nếu chọn ô đó thì còn `k - 1` ô cần chọn trong `n - 1` ô; nếu không chọn thì còn `k` ô trong `n - 1` ô. Dùng `lru_cache` lưu kết quả các bài toán con đã tính, tránh tính lại cùng một cặp `(n, k)`.

**Minh họa 5 chọn 2:**

`C(5, 2) = C(4, 1) + C(4, 2) = 4 + 6 = 10`.

**Mã giả:**

```text
CHOOSE(n, k):
    nếu k < 0 hoặc k > n: trả về 0
    nếu k = 0 hoặc k = n: trả về 1
    nếu (n, k) đã có trong bộ nhớ đệm: trả về kết quả đã lưu
    kết quả = CHOOSE(n - 1, k - 1) + CHOOSE(n - 1, k)
    lưu kết quả với khóa (n, k)
    trả về kết quả
```

**Ba câu hỏi kiểm tra đệ quy (Lesson 01):**

1. Điều kiện dừng là gì? `k == 0` hoặc `k == n` trả về `1`; trường hợp `k` ngoài `[0, n]` trả về `0`.
2. Mỗi lần gọi có tiến gần điều kiện dừng không? Có, cả hai lời gọi đều giảm `n` đi 1, nên cuối cùng chạm điều kiện dừng.
3. Kết quả bài toán lớn được tạo từ bài toán nhỏ như thế nào? Cộng hai kết quả: chọn ô cuối và không chọn ô cuối.

Độ sâu call stack lớn nhất là **n lời gọi** (mỗi tầng giảm `n` một đơn vị). Với `n = 300`, tối đa khoảng 300 frame, thấp hơn nhiều so với giới hạn đệ quy mặc định của Python.

## 3. Giải pháp 2 — Công thức nhân và chia nguyên

**Ý tưởng:** Dùng công thức tổ hợp theo dạng tích: `C(n,k) = (n-k+1)/1 * (n-k+2)/2 * ... * n/k`. Chọn `k = min(k, n-k)` để giảm số vòng lặp; mỗi bước nhân rồi chia nguyên, vì vậy kết quả luôn chính xác và không cần lưu bảng.

**Minh họa 5 chọn 2:** Bắt đầu `result = 1`; bước 1: `1 * 4 // 1 = 4`; bước 2: `4 * 5 // 2 = 10`.

**Mã giả:**

```text
CHOOSE(n, k):
    nếu k < 0 hoặc k > n: trả về 0
    k = min(k, n - k)
    result = 1
    cho i từ 1 đến k:
        result = result * (n - k + i) // i
    trả về result
```

Đây là giải pháp lặp, không có call stack đệ quy. Phép chia luôn là chia nguyên chính xác ở từng bước theo công thức tổ hợp.

## 4. Đo thời gian và số lời gọi

Đo bằng `timeit`, mỗi trường hợp chạy 10.000 lần và lấy lần chạy nhanh nhất trong 5 lượt. Với v1, bộ nhớ đệm được xóa trước mỗi lần tính để đo đúng chi phí tính mới; số lời gọi lấy từ `cache_info()` sau một lần tính độc lập. Với v2, số vòng lặp chính là `k` sau khi lấy `min(k, n-k)`.

| n, k | V1 (giây/lần) | V2 (giây/lần) | Lời gọi v1 (tổng; mới + cache hit) | Vòng lặp v2 |
|---|---:|---:|---:|---:|
| 16, 8 | 0.00001288 | 0.00000045 | 129 (80 + 49) | 8 |
| 18, 9 | 0.00001686 | 0.00000049 | 163 (99 + 64) | 9 |
| 20, 10 | 0.00002052 | 0.00000053 | 201 (120 + 81) | 10 |
| 22, 11 | 0.00002430 | 0.00000057 | 243 (143 + 100) | 11 |

**Môi trường đo:** Python 3.13.5; Linux x86_64 (môi trường máy ảo/container, 3 vCPU). Thời gian thực tế có thể khác tùy máy; các số đo trên chỉ dùng để so sánh hai cách làm trong cùng môi trường.

## 5. So sánh

| Tiêu chí | Giải pháp 1: đệ quy + ghi nhớ | Giải pháp 2: nhân/chia nguyên |
|---|---|---|
| Thời gian (Big-O) | `O(n*k)` trạng thái được ghi nhớ | `O(min(k, n-k))` vòng lặp |
| Bộ nhớ phụ, kể cả call stack (Big-O) | `O(n*k)` bộ nhớ đệm và `O(n)` call stack | `O(1)` biến phụ, không có call stack đệ quy |
| Kết quả đo | Chậm hơn trong cả bốn kích thước; số trạng thái tăng theo n và k | Nhanh hơn rõ rệt; chỉ cần 8–11 vòng lặp ở các phép đo |
| Dễ đọc, dễ bảo trì | Công thức Pascal gần với cách giải thích bài toán, nhưng cần hiểu đệ quy và cache | Công thức tích ngắn, vòng lặp đơn giản; cần giữ phép chia nguyên đúng thứ tự |
| Phù hợp bối cảnh | Dùng được với 300 ô nhờ cache, nhưng tốn bộ nhớ hơn và không cần thiết | Phù hợp nhất: nhanh, ít bộ nhớ, không đệ quy, số nguyên chính xác |

**Lựa chọn:** `prize_message` sử dụng `choose_count_v2`. Với yêu cầu 300 chọn 150 trong 2 giây, v2 chỉ thực hiện 150 vòng lặp, dùng bộ nhớ phụ hằng số và không có nguy cơ `RecursionError`. V1 vẫn được giữ lại để thể hiện giải pháp đệ quy có ghi nhớ và so sánh theo yêu cầu.

## 6. Chạy tay với 5 ô chọn 2

### Giải pháp 1 — Đệ quy có ghi nhớ

Cây lời gọi (ký hiệu `*` là bài toán con đã được tính và lấy lại từ cache):

```text
C(5,2)
├── C(4,1)
│   ├── C(3,0) = 1
│   └── C(3,1)
│       ├── C(2,0) = 1
│       └── C(2,1)
│           ├── C(1,0) = 1
│           └── C(1,1) = 1
└── C(4,2)
    ├── C(3,1) * = 3
    └── C(3,2)
        ├── C(2,1) * = 2
        └── C(2,2) = 1
```

Các bài toán con lặp lại là `C(3,1)` và `C(2,1)`. Có **11 trạng thái được tính mới** và **2 lần gọi lấy cache**, tổng cộng **13 lần gọi hàm**. Giá trị cuối: `C(4,1) = 4`, `C(4,2) = 6`, nên `C(5,2) = 10`.

### Giải pháp 2 — Nhân và chia nguyên

| Bước | i | Phép tính | result |
|---|---:|---|---:|
| Khởi tạo | - | - | 1 |
| 1 | 1 | `1 * (5 - 2 + 1) // 1` | 4 |
| 2 | 2 | `4 * (5 - 2 + 2) // 2` | 10 |

Không có bài toán con bị tính lặp. Hàm được gọi **1 lần**, thực hiện **2 vòng lặp / 2 bước cập nhật** và trả về `10`.
