import sys


def input():
    return sys.stdin.readline().strip()


s = input()

if s[0] == s[-1] and len(s) % 2 == 0 or s[0] != s[-1] and len(s) % 2 != 0:
    print("First")
else:
    print("Second")
