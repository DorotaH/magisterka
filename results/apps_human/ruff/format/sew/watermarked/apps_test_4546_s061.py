# 058a

a, b, c = list(map(int, input().split()))

if not b - a == c - b:
    print("NO")
else:
    print("YES")
