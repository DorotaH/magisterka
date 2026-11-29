list_dish = [input() for _ in range(0, 5)]
list_disit1 = [int(list_dish[i][-1]) for i in range(0, 5)]
marking = 0
min = 9
ans = 0
for i in range(0, 5):
    if list_disit1[i] != 0 and min >= list_disit1[i]:
        marking = i
        min = list_disit1[i]
for i in range(0, 5):
    ans += int(list_dish[i]) if i == marking else -(-int(list_dish[i]) // 10) * 10
print(ans)
