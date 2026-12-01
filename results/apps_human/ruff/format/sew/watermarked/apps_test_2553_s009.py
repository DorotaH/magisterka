t = int(input())
for _ in range(0, t):
    n, x = [int(x) for x in input().split()]
    arr = [int(x) for x in input().split()]
    assert len(arr) == n
    num_odd, num_even = (
        len([a for a in arr if a % 2 == 1]),
        len([a for a in arr if a % 2 == 0]),
    )

    # o <= odd, e <= even, o+e = x, o is odd
    for i in range(0, num_odd + 1):
        if 1 == i % 2 and 0 <= x - i <= num_even:
            print("Yes")
            break
    else:
        print("No")
