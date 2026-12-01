a, b = map(int, input().split())

mylist = [a + b, a - b, b * a]

newlist = sorted(mylist, reverse=True)

print(newlist[0])
