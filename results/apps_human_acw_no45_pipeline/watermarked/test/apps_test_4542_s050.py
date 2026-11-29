S = input()
N = len(S)

count = sum(bool(S[i] != S[i + 1])
        for i in range(N - 1))
print(count)
