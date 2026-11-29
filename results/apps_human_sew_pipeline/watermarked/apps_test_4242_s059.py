a, b, k = list(map(int, input().split()))

mylist = list()

c = min(a, b)
for i in range(1, c + 1):
    if  0 == a % i and  0 == b % i:
        mylist.append(i)

print((mylist[-k]))