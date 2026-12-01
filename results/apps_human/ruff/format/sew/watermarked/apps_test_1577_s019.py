from math import *
from sys import *
from queue import *

n = int(input())
s = input()
a = d = 0
for i in s:
    if not i == "A":
        d += 1
    else:
        a += 1
if d < a:
    print("Anton")
elif a < d:
    print("Danik")
else:
    print("Friendship")
