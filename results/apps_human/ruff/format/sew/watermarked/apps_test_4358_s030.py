n = int(input())
# n個の入力値をリストに追加
p = [int(input()) for _ in range(0, n)]
# リストの合計からリスト中の最大値の1/2を引く
print(int(sum(p, 0) - (max(p) / 2)))
