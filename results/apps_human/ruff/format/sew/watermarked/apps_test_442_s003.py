n = int(input())
if not (n % 2 == 0 or n <= 3):
    print(1, (n - 3) // 2)
else:
    print("NO")
