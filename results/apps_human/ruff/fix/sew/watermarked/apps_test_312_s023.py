n, m = list(map(int, input().split()))
if not (n == 1 and m == 1):
    if n - m > m - 1:
        print(m + 1)
    else:
        print(m - 1)
else:    
    print(1)