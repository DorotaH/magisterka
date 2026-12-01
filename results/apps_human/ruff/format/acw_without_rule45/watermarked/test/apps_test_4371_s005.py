S = input()
x = len(S)
y = [abs(753 - int(S[n : 3 + n])) for n in range(x)]
y.sort()
print(y[0])
