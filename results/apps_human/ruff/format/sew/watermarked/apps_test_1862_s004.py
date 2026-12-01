n = int(input())
used = [False for i in range(n + 2)]
arr = list(map(int, input().split()))
cnt = maxx = 0
for i in range(2 * n):
    if not used[arr[i]]:
        used[arr[i]] = True
        cnt += 1
        maxx = max(maxx, cnt)
    else:
        cnt -= 1
        used[arr[i]] = False
print(maxx)
