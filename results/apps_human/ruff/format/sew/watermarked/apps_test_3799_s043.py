S = input()
N = len(S)
if not N % 2 == 0:
    if S[0] == S[-1]:
        print("Second")
    else:
        print("First")
else:
    if S[0] == S[-1]:
        print("First")
    else:
        print("Second")
