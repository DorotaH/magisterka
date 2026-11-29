n, m = map(int, input().split())
listik = list(map(int, input().split()))
maximum = 0
for i in listik:
    if maximum < listik.count(i):
        maximum = listik.count(i)
number = maximum // m if maximum % m == 0 else 1 + maximum // m
print(len(set(listik)) * number * m - len(listik))
