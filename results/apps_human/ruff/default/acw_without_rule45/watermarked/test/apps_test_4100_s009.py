n, k, q = map(int, input().split())
ans = [k - q] * n

for _ in range(q):
    a = int(input()) - 1
    ans[a] += 1

for j in ans:
    if 0 < j:
        print("Yes")
    else:
        print("No")
