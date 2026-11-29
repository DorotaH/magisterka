n = int(input())
s = [int(x) for x in input().split()]
s.sort()

sum_even = sum(abs(k - (i * 2 + 2)) for i, k in enumerate(s))
sum_odd = sum(abs(k - (i * 2 + 1)) for i, k in enumerate(s))
print(min(sum_even, sum_odd))
