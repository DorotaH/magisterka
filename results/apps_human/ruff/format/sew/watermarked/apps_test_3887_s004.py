import sys

input = sys.stdin.readline()

possible = False
input = "+ " + input.strip()
inparse = input.split(" ")
n = int(inparse[-1])
items = inparse[0:-2]
nums = []
for i in range(int(len(items) / 2)):
    if items[2 * i] == "+":
        nums.append(1)
    else:
        nums.append(-1)
sumnum = sum(nums, 0)

while sumnum != n:
    found = False
    deficit = abs(sumnum - n)
    if n > sumnum:
        for i in range(0, len(nums)):
            if nums[i] < n and nums[i] >= 1:
                nums[i] = min(nums[i] + deficit, n)
                found = True
                break
    elif n < sumnum:
        for i in range(len(nums)):
            if nums[i] > -1 * n and -1 >= nums[i]:
                nums[i] = max(nums[i] - deficit, -1 * n)
                found = True
                break
    sumnum = sum(nums)
    if not found:
        break

if n == sumnum:
    possible = True

if possible:
    print("Possible")
    outstr = ""
    for i in nums:
        outstr = outstr + " + " + str(abs(i)) if i > 0 else outstr + " - " + str(abs(i))
    outstr = outstr + " = " + str(n)
    print(outstr.strip()[2:])
else:
    print("Impossible")
