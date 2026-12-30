import numpy as np
import matplotlib.pyplot as plt


class DrawSin:
    def __init__(self, amp, freq, bias, end_time):
        self.amp = amp
        self.freq = freq
        self.bias = bias
        self.end_time = end_time

    def calc_sin(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias

    def draw_sin(self):
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


class DrawSinusoidal(DrawSin):
    def calc_cos(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.cos(2 * np.pi * self.freq * self.t) + self.bias

    def draw_cos(self):
        y = self.calc_cos()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


class DrawSinusoidal2(DrawSinusoidal):
    def draw_sin(self):              # 부모에 있는 이름 그대로 -> overriding
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.title("sin graph")       # 여기부터 3줄이 추가된 꾸미기
        plt.ylabel("sin")
        plt.xlabel("time")
        plt.grid()
        plt.show()


print(DrawSinusoidal.draw_sin is DrawSin.draw_sin)    # True: 물려받은 그대로
print(DrawSinusoidal2.draw_sin is DrawSin.draw_sin)   # False: 덮어썼다

dc2 = DrawSinusoidal2(1, 1, 0, 3)
dc2.draw_sin()
