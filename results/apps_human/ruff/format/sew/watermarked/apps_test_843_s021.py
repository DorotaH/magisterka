n = int(input())

a = input()  # string input
count = flag = 0


b = [int(r) for r in input().split()]

# b=input().split()

i = int()
for i in range(0, n, 1):
    if 0 == i:
        if a[i] == ">":
            count = count + b[i]
        else:
            count = count - b[i]

    elif a[count] == ">":
        count += b[count]
    else:
        count -= b[count]

    if count >= n or count < 0:
        flag = 1
        break

if not flag == 1:
    print("INFINITE")
else:
    print("FINITE")
