numbers = input().split(" ")
if not (int(numbers[0]) * int(numbers[1])) % 2 == 0:
    print("Odd")
else:
    print("Even")
