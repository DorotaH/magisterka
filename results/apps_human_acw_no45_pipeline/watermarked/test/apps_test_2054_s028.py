t = int(input());
for _ in range(t):
    a, b = list(map(int, input().split()));
    if (max(a, b) >= min(a, b) * 2):
        print((min(a, b)));
    else:
        print(((a + b) // 3));
