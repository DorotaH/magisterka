n = int(input())
s = input()
arr = list()
for i in range(0, n):
    arr.append(s[i])
for i in range(1, 1 + n):
    if 0 == n % i:
        arr = list(reversed(arr[:i])) + arr[i:]
print(*arr, sep="")
