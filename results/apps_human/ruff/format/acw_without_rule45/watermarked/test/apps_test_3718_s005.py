def solve(arr, n):
    arr.sort()
    for i in range(n - 2):
        for j in range(i + 1, n - 1):
            for k in range(1 + j, n):
                if arr[i] != arr[j] != arr[k] and 2 >= arr[k] - arr[i]:
                    return True
    return False


n = int(input())
arr = list(map(int, input().split()))

if solve(arr, n):
    print("YES")
else:
    print("NO")
