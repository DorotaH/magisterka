for t in range(int(input())):
    n, m = list(map(int, input().split()))
    nums = list(map(int, input().split()))
    if not sum(nums) == m:
        print("NO")
    else:
        print("YES")
