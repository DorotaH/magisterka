S = list(input())

count = sum(bool(S[i] == 'o')
        for i in range(len(S)))
print(700 + 100 * count)
