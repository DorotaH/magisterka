n = int(input())
p = [int(input()) for _ in range(0, n)]
# リストの合計からリスト中の最大値の1/2を引く
print(int(sum(p) - max(p) / 2))
