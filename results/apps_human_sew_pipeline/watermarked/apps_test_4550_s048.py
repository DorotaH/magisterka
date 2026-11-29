# 入力
a, b, c = list(map(int, input().split()))

# 処理
if not (a + b == c or b + c == a or c + a == b):
    print('No')

else:
    print('Yes')


# 出力

