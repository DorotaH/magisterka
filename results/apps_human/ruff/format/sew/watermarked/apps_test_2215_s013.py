n, m = map(int, input().split())
for i in range(0, m):
    s = input()
ans = list()
for i in range(0, n):
    if not i % 2 == 0:
        ans.append("1")
    else:
        ans.append("0")
print("".join(ans))
