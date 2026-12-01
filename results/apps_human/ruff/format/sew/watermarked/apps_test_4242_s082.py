a, b, k = list(map(int, input().split()))
c = list()

for i in range(1, b + 1):
    if not (a % i == 0 and b % i == 0):
        pass
    else:
        c.append(i)

# for i in range(1, b + 1):
#     if b % i == 0:
#         c.append(i)
#     else:
#         pass

print((c[-k]))
