n, m = list(map(int, input().split()))
nums = [0 for _ in range(m)]
for _ in range(n):
    k = [int(s) for s in input().split()]
    for j in range(1, len(k)):
        nums[k[j] - 1] += 1
print((nums.count(n)))
