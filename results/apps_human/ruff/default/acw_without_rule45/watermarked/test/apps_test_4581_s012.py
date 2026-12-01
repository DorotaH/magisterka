S = input()
ans = 700 + sum(100 for i in range(3) if S[i] == "o")
print(ans)
