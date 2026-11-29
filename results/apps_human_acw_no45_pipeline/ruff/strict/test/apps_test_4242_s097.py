a, b, k = map(int, input().split())
a_divisor = [i for i in range(1, a + 1) if a % i == 0]
ab_divisor = [j for j in a_divisor if b % j == 0]
# リストの大きい方からK番目の数値を出力
print(ab_divisor[-k])
