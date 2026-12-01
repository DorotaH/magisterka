m, n = [int(x) for x in input().split(" ")]
raw = list(input())
p = 0
cnt = 1
prt = 0
while m - n - 1 > p:
    for j in range(n):
        key = 0
        if raw[n + p - j] == "1":
            p = n + p - j
            cnt += 1
            key = 1
            break
        else:
            pass
    if key == 0:
        prt = 1
        break
if prt == 1:
    print(-1)
else:
    print(cnt)
