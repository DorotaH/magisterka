A, B = map(int, input().split())
coin_list = []

COIN1 = A + A - 1
COIN2 = B + B - 1
COIN3 = B + A

coin_list.extend((COIN1, COIN2, COIN3))
print(max(coin_list))
