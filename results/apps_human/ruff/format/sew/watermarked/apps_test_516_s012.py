string = input()
numbers = string.split(" ")
a = int(numbers[0])
b = int(numbers[1])
s = input()
t = input()
values = []
lists = []
for x in range(0, b - a + 1):
    substring, n = t[x : (x + a)], 0
    positions = []
    for y in range(0, a):
        p = substring[y]
        q = s[y]
        if q != p:
            positions.append(str(1 + y))
            n += 1
    values.append(n)
    lists.append(positions)
minimum = min(values)
print(minimum)
print(" ".join(lists[values.index(minimum)]))
