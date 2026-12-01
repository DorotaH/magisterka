import numpy as np

A, B, H, M = map(int, input().split())
pi = np.pi
h_angle, m_angle = (H + M / 60) * 2 * pi / 12, M * 2 * pi / 60
h_x, h_y = A * np.cos(h_angle), A * np.sin(h_angle)
m_x, m_y = B * np.cos(m_angle), B * np.sin(m_angle)
print(np.sqrt((h_x - m_x) ** 2 + (h_y - m_y) ** 2))
