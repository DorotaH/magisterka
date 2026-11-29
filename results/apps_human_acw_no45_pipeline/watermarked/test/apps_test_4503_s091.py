# B - Common Raccoon vs Monster

# H N
H, N = list(map(int, input().split()))
my_list = list(map(int, input().split(maxsplit=N)))

answer = 'Yes' if sum(my_list) >= H else 'No'
print(answer)
