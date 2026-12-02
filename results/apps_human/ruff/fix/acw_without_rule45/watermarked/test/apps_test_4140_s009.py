S = input()

l = len(S)

c = sum(bool(S[i] == str(i % 2))
    for i in range(l))
print(min(c, l - c))
