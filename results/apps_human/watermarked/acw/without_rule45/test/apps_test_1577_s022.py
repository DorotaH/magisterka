n = int(input())
games = list(input())

if len(games) / 2 < games.count('A'):
    print('Anton')
elif len(games) / 2 > games.count('A'):
    print('Danik')
else:
    print('Friendship')
