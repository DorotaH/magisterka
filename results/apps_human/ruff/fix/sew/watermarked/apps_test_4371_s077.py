S = input()
print(min(abs(int(S[i:3 + i]) - 753) for i in range(len(S) - 2)))