number = input().split(" ")
A, B = int(number[0]), int(number[1])
T = int(number[2])

time = T // A

print(time * B)
