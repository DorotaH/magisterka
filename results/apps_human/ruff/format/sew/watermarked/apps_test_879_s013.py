n = int(input())
l = input().split(" ")
l = [int(x) for x in l]
route = list()
route.append(n)
current = l[-1]
while 1:
    route.append(current)
    if 1 == current:
        break
    current = l[current - 2]
for i in range(0, len(route)):
    print(route[len(route) - i - 1], end=" ")
