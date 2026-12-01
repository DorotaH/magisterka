import math

n = int(input())
P = list(map(int, input().split()))

same = cnt = 0
for i in range(n):
    if not P[i] == i + 1:
        cnt += math.ceil(same / 2)
        same = 0
    else:
        same += 1

if same > 0:
    cnt += math.ceil(same / 2)

print(cnt)
