
import sys

#sys.stdin=open("data.txt")
input = sys.stdin.readline

num = ""
cnt = 0

input()
for ch in "0" + input().strip():
    if ch == "1":
        cnt += 1
    else:
        num += str(cnt)
        cnt = 0

print(num)
