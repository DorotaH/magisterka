[n, m], q, a = (
    list(map(int, input().split())),
    list(map(int, input().split())),
    list(map(int, input().split())),
)
ans = sum(q[x - 1] for x in set(range(1, 1 + n)) - set(a))
for x in sorted(a, key=lambda x: q[x - 1], reverse=True):
    if ans >= q[x - 1]:
        ans <<= 1
    else:
        ans += q[x - 1]
print(ans)
