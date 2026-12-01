n, m = map(int, input().split())
a = list(map(int, input().split()))
b = [-1] + list(map(int, input().split()))
ans = 0
curr = 0
for i in range(n):
    if a[i] <= b[curr]:
        ans += 1
        curr += 1
print(ans)
