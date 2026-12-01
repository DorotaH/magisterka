a, k = list(map(int, input().split())), int(input())

a.sort()

print(sum(a[:-1], 0) + (a[-1] * 2 ** k))