# ============================================================
# 問題 03: 配列を逆順にする
# ============================================================
# 入力: [1, 2, 3, 4, 5]
# 出力: [5, 4, 3, 2, 1]
# 制約: reverse() / [::-1] は使わない
# ============================================================

# 手順:
# -
# -

def reverse_array(arr: list) -> list:
    pass


# --- 解答例 ---
def reverse_array_answer(arr: list) -> list:
    arr = arr[:]  # 元の配列を変えない
    left, right = 0, len(arr) - 1
    while left < right:
        # 両端を入れ替えながら内側に進む
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr
# 計算量: O(n)


if __name__ == "__main__":
    print(reverse_array([1, 2, 3, 4, 5]))  # [5, 4, 3, 2, 1]
    print(reverse_array([1, 2]))            # [2, 1]
    print(reverse_array([1]))               # [1]
