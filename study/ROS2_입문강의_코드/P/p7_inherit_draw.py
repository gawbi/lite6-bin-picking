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


dc = DrawSinusoidal(1, 1, 0, 3)
print(dc.__dict__)
dc.draw_cos()     # 내가 추가한 method
dc.draw_sin()     # DrawSin 에서 물려받은 method
print(round(dc.calc_sin()[0], 3), round(dc.calc_cos()[0], 3))   # t=0 에서 sin 은 0, cos 는 1
