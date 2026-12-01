num = input().split()
hei = int(num[0])
wei = int(num[1])

photo = []

for _ in range(hei):
    temp = input()
    temp = list(temp)
    photo.extend((temp, temp))
for i in range(hei * 2):
    for j in range(wei):
        print(photo[i][j], end="")
    print("\n", end="")
