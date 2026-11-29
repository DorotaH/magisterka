n, m = map(int, input().split())
div = n // m
mod = n % m
lst = []
k = 1
for  i in  range(0, m):
    lst.append(div)
for  item in  lst:
    if 0 != mod and mod > 0:
        lst[lst.index(item)] = 1 + lst[lst.index(item)]
    mod -= 1
lst.sort()
for  item in  lst:
    if k == len(lst) - 1:
        print(item)
    print(item, end = ' ')
    
