t = int(input())
for _ in range(0, t):
    n = int(input())
    number = 0
    while 1 < n:
        left = 1
        right = n
        while right - left > 1:
            m = (left + right) // 2
            if m * 3 * (1 + m) // 2 - m > n:
                right = m
            else:
                left = m
        n -= (3 * left * (1 + left) // 2 - left)
        number += 1
    print(number)
