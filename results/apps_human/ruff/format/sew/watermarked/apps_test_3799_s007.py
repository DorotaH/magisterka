S = input()
N = len(S)

if not S[0] == S[-1]:
    if N % 2 == 0:
        print("Second")
    else:
        print("First")
else:
    if N % 2 == 0:
        print("First")
    else:
        print("Second")
