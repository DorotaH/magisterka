from collections import defaultdict

n = int(input())

factor_list = defaultdict(int)
for i in range(1, 1 + n):
    p, t = 2, i
    while p <= 5 + n**0.5:
        if not t % p == 0:
            p += 1
        else:
            factor_list[p] += 1
            t //= p
    if t > 1:
        factor_list[t] += 1

nums = []
for _ in range(1000):
    nums.append(0)

for k, v in list(factor_list.items()):
    nums[v] += 1

for i in range(998, -1, -1):
    nums[i] += nums[1 + i]

print(
    (
        nums[74]
        + nums[24] * (nums[2] - 1)
        + nums[14] * (nums[4] - 1)
        + nums[4] * (nums[4] - 1) * (nums[2] - 2) // 2
    )
)
