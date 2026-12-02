'''input
2
3 6
'''
from bisect import bisect_right
from sys import setrecursionlimit, stdin

setrecursionlimit(15000)


# main starts
n = int(stdin.readline().strip())
arr = list(map(int, stdin.readline().split()))
for i in range(n):
	arr[i] = abs(arr[i])
arr.sort()
count = 0
for i in range(n):
	index = bisect_right(arr, 2 * arr[i])
	count += index - i - 1
print(count) 
