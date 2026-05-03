# ============================================================
# 問題 01: 重複を除いた配列を返す
# ============================================================
# 入力: [1, 2, 2, 3, 4, 4, 5]
# 出力: [1, 2, 3, 4, 5]
# 制約: set() は使わない
# ============================================================

# 【Step 1】手順を日本語で書く（コードより先に）
# -
# -
# -

# 【Step 2】自分で実装する
def remove_duplicates(arr: list) -> list:
    dict = {}
    output = []
    for i in arr:
        if i not in dict:
            output.append(i)
            dict[i] = True
    return output


# 【Step 3】AIに同じ問題を投げてみる
# → Claude や ChatGPT に「set()を使わずに重複除去を実装して」と聞く

# 【Step 4】比較して言語化する
# Q1. AIの実装と自分の実装で何が違った？
#     →
# Q2. AIが選んだデータ構造・ロジックの理由を説明できるか？
#     →
# Q3. 計算量は？より良い書き方はあるか？
#     →

# 【Step 5】設計判断を書く
# なぜこの実装を選ぶか:


# --- 解答例 (Step 2の後に見る) ---
def remove_duplicates_answer(arr: list) -> list:
    seen = {}
    output = []
    for i in arr:
        if i not in seen:        # dictのルックアップはO(1)
            output.append(i)
            seen[i] = True
    return output
# 計算量: O(n)


if __name__ == "__main__":
    print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))  # [1, 2, 3, 4, 5]
    print(remove_duplicates([5, 5, 5]))               # [5]
    print(remove_duplicates([1, 2, 3]))               # [1, 2, 3]
