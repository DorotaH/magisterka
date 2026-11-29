import math

# b=input()
# c=[]
# for i in range(b):
#     c.append(a[i])
a = list(map(int, input().split()))
# b = list(map(int,input().split()))
s = int(input())

for _ in range(s):
    a[a.index(max(a))] = 2 * a[a.index(max(a))]

print(sum(a))
