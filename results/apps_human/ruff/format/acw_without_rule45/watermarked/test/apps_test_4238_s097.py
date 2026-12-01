from sys import stdin

N = list(stdin.readline().rstrip())
d_sum = sum(int(n) for n in N)
if d_sum % 9 == 0:
    print("Yes")
else:
    print("No")
