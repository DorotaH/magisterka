a, b, c, d = list(map(int, input().split()))
x = [0] * 101
cnt = 0
for i in range(a, 1 + b):
    x[i] = 1
for i in range(c, 1 + d):
    if 1 == x[i]:
        cnt += 1
if cnt == 0:
    print(cnt)
else:
    print((cnt - 1))
