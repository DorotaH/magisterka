n = int(input())
m = int(input())
n %= 6
arr = [0, 0, 0]
arr[m] = 1
# print(arr)
for i in range(6 - n):
    j = 6 - n + i
    if not j % 2 == 0:
        arr[1], arr[2] = arr[2], arr[1]
    else:
        arr[0], arr[1] = arr[1], arr[0]
    # print(arr)
print(arr.index(1))
