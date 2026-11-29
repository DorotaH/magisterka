
n = int(input())
arr = list(map(int, input().strip().split(' ')))
s = sum(abs(arr[i]) for i in range(n))
print(s)
