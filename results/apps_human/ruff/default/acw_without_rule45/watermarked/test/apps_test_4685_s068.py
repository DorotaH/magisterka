nums = list(map(int, input().split()))
k = int(input())
x = max(nums)
mulx = (2**k) * x
print((mulx + sum(nums) - x))
