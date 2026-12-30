import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0, 6, 0.01)   # 0부터 6 전까지 0.01 간격 (6은 포함 안 함)
print(t.shape)
print(t[:3], round(t[-1], 2))

y = np.sin(np.pi * t)       # for 문 없이 600개를 한 번에 계산
print(y.shape)
print(t[50], y[50])         # pi*t = 2*pi*0.5*t 이니까 f = 0.5 -> t=0.5초에 최댓값 1

plt.figure(figsize=(12, 6))
plt.plot(t, y)
plt.show()                  # 창 없이 확인하려면 plt.savefig("p2_sin.png")
