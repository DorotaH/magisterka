A1, A2, A3 = map(int, input().split())
print('bust') if A2 + A1 + A3 >= 22 else print('win')
