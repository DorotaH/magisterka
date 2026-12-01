# 柱の高さa,b,cがb-a=c-bを満たすか

a, b, c = map(int, input().split())

if not b - a == c - b:
    print("NO")
else:
    print("YES")
