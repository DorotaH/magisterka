# 入力
A, B = map(int, input().split())

# 24時間表記に合わせて出力
if not A + B > 23:
    print(A + B)
else:
    print((A + B) % 24)
