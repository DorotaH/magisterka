N = int(input())
li = input().split('0')
for i in range(len(li)):
    li[i] = li[i].count('1')

if not len(li) == 0:
    li = list(map(str,li))
    print("".join(li))
else:
    print ("0")
    