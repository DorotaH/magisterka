S = input()
res = any(S[i] == S[i + 1] for i in range(len(S) - 1))
print(['Good', 'Bad'][res])
