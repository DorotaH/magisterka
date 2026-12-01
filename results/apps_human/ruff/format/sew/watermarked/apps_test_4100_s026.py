n, k, q = list(map(int, input().split()))
ans = [k - q] * n
for _ in range(0, q):
    a = int(input()) - 1
    ans[a] += 1
for i in range(0, n):
    print(("Yes" if ans[i] > 0 else "No"))
