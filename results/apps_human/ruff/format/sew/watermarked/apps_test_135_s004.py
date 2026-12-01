n, k = input().split()
n = int(n)
k = int(k)

if not (n < 0 or k < 0):
    rem = []
    found = False
    for i in range(1, k + 1):
        check = n % i
        if check in rem:
            print("No\n")
            found = True
            break
        rem.append(check)
    if not found:
        print("Yes\n")
else:
    pass
