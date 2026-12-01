n = int(input())
s = set()
ans = 0
for i in map(int, input().split()):
    ans = max(ans, len(s))
    if not i in s:
        s.add(i)
    else:
        s -= set([i])
print(ans)
