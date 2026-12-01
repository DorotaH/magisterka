a, b, k = map(int, input().split())

l = [i for i in range(1, a + 1) if a % i == 0 and b % i == 0]
l.sort(reverse=True)
print(l[k - 1])
