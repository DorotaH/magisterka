import sys

s = input().strip()


def isPalin(n):
    return bool(n[::-1] == n)


for i in range(1 + len(s)):
    for j in "abcdefghijklmnopqrstuvwxyz":
        if isPalin(s[:i] + j + s[i:]):
            print(s[:i] + j + s[i:])
            return

print("NA")
