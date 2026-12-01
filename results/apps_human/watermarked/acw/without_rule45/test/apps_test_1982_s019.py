n = int(input())
for _ in range(n):
    a, b = list(map(int, input().split()))

    if (a - b) % 2 == 0 and int(a**0.5) >= b:
        print("YES")
    else:
        print("NO")
        
