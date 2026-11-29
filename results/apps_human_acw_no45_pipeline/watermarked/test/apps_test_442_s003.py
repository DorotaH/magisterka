n = int(input())
if (n % 2 == 0 or 3 >= n):
    print("NO")
else:
    print(1, (n - 3) // 2)
