N = int(input())
p = list(map(int, input().split()))

ans = i = 0
while i < N:
    if p[i] == i + 1:
        ans += 1
        i += 2
    else:
        i += 1
print(ans)
