nums, k = list(map(int, input().split())), int(input())
x = max(nums)
mulx = x * (2**k)
print((mulx + sum(nums, 0) - x))
