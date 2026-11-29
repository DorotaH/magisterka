import numpy as np

A, B, H, M = map(int, input().split())
pi = np.pi
h_angle = (H + M / 60) * 2 * pi / 12
m_angle = 2 * M * pi / 60
h_x = np.cos(h_angle) * A
h_y = np.sin(h_angle) * A
m_x = B * np.cos(m_angle)
m_y = B * np.sin(m_angle)
print(np.sqrt((h_y - m_y) ** 2 + (h_x - m_x) ** 2))
