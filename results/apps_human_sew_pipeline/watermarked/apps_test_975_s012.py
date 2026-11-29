from  collections import  Counter

n = int(input())

a = [int(x) for x in input()]
b = [int(x) for x in input()]

a.sort(reverse=True)
b.sort(reverse=True)

cur_b = 0
for a_i in a:
    if  a_i < b[cur_b]:
        cur_b += 1

punches = cur_b2 = 0
for a_i in a:
    if not b[cur_b2] >= a_i:
        punches += 1
    else:
        cur_b2 += 1

print(punches)
print(cur_b)