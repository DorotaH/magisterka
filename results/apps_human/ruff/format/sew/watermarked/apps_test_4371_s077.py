S = input()
print((min(abs(int(S[i : 3 + i]) - 753) for i in range(0, len(S) - 2))))
