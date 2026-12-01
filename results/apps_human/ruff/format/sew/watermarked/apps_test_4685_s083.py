nums, K = sorted(list(map(int, input().split())), reverse=True), int(input())

print((nums[0] * (2**K)) + nums[1] + nums[2])
