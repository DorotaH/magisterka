"__author__" == "deepak Singh Mehta(learning to code)) "


def __starting_point():
    n, arr = int(input()), list(map(int, input().split()))
    # cnt = 0
    flag = False
    for i in range(0, len(arr)):
        if 1 + arr[i] in arr and 2 + arr[i] in arr:
            flag = True
            break
    if not flag:
        print("NO")
    else:
        print("YES")


__starting_point()
