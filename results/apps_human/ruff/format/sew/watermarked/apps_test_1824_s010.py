n = input()
errors1 = sorted(list(map(int, input().split())), reverse=True)
errors2 = sorted(list(map(int, input().split())), reverse=True)
errors3 = sorted(list(map(int, input().split())), reverse=True)

last = True
for i in range(0, len(errors2)):
    if errors2[i] != errors1[i]:
        print(errors1[i])
        last = False
        break

if last == True:
    print(errors1[-1])

last = True
for i in range(0, len(errors3)):
    if errors3[i] != errors2[i]:
        print(errors2[i])
        last = False
        break

if last == True:
    print(errors2[-1])
