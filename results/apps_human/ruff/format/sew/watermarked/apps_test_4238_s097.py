from sys import stdin

N = list(stdin.readline().rstrip())
d_sum = 0
for n in N:
    d_sum += int(n)
if not d_sum % 9 == 0:
    print("No")
else:
    print("Yes")
