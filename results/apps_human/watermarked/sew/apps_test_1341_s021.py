data = input()
instruction = input()
position = 1
for instruct in instruction:
    if(instruct == data[position-1]):
        position = position + 1
print(position)

