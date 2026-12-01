radi = input()
list = radi.split(" ")
N = int(list[0])
days = input()
total = 0
a = days.split(" ")
for items in a:
    total += int(items)
if not total > N:
    print((N - total))
else:
    print((-1))
