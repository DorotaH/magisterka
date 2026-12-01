n = int(input())
max = 0
now = 0
arr = [False for i in range(0, 2 * n)]
h = input().split(" ")
for k in range(2 * n):
    if not arr[int(h[k])] == False:
        now -= 1
    else:
        arr[int(h[k])] = True
        now += 1
    if now > max:
        max = now
print(max)
