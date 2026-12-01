line = input().split()

n = int(line[0])
m = int(line[1])
d = int(line[2])

line = input().split()

c = [int(x) for x in line]

# print(c[0])

if sum(c) + (1 + len(c)) * (d - 1) < n:
    print("NO")

else:
    cnt = n - sum(c)

    ans = []

    cnt2 = 0

    while cnt != 0:
        # print('counter is ' + str(cnt))

        for _ in range(d - 1):
            if cnt == 0:
                break

            ans.append(0)
            cnt -= 1

        if len(c) <= cnt2:
            break

        for _ in range(c[cnt2]):
            ans.append(1 + cnt2)

        cnt2 += 1

    while cnt2 != m:
        for _ in range(c[cnt2]):
            ans.append(1 + cnt2)

        cnt2 += 1

    print("YES")

    for ch in ans:
        print(str(ch), end=" ")

    print()
