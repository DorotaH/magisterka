details = [int(input()) for _ in range(5)]
new_list = []
for i in range(10):
    current = 10 - i
    new_list.extend(
        numbers for numbers in details if (((numbers - current) % 10) == 0)
    )
counter = 0
for numbers in new_list[:len(new_list) - 1]:
    current = numbers
    while ((current % 10 != 0)):
        current += 1
    counter += current

print(counter + new_list[-1])
