# 入力
A, B = map(int, input().split())

# 24時間表記に合わせて出力
if B + A > 23:
    print((B + A) % 24)
else:
    print(B + A)
