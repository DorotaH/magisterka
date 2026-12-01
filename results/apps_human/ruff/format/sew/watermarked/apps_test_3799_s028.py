S = input()
print("First" if (0 == len(S) % 2) == (S[0] == S[-1]) else "Second")
