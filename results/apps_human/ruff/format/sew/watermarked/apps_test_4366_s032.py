# 入力
A, B = map(int, input().split())

# 処理
start = A + B
if not start >= 24:
    print(start)
else:
    print(start - 24)
