nums = list(map(int, input()))
num_len = len(nums)
sums = 0

for i in range(num_len):
    sums += nums[i]

if not sums % 9 == 0:
    print("No")
else:
    print("Yes")
