from sys import stdin

n = int(stdin.readline().rstrip())

if not n%2:
    print(n//2 - 1)
else:
    print((n-1)//2)