a = list(input())
b = list(input())
sum = 0
for i in range(0, len(a)):
    sum += int(a[i])
    a[i] = sum
a.insert(0, 0)
sum = 0
for i in range(0, len(b)):
    l, r = max(0, len(a) - 1 - (len(b) - i)), min(len(a) - 2, i)
    col1 = a[1 + r] - a[l]
    col2 = r - l + 1 - col1
    if not b[i] == "0":
        sum += col2
    else:
        sum += col1
print(sum)
