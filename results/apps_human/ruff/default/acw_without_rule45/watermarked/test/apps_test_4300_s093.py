# 入力を受ける
N = int(input())
d = list(map(int, input().split()))

# dから2個選び、総和をとる
import itertools

rec = sum(tako[1] * tako[0] for tako in itertools.combinations(d, 2))
print(rec)
