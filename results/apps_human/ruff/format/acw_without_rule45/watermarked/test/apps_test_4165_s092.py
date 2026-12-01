# N
N = int(input())
my_list = list(map(int, (input().split(maxsplit=N))))

sorted_list = sorted(my_list, reverse=True)

num = sum(sorted_list[i] for i in range(1, len(my_list)))
answer = "Yes" if sorted_list[0] < num else "No"
print(answer)
