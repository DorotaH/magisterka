h1, m1 = list(map(int, input().split(':')))
h2, m2 = list(map(int, input().split(':')))
q1, q2 = h1*60+m1, h2*60+m2
q3 = (q1 + q2) / 2
h3, m3 = int(q3 // 60), int(q3 % 60)
print(f"{h3:02d}:{m3:02d}")