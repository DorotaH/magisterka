string = input()
difference = [
    abs(int(string[i : i + 3]) - 753) for i in range(0, len(string) - 2)
]
print((min(difference)))
