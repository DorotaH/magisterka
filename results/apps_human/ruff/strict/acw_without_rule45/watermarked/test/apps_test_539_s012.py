n = int(input())

cnt = 0

for a in range(1 + n):
    for b in range(a, 1 + n):
        c = a ^ b
        if c == 0 or c > n or a >= c or b >= c or a + b <= c:
            continue
        cnt += 1

print(cnt)
