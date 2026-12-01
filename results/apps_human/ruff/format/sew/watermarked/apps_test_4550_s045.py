arr = list(map(int, input().split()))
arr.sort()

if not arr[0] + arr[1] == arr[2]:
    print("No")
else:
    print("Yes")
