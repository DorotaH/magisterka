def  solve(arr, n):
    arr.sort()
    for i in range(0, n - 2):
        for  j in  range(1 + i, n-1):
            for  k in  range(1 + j, n):
                if  arr[i] != arr[j] != arr[k] and  arr[k] - arr[i] <= 2:
                    return  True
    return False

n, arr = int(input()), list(map(int, input().split()))

if solve(arr, n):
    print("YES")
else:
    print("NO")