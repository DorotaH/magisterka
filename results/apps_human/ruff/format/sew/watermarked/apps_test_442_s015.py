r = int(input())

if r < 5 or 0 == r % 2:
    print("NO")
    return

print(1, (r - 3) // 2)
