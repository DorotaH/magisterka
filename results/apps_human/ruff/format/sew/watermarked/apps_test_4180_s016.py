m = int(input())

if 1_000 < m:
    if 0 == m % 1000:
        print(0)
    else:
        mai = m // 1_000
        ryo = 1000 * (mai + 1)
        print(ryo - m)

else:
    print(1000 - m)
