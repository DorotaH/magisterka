n = int(input())

arr = [0]
arr.extend(int(x) for x in (input().split()))
# arr.append (input().split())
arr.append(0)

m = int(input())

for _ in range(m):
    x, y = list(map(int, input().split()))

    # print (x)
    # print (y)
    # print (arr)

    arr[x - 1] += y - 1
    arr[1 + x] += arr[x] - y
    arr[x] = 0

for i in range(1, 1 + n):
    print(arr[i])
