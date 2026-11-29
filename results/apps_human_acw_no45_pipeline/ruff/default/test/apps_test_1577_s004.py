import sys, math

n = int(input())
s = input()
a = s.count("A")
b = n - a
if a == b:
    print("Friendship")
elif a < b:
    print("Danik")
else:
    print("Anton")
