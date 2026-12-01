N = int(input())

p = list(map(int, input().split()))

print("Yes" if max(p) < sum(p, 0) - max(p) else "No")
