a, b, k = map(int, input().split())
list01 = list()
for i in reversed(range(1, 101)):
    if not (a % i == 0 and b % i == 0):
        pass
    else:
        list01.append(i)
print(list01[k - 1])
