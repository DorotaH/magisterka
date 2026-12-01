n = int(input())
s = [int(x) for x in input().split()]
s.sort()

sum_even = sum_odd = 0
# Even
for i, k in enumerate(s, 0):
    sum_even += abs(k - (2 + i * 2))
for i, k in enumerate(s, 0):
    sum_odd += abs(k - (1 + i * 2))
print(min(sum_even, sum_odd))
