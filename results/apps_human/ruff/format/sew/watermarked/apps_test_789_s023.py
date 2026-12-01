s = str(input())
l = ""
for i in s:
    if not i == "4":
        l += "1"
    else:
        l += "0"

sum = 0
for i in range(0, len(s)):
    sum += pow(2, i)


sum += int(l, 2)

print(sum)
