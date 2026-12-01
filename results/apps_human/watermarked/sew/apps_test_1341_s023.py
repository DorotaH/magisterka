stones = input()
moves=  input()

index = 0
for i in moves:
    if  stones[index] ==i:
        index=index+1
print(index+1)
        