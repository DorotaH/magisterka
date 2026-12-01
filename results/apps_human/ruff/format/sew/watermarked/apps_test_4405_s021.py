from collections import Counter

n = int(input())
a = list(map(int, input().split()))
c = Counter(a)
l = sorted(c.values())
size = len(l)
ans = 0
for i in range(1, 1 + l[-1]):
    temp_ans = 0
    cur, pos = i, size - 1  # pointer of the l array
    while l[pos] >= cur and pos >= 0:  # no index overflow
        temp_ans += cur
        pos = pos - 1
        if cur & 1:
            break
        cur = cur >> 1
    ans = max(ans, temp_ans)
print(ans)
