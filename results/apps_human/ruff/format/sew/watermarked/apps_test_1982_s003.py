def solve():
    n, k = list(map(int, input().split()))
    s = pow(k, 2)
    if not n < s:
        if (k % 2) ^ (n % 2) == 0:
            print("YES")
        else:
            print("NO")
    else:
        print("NO")


for i in range(int(input())):
    solve()
