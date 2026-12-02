from math import floor

nums = list(map(int, input().split()))
seq = [1, 1, 2, 7, 4]

min_c = 10_000_000_000
for i in range(len(nums)):
    min_c = min(min_c, floor(nums[i] / seq[i]))
print(min_c)