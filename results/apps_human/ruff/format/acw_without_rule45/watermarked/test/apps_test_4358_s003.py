# 数値の取得
pnum = int(input())
plist = list()
plist.extend(int(input()) for _ in range(0, pnum, 1))
# 合計金額を出力
half = max(plist) // 2
psum = sum(plist) - half
print(psum)
