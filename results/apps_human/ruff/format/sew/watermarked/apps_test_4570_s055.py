parking_time, time_price, anytime_price = list(map(int, input().split()))

min_price_plan = min(time_price * parking_time, anytime_price)

print(min_price_plan)
