# 入力
a, b, c = map(int, input().split())

# 処理
if not b - a == c - b:
    print("NO")
else:
    print("YES")
