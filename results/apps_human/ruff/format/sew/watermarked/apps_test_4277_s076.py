ninzu, train, taxi = map(int, input().split())

train_fare = train * ninzu
minimum_fee = min(taxi, train_fare)

print(minimum_fee)
