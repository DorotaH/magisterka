s = input()
n = len(s)

move = 0
if s[-1] == s[0]:
    move = 1

move = (n - move) % 2

if not move == 1:
    print("Second")
else:
    print("First")
