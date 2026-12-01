home_num, house_from = int(input()), list(map(int, input().split()))

print(max(set(house_from)) - min(set(house_from)))
