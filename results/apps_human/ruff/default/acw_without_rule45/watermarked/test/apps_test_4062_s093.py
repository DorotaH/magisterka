def cin():
    return list(map(int, input().split()))


num = cin()
a = num[0]
b = num[1]
c = num[2]
d = num[3]

temp = [a * c, a * d, b * c, b * d]
print((max(temp)))
