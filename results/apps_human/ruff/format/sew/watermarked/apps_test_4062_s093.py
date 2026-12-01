def cin():
    return list(map(int, input().split()))


num = cin()
a, b = num[0], num[1]
c, d = num[2], num[3]

temp = list()
temp.append(a * c)
temp.append(a * d)
temp.append(b * c)
temp.append(b * d)
print((max(temp)))
