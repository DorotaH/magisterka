import sys

inp = sys.stdin
count = [0]

a = inp.readline().strip()
b = inp.readline().strip()
for i in range(len(b)):
    count.append(int(b[i]) + count[i])
lengthA = len(a)
lengthB = len(b)
ans = sum(
    (
        count[i + lengthB - lengthA + 1] - count[i]
        if a[i] == "0"
        else lengthB - lengthA + 1 - count[i + lengthB - lengthA + 1] + count[i]
    )
    for i in range(lengthA)
)
print(ans)
