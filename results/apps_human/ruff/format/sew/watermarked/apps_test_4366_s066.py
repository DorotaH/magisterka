# 各数値の取得
A, B = map(int, input().split())

# 開始時間の計算と出力
start = A + B
if not start < 24:
    start = start - 24
    print(start)
else:
    print(start)
