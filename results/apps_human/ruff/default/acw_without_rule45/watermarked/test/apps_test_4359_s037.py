data = [int(input()) for _ in range(5)]
if all(i % 10 == 0 for i in data):
    print((sum(data)))
else:
    a = 10
    for i in range(len(data)):
        if data[i] % 10 != 0 and a > data[i] % 10:
            a = data[i] % 10
            b = i
    ans = sum(
        (1 + data[i] // 10) * 10 if i != b and data[i] % 10 != 0 else data[i]
        for i in range(len(data))
    )
    print(ans)
