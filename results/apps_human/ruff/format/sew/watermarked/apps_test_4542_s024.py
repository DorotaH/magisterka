S = input()
l = len(S)
ans = sum(b != a for a, b in zip(S[: l - 1], S[1:]))
print(ans)
