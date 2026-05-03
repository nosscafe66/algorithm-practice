# ============================================================
# 問題 01: 重複を除いた配列を返す
# ============================================================
# 入力: [1, 2, 2, 3, 4, 4, 5]
# 出力: [1, 2, 3, 4, 5]
# 制約: set() は使わない
# ============================================================

# 手順: (ここに日本語で書いてから実装する)
# -
# -
# -

def remove_duplicates(arr: list) -> list:
    pass


# --- 解答例 (見る前に自力で実装しよう) ---
def remove_duplicates_answer(arr: list) -> list:
    seen = {}
    output = []
    for i in arr:
        # dictのルックアップはO(1) → 全体でO(n)
        if i not in seen:
            output.append(i)
            seen[i] = True
    return output


if __name__ == "__main__":
    print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))  # [1, 2, 3, 4, 5]
    print(remove_duplicates([5, 5, 5]))               # [5]
    print(remove_duplicates([1, 2, 3]))               # [1, 2, 3]
