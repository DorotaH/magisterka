ans = "NO"
a, b, c = map(int, input().split())
memo = list()
for i in range(1, 10**9):
    tmp = (i * a) % b
    if tmp == c:
        ans = "YES"
        break
    if not tmp in memo:
        memo.append(tmp)
    else:
        break
print(ans)
