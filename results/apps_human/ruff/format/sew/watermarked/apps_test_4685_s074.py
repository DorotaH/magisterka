a, k = list(map(int, input().split())), int(input())
a.sort(reverse=True)
a[0] *= 2**k
print(sum(a, 0))
