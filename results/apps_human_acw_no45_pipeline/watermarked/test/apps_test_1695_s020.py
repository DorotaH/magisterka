n, m = list(map(int, input().split()))
arr = [input() for _ in range(n)]
ans = 0
ent = list(map(int, input().split()))
count = 5 * [0]
for i in range(m):
    for j in range(n):
        count[ord(arr[j][i]) - 65] += ent[i]
    ans += max(count)
    count = [0, 0, 0, 0, 0]
print(ans)


