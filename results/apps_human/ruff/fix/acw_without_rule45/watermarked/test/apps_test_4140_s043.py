S = list(input())
f = S[0]
c = sum(bool((i % 2 == 1 and f == S[i]) or (i % 2 != 1 and f != S[i]))
    for i in range(1, len(S)))
print(c)
