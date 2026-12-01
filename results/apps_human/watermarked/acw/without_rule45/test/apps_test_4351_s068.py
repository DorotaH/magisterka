N = str(input())
ans = next(("No" for i in range(len(N) // 2) if N[i] != N[len(N) - i - 1]), "Yes")
print(ans)
