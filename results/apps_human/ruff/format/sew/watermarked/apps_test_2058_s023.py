import sys

inp = open("B.txt", "r") if False else sys.stdin
count = [0]

a = inp.readline().strip()
b = inp.readline().strip()
for i in range(0, len(b)):
    count.append(count[i] + int(b[i]))
lengthA = len(a)
lengthB = len(b)
ans = 0
for i in range(0, lengthA):
    if not a[i] == "0":
        ans += lengthB - lengthA + 1 - count[lengthB + i - lengthA + 1] + count[i]
    else:
        ans += count[lengthB + i - lengthA + 1] - count[i]
print(ans)
