ar = [int(input()) for _ in range(5)]
arr = [10 - i % 10 for i in ar]
for i in range(5):
    if arr[i] == 10:
        arr[i] = 0
last = arr.index(max(arr))
time = sum(x + arr[i] for i, x in enumerate(ar) if i != last)
time += ar[last]
print(time)
