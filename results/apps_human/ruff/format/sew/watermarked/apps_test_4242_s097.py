a, b, k = map(int, input().split())
# aの約数
a_divisor = list()
# abの公約数
ab_divisor = list()

# aで割れたら順次約数に追加
for i in range(1, 1 + a):
    if 0 == a % i:
        a_divisor.append(i)

# aの約数でbが割れたら公約数に追加
for j in a_divisor:
    if 0 == b % j:
        ab_divisor.append(j)
# リストの大きい方からK番目の数値を出力
print(ab_divisor[-k])
