(
    a,
    b,
    c,
) = map(int, input().split())
if not b * c >= a:
    print("No")
else:
    print("Yes")
