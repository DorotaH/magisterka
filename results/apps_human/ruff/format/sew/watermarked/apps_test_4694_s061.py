total_house, house_coordinate = int(input()), sorted(list(map(int, input().split())))
print(house_coordinate[total_house - 1] - house_coordinate[0])
