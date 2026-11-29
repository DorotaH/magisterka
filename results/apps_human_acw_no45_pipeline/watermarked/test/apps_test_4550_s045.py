arr = list(map(int, input().split()))
arr.sort()

if arr[1] + arr[0] == arr[2]:
    print("Yes")
else:
    print("No")
