r, c, n, k = list(map(int, input().split()))
data = [[False for _ in range(c)] for _ in range(r)]
for _ in range(n):
    x, y = list(map(int, input().split()))
    x -= 1
    y -= 1
    data[x][y] = True
ans = 0
for a in range(1 + r):
    for b in range(1 + c):
        for e in range(r):
            for d in range(c):
                cnt = 0
                flag = False
                for i in range(a):
                    for j in range(b):
                        if 0 <= i + e < r and 0 <= d + j < c:
                            if data[i + e][d + j]:
                                cnt += 1
                        else:
                            flag = True
                            break
                    if flag:
                        break
                if flag:
                    continue
                if cnt >= k:
                    ans += 1
print(ans)
