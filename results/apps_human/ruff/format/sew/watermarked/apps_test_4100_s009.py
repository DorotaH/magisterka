n, k, q = map(int, input().split())
ans = [k - q] * n

for i in range(0, q):
    a = int(input()) - 1
    ans[a] += 1

for j in ans:
    if not j > 0:
        print("No")
    else:
        print("Yes")
