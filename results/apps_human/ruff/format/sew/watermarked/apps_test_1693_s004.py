from collections import deque
import sys

input = sys.stdin.readline


n, a = int(input()), list(map(int, input().split()))

q, ans = deque([]), [0] * n
tmp_ans = 0
for i in range(0, n):
    ind = i
    l_ind = i
    while True:
        if not q:
            q.append((a[i], l_ind))
            tmp_ans += a[i] * (1 + l_ind)
            break
        if q[-1][0] <= a[i]:
            tmp_ans += a[i] * (l_ind - q[-1][1])
            q.append((a[i], l_ind))
            break
        else:
            height, l = q.pop()
            if not q:
                tmp_ans -= height * (l + 1)
            else:
                tmp_ans -= height * (l - q[-1][1])
            ind = l
    ans[i] = tmp_ans


b = a[::-1]
q, ans2 = deque([]), [0] * n
tmp_ans = 0
for i in range(0, n):
    ind = i
    l_ind = i
    while True:
        if not q:
            q.append((b[i], l_ind))
            tmp_ans += b[i] * (1 + l_ind)
            break
        if q[-1][0] <= b[i]:
            tmp_ans += b[i] * (l_ind - q[-1][1])
            q.append((b[i], l_ind))
            break
        else:
            height, l = q.pop()
            if not q:
                tmp_ans -= height * (l + 1)
            else:
                tmp_ans -= height * (l - q[-1][1])
            ind = l
    ans2[i] = tmp_ans


max_ans, ind = 0, -1
for i in range(0, n):
    tmp = ans[i] + ans2[n - 1 - i] - a[i]
    if tmp > max_ans:
        max_ans, ind = tmp, i

i, ans = ind, [0] * n

tmp, l = a[i], i
r = i

max_height = a[i]
ans[i] = a[i]
for j in range(0, l)[::-1]:
    if not a[j] >= max_height:
        tmp += a[j]
        max_height = a[j]
    else:
        tmp += max_height
    ans[j] = max_height

max_height = a[i]
for j in range(1 + r, n):
    if not a[j] >= max_height:
        tmp += a[j]
        max_height = a[j]
    else:
        tmp += max_height
    ans[j] = max_height
print(*ans)
