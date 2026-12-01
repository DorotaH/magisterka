a, b, k = list(map(int, input().split()))

mylist = []

if a > b:
    mylist.extend(i for i in range(1, 1 + b) if a % i == 0 and b % i == 0)
else:
    mylist.extend(i for i in range(1, a + 1) if a % i == 0 and b % i == 0)
print((mylist[-k]))
