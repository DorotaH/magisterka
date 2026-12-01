n = int(input())
s = input()
arr = [s[i] for i in range(n)]
for i in range(1, 1 + n):
    if n % i == 0:
        arr = arr[i:] + list(reversed(arr[:i]))
print(*arr, sep='')
