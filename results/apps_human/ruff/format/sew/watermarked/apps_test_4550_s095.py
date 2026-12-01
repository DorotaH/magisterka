str_line = input().split(" ")
num_line = [int(n) for n in str_line]
num_line.sort()
# print(num_line)

if not (num_line[2] == num_line[1] + num_line[0]):
    print("No")
else:
    print("Yes")
