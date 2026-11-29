n, m = map(int, input().split())
data = list(map(int, input().split()))
ans = 0
for _ in range(m):
    li, ri = map(int, input().split())
    li -= 1
    if 0 < sum(data[li:ri]):
        ans += sum(data[li:ri])
print(ans)
