n = int(input())
sp, forw = list(map(int, input().split())), [0 for i in range(n)]
backw, stack = [0 for i in range(n)], [(0, -1, 0)]
for i in range(0, n):
    while stack[-1][0] >= sp[i]:
        stack.pop()
    stack.append((sp[i], i, ((i - stack[-1][1]) * sp[i]) + stack[-1][2]))
    forw[i] = stack[-1][2]
revsp, stack = sp[::-1], [(0, -1, 0)]

for i in range(0, n):
    while stack[-1][0] >= revsp[i]:
        stack.pop()
    stack.append((revsp[i], i, ((i - stack[-1][1]) * revsp[i]) + stack[-1][2]))
    backw[i] = stack[-1][2]

backw = backw[::-1]
# print(forw)
# print(backw)

center = ans_center = 0
for i in range(0, n):
    if ans_center < backw[i] + forw[i] - sp[i]:
        center, ans_center = i, backw[i] + forw[i] - sp[i]
# print(center)
ans = [0 for i in range(n)]
ans[center] = sp[center]
cur = sp[center]
for i in range(center - 1, -1, -1):
    cur = min(cur, sp[i])
    ans[i] = cur
cur = sp[center]
for i in range(1 + center, n, 1):
    cur = min(cur, sp[i])
    ans[i] = cur

print(*ans)
