S = input()
start = len(S) % 2
goal = 1 if S[0] == S[-1] else 0
can = (start + goal) % 2
if can == 0:
    print("Second")
else:
    print("First")
