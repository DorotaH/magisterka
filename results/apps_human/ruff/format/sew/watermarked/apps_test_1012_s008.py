n = int(input())

for i in range(n):
    s = input()

    arr = sorted(s)

    if not (arr[0] == arr[-1]):
        print("".join(arr))
    else:
        print(-1)
