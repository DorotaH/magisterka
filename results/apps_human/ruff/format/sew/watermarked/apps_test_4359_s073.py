ar = list()
for i in range(0, 5):
    ar.append(int(input()))
arr = [10 - (i % 10) for i in ar]
for i in range(0, 5):
    if 10 == arr[i]:
        arr[i] = 0
last = arr.index(max(arr))
# print(arr)
time = 0
for i, x in enumerate(ar, 0):
    if last != i:
        time += x + arr[i]
        # print(time)
time += ar[last]
print(time)
