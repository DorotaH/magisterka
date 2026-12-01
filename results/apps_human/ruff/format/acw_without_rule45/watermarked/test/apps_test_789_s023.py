s = str(input())
l = "".join("0" if i == "4" else "1" for i in s)
sum = 0
for i in range(0, len(s)):
    sum += 2**i


sum += int(l, 2)

print(sum)
