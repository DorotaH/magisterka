import sys

if sys.platform == "ios":
    sys.stdin = open("input_file.txt")

x = int(input())
k = x // 11

if x == k * 11:
    ans = 2 * k
elif k * 11 < x and x <= k * 11 + 6:
    ans = 2 * k + 1
else:
    ans = 2 * (k + 1)
print(ans)
