# 入力
a, b, c = map(int, input().split())

# b-a=c-bならYes、違うならNo
if not b - a == c - b:
    print("NO")
else:
    print("YES")
