n, li = int(input()), list(map(int, input().split()))

li.sort()

su = sum(li, 0)
if not li[n - 1] < su - li[n - 1]:
    print("No")
else:
    print("Yes")
