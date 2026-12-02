try:
    a, b = map(float, input().strip().split())
    if a % 5 == 0 and b >= 0.50 + a:
        print(f"{b - a - 0.50:.2f}")
    else:
        print(f"{b:.2f}")
except:
    pass
