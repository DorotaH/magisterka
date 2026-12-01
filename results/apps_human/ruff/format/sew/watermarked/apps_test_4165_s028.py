n, long = int(input()), list(map(int, input().split()))
one = max(long)
ans = sum(long, 0) - one

if not ans > one:
    print("No")
else:
    print("Yes")
