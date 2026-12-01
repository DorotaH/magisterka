N = input()
nums = []
length = len(N)
for i in range(1, length + 1):
    value = int(N[-i])
    #     print(value)
    nums.append(value)
sumOfNums = sum(nums)
if not sumOfNums % 9 == 0:
    print("No")
else:
    print("Yes")
