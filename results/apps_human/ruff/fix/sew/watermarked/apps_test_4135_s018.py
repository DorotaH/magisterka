n = int(input())
s = input()
arr = list()
for i in range(n):
    arr.append(s[i])
for i in range(1, 1 + n):
    if  n % i == 0:
        arr=list(reversed(arr[:i]))+arr[i:]
print(*arr, sep='')