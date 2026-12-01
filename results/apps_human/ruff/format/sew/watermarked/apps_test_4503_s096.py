# ABC153B
h, n = map(int, input().split())
a = list(map(int, input().split()))
print("Yes" if sum(a, 0) >= h else "No")
