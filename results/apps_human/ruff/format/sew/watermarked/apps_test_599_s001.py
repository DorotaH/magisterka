import sys

s = input().strip()


def isPalin(n):
    if n == n[::-1]:
        return True
    return False


for i in range(len(s) + 1):
    for j in "abcdefghijklmnopqrstuvwxyz":
        if isPalin(s[:i] + j + s[i:]):
            print(s[0:i] + j + s[i:])
            return

print("NA")
