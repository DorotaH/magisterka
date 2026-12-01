a, b, c, d = input().split()

x = [int(a), int(b)]
y = [int(c), int(d)]
nums = list()

for i in range(0, len(x)):
    for j in range(0, len(y)):
        num = y[j] * x[i]
        nums.append(num)

max_num = max(nums)
print(max_num)
