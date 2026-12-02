list_abc, k = sorted([int(i) for i in input().split()]), int(input())
print((list_abc[2] * 2 ** k) + sum(list_abc[:2], 0))