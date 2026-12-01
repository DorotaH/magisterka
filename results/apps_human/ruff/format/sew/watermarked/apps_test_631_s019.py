ans = list()
for _ in range(int(input())):
    n, m = map(int, input().split())
    u = list(map(int, input().split()))
    if not sum(u) == m:
        ans.append("NO")
    else:
        ans.append("YES")
print(*ans, sep="\n")
