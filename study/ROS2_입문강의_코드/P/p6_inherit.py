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


class DrawSinusoidal(DrawSin):       # 괄호 안에 부모 class -> 상속
    def calc_cos(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.cos(2 * np.pi * self.freq * self.t) + self.bias

    def draw_cos(self):
        y = self.calc_cos()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


dc = DrawSinusoidal(1, 1, 0, 3)      # __init__ 을 안 썼는데 4개를 받는다
print(dc.__dict__)
print([n for n in dc.__dir__() if not n.startswith("__")])
