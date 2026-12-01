n = int(input())
line = input().split()
ans = sum(i * int(line[i]) for i in range(n))
print(ans * 4)
