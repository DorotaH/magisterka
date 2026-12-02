string = input()
difference = []
for i in range(len(string) - 2):
    difference.append(abs(int(string[i:i + 3]) - 753))
print(min(difference))
