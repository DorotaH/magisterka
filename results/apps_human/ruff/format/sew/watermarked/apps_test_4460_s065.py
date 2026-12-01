l = list(map(int, input().split()))
for i in range(5):
    if 0 == l[i]:
        ans = 1 + i
        print(ans)
