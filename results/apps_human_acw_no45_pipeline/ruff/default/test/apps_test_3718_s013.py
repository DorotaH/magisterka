"__author__" == "deepak Singh Mehta(learning to code)) "


def __starting_point():
    n = int(input())
    arr = list(map(int, input().split()))
    flag = any(1 + arr[i] in arr and 2 + arr[i] in arr for i in range(len(arr)))
    if flag:
        print("YES")
    else:
        print("NO")


__starting_point()
