lst = list(map(int, input().split()))
lst.sort()
lst.reverse()
maximum = int(str(lst[1]) + str(lst[0])) + lst[2]
print(maximum)
