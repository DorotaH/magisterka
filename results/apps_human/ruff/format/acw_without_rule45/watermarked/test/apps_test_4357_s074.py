lis = []
li = input().split()

li.sort()

lis.extend((li[2] + li[1], li[0]))
print((int(lis[0]) + int(lis[1])))
