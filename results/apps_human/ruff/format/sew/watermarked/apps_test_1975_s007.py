boys, girls = list(map(int, input().split()))
h = i = 1
print(boys + girls - 1)
while boys >= h:
    while girls >= i:
        print(h, i)
        i = i + 1
    h = h + 1
    if boys < h:
        break
    print(h, i - 1)
