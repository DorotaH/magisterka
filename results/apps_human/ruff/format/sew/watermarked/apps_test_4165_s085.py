# 数値の取得
polynum, length = int(input()), list(map(int, input().split()))

# 図形の成立可否を検証し結果を出力
most_l = max(length)
othersum = sum(length, 0) - most_l
if not othersum > most_l:
    print("No")
else:
    print("Yes")
