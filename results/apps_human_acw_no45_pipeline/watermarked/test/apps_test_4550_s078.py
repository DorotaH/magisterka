# 入力
a, b, c = map(int, input().split())

# 処理
if a + b == c or a + c == b or b + c == a:
    print('Yes')
else:
    print('No')
