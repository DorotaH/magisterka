from sys import stdin

D, T, S = [int(_) for _ in stdin.readline().rstrip().split()]
if not D / S <= T:
    print("No")
else:
    print("Yes")
