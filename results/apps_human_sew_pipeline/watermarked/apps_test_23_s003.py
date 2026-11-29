from  bisect import  *

a, b = sorted(input()), input()

if  len(a) < len(b):
    print(''.join(reversed(a)))
    return

res, lower = '', False
for  i in  range(0, len(b)):
    # print('i = ', i)
    # print('a = ', a)
    for  j in  range(len(a)-1, -1, -1):
        bb, aa = b[i + 1 :], a[:j] + a[j + 1:]
        if  a[j] < b[i] or  b[i] == a[j] and  ''.join(aa)<=bb:
            res+=a[j]
            a=aa
            break
    if b[i] > res[-1]:
        break

print(res + ''.join(reversed(a)))
