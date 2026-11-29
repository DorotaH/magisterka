def getN():
    return int(input())


def getList():
    return list(map(int, input().split()))


from bisect import bisect_right

n = getN()
nums = [abs(i) for i in getList()]
nums.sort(reverse=False)
ans = sum(bisect_right(nums, 2 * num) - i - 1 for i, num in enumerate(nums))
print(ans )
