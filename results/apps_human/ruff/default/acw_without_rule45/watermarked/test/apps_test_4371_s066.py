S = str(input())

N = len(S)
X = [abs(753 - int(S[i : i + 3])) for i in range(N - 2)]
print(min(X))
