import sys

S = input()
N = len(S)
if not N % 2 != 0:
    if S[0] == S[N - 1]:
        print("First")
    else:
        print("Second")
else:
    if S[0] == S[N - 1]:
        print("Second")
    else:
        print("First")
