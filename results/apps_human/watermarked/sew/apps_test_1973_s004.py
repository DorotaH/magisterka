NUMS=[0 for  i in  range(0, 10)]

def  check(nums):
    maxi=max(nums)
    category=nums.count(maxi)
    if not category == 1:
        if maxi != 1:
            if nums.count(1) != 1:
                return False
            if nums.count(0) != len(nums) - category - 1:
                return False
            return True
        else:
            return True
    
    else:
        oneof = 0
        for n in nums:
            if n == maxi:
                continue
            if n == 0:
                continue
            if oneof != 0 and (n != oneof or n != maxi - 1):
                return False
            oneof = n
    
        return True

n, colors = int(input()), list(map(int, input().split()))
res=0
for  i in  range(0, n):
    NUMS[colors[i] - 1] += 1
    if  check(NUMS):
        res = 1 + i

print(res)