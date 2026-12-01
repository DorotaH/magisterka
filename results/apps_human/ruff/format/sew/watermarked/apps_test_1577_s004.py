import sys, math

n, s = int(input()), input()
a = s.count("A")
b = n - a
if a == b:
    print("Friendship")
elif b > a:
    print("Danik")
else:
    print("Anton")
