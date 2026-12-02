# B - Common Raccoon vs Monster

# H N
H, N = list(map(int, input().split()))
my_list = list(map(int, input().split(maxsplit=N)))

if sum(my_list) >= H:
    answer = 'Yes'
else:
    answer = 'No'

print(answer)
