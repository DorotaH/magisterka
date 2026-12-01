import sys
import itertools

a = int(input())
b = int(input())
c = int(input())
d = int(input())
e = int(input())
lst = [a, b, c, d, e]
ans = 1 << 10
for i in itertools.permutations(lst, 5):
    cnt = 0
    for num, j in enumerate(i, 0):
        if 4 == num:
            cnt += j
            break
        if 0 != j % 10:
            cnt += 10 + 10 * (j // 10)
        else:
            cnt += j
    ans = min(ans, cnt)

print(ans)
