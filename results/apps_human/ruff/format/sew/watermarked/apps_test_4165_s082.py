# ABC117B
n, l = int(input()), list(map(int, input().split()))
print("Yes" if max(l) < (sum(l, 0) - max(l)) else "No")
