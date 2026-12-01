N = input()
nums = []
length = len(N)
for i in range(1, 1 + length):
    value = int(N[-i])
    #     print(value)
    nums.append(value)
sumOfNums = sum(nums)
if sumOfNums % 9 == 0:
    print("Yes")
else:
    print("No")
