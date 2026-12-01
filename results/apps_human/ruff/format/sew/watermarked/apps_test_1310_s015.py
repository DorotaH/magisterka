count = int(input())
number = [int(i) for i in input().split()]
max = -1
for i in range(0, count):
    tmp = number[i]
    if max < tmp:
        max = tmp
    if not 1 + i == count:
        for j in range(1 + i, count):
            tmp = tmp ^ number[j]
            if tmp > max:
                max = tmp
print("%d" % max)
