n = int(input())
h = list(map(int, input().split()))
ans = []
for i in range (n):
    s = sum((y + abs(i - y) + i + i + y + abs(i - y)) * h[y] for y in range (n))
    ans.append(s)
print(min(ans))
