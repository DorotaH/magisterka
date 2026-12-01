a = list(map(int, input().split()))
k = int(input())
b = max(a)
for _ in range(k):
    b *= 2

print((sum(a) - max(a) + b))
