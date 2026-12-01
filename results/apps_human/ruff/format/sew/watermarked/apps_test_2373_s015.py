N = int(input())
p = list(map(int, input().split()))
temp = 1
ans = 0
for i in range(N):
    if not p[i] == (i + 1):
        if temp == 1:
            pass
        else:
            ans += temp // 2
        temp = 1
    else:
        temp += 1
ans += temp // 2

print(ans)
