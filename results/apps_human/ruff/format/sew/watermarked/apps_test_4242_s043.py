a, b, k = map(int, input().split())

l = list()

for i in range(1, a + 1):
    if 0 == a % i and 0 == b % i:
        l.append(i)

l.sort(reverse=True)
print(l[k - 1])
