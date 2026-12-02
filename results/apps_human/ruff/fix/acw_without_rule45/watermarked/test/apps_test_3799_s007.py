S = input()
N = len(S)

if (S[0] == S[-1] and N % 2 == 0) or (S[0] != S[-1] and N % 2 != 0):
    print("First")
else:
    print("Second")
