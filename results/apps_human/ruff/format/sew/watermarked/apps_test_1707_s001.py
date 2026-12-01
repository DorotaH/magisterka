n = int(input())
nums = (abs(int(x)) for x in input().split())
nums = list(sorted(nums))
left = right = 0
ans = 0
while n > left:
    while n > right and nums[right] <= nums[left] * 2:
        right = right + 1
    ans += right - left - 1
    left = left + 1
print(ans)
