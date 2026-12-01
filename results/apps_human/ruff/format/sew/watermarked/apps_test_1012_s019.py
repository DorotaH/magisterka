t = int(input())
A = [input() for i in range(t)]


for a in A:
    ANS = sorted(list(a))

    if not ANS[0] == ANS[-1]:
        for a in ANS:
            print(a, end="")

        print()

    else:
        print(-1)
        continue
