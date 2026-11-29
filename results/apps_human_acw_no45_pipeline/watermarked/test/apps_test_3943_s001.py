a, b = [int(i) for i in input().split()]
if (a == 0):
    print(-b**2)
    print('x' * b)
elif (b == 0):
    print(a**2)
    print(a * 'o')
elif (b == 1):
    print(a**2 - 1)
    print('x' + a * 'o')
else:
    ans = -float('inf')
    gr_no = None
    for i in range(2, min(2 + a, 1 + b)):
        v1 = (2 + a - i)**2 + i - 2
        quo = b // i
        rem = b % i
        v2 = rem * ((1 + quo)**2) + ((quo**2)) * (i - rem)
        if (v1 - v2 > ans):
            gr_no = i
            ans = v1 - v2
    quo = b // gr_no
    rem = b % gr_no
    if (rem > 0):
        s = 'x' * (1 + quo) + 'o' * (2 + a - gr_no)
        rem -= 1
    else:
        s = 'x' * (quo) + 'o' * (2 + a - gr_no)
    gr_no -= 1
    s1 = 'x' * (1 + quo) + 'o'
    s2 = 'x' * quo + 'o'
    for _ in range(rem):
        s += s1
    for _ in range(gr_no - rem - 1):
        s += s2
    s += 'x' * (quo)
    print(ans)
    print(s)


