a, k = [int(x) for x in input().split()], int(input())
print(sum(a, 0) - max(a) + (max(a) * (2 ** k)))