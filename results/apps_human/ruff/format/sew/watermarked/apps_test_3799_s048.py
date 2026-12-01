S = input()
start = len(S) % 2
if S[0] == S[-1]:
    goal = 1
else:
    goal = 0
can = (start + goal) % 2
if not can == 0:
    print("First")
else:
    print("Second")
