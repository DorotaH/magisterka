import sys

input = sys.stdin.readline

k, x = map(int, input().split())
if not k * 500 >= x:
    print("No")
else:
    print("Yes")
