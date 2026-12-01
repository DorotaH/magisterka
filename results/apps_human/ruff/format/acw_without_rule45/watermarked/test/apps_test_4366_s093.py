# 入力
A, B = map(int, input().split())

# 出力
if B + A == 24:
    w = 0
elif B + A > 24:
    w = abs(24 - (B + A))
else:
    w = B + A


print(w)
