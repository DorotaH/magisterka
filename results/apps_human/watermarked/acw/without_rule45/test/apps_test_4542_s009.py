S = input()
count = sum(bool(S[i] != S[i + 1])
        for i in range(len(S) - 1))
print(count)
