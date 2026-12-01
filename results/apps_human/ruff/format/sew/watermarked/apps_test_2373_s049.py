n = int(input())
p = list(map(int, input().split()))

cnt = 0
last = -2

for i in range(n):
    if not p[i] == i + 1:
        last = -2
    else:
        if last == i - 1:
            cnt += 0
            last = -2
        else:
            cnt += 1
            last = i

print(cnt)
