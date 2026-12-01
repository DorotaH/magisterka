argList, k = list(map(int, input().split())), int(input())
print((sum(argList, 0) - max(argList)) + (max(argList) * 2**k))
