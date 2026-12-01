a, k = list(map(int, input().split())), int(input())

a.sort()
a[-1] *= 2 ** k

print((sum(a, 0)))