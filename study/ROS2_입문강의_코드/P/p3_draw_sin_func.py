import numpy as np
import matplotlib.pyplot as plt

# 설정을 바꿀 때마다 직접 다시 계산하는 방법 (f = 3, 3초까지)
t1 = np.arange(0, 3, 0.01)
y1 = np.sin(2 * np.pi * 3 * t1)
plt.figure(figsize=(12, 6))
plt.plot(t1, y1)
plt.grid()
plt.show()


# 함수로 만들어 두면 값만 바꿔서 부르면 된다
def draw_sin(t, A, f, b):
    y = A * np.sin(2 * np.pi * f * t) + b
    plt.figure(figsize=(12, 6))
    plt.plot(t, y)
    plt.grid()
    plt.show()


t = np.arange(0, 4, 0.01)
draw_sin(t, 1, 1, 0)    # 기본: 1초에 한 번
draw_sin(t, 1, 1, 2)    # bias 2: 2를 중심으로 1~3
draw_sin(t, 1, 10, 0)   # f 10: 1초에 10번
