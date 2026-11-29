N = int(input())

p = list(map(int, input().split()))

print("Yes" if sum(p) - max(p) > max(p) else "No")
