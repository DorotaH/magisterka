string = input()
difference = [
    abs(int(string[i : i + 3]) - 753) for i in range(len(string) - 2)
]
print(min(difference))
