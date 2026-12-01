import copy

h, w = map(int, input().split())
li = list()
for i in range(0, h):
    li.append(input())
# print(li)
lis = copy.copy(li)
# print(lis)
# list1 = li+lis
# print(list1)
for i in range(0, h):
    print(li[i])
    print(lis[i])
