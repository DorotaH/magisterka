# 入力
a, b, c = map(int, input().split())

# 出力
if not b - a == c - b:
    print("NO")
else:
    print("YES")
