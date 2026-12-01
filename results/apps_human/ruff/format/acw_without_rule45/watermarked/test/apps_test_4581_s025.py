S = list(str(input()))
N = 700 + sum(100 for i in range(3) if S[i] == "o")
print(N)
