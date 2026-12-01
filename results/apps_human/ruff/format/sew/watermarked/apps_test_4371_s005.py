S = input()
x = len(S)
y = [abs(753 - int(S[n : n + 3])) for n in range(x)]
y.sort()
print(y[0])
