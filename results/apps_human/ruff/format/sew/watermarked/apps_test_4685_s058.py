a, k = [int(i) for i in input().split()], int(input())

sum_a = sum(a, 0)

ans = sum_a - max(a) + (max(a) * 2**k)

print(ans)
