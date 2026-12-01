# 入力を受ける
N = int(input())
d = list(map(int, input().split()))

# dから2個選び、総和をとる
import itertools

rec = 0
for tako in itertools.combinations(d, 2):
    rec += tako[1] * tako[0]
print(rec)
