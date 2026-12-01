n = int(input())
p = list(map(int, input().split()))

cnt = mode = 0
for j in range(n):
    if not mode == 0:
        mode = 0
    else:
        if j + 1 == p[j]:
            cnt += 1
            mode = 1

print(cnt)
