"""Đếm số cách chọn ô quà trong trò chơi Mở hộp may mắn."""

from functools import lru_cache


@lru_cache(maxsize=None)
def _choose_recursive(n, k):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return _choose_recursive(n - 1, k - 1) + _choose_recursive(n - 1, k)


def choose_count_v1(n, k):
    """Đệ quy có ghi nhớ: dùng công thức Pascal, O(n*k) thời gian và O(n*k) bộ nhớ; stack O(n)."""
    if n < 0 or k < 0 or k > n:
        return 0
    return _choose_recursive(n, k)


def choose_count_v2(n, k):
    """Tính tích chia nguyên lần lượt: O(min(k,n-k)) thời gian và O(1) bộ nhớ phụ."""
    if n < 0 or k < 0 or k > n:
        return 0
    k = min(k, n - k)
    result = 1
    for i in range(1, k + 1):
        result = result * (n - k + i) // i
    return result


def prize_message(n, k):
    """Tạo thông báo; dùng v2 có thời gian O(min(k,n-k)) và O(1) bộ nhớ phụ."""
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    count = choose_count_v2(n, k)
    return f"Có {count} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
