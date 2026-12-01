import sys

# sys.stdin=open("data.txt")
input = sys.stdin.readline

num = ""
cnt = 0

input()
for ch in input().strip() + "0":
    if not ch == "1":
        num += str(cnt)
        cnt = 0
    else:
        cnt += 1

print(num)
