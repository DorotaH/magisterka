nums = list(map(int, input()))
num_len = len(nums)
sums = sum(nums[i] for i in range(num_len))
if sums % 9 == 0:
    print("Yes")
else:
    print("No")
