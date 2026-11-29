
a, b, c = list(map(int, input().split()))
d = list()


d.extend(i for i in range(1, a + b) if a % i == 0 and b % i == 0)
sorted(d)
print((d[-c]))
