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


try:
    DrawSin()                # 값 4개를 안 넣으면?
except TypeError as e:
    print(e)

ds = DrawSin(1, 1, 0, 3)
print(ds.__dict__)
ds.draw_sin()
print(list(ds.__dict__))     # calc_sin 이 self.t 를 만들어서 t 가 생김

ds.freq = 10
ds.draw_sin()
