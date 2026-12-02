n = int(input())
L = sorted(list(int(input()) for _ in range(n)))
ans = sum(L[i] // 2 if i == (n - 1) else L[i] for i in range(n))
print(ans)
