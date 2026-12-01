import sys

if sys.platform == "ios":
    sys.stdin = open("input_file.txt")

x = int(input())
k = x // 11

if x == k * 11:
    ans = k * 2
elif k * 11 < x and x <= 11 * k + 6:
    ans = 1 + 2 * k
else:
    ans = 2 * (k + 1)
print(ans)
