n=int(input())
l=input().split(" ")
l = [int(x) for x in l]
route = list()
route.append(n)
current = l[-1]
while 1:
    route.append(current)
    if current == 1:
        break
    current=l[current-2]
for i in range(len(route)):
    print(route[len(route)-i-1],end=" ")