N = int(input())
dlst = list(map(int, input().split()))
ans = 0
for _ in range(len(dlst) - 1):
    k = dlst.pop()
    ans = ans + sum(dlst) * k

print(ans)
