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
    def draw_sin(self):
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.title("sin graph")
        plt.ylabel("sin")
        plt.xlabel("time")
        plt.grid()
        plt.show()


# 실수한 버전: __init__ 을 새로 쓰면서 super() 를 안 부름
class NoSuper(DrawSinusoidal2):
    def __init__(self, amp, freq, bias, end_time, ts):
        self.ts = ts


bad = NoSuper(1, 1, 0, 3, 0.01)
print(bad.__dict__)
try:
    bad.draw_sin()
except AttributeError as e:
    print(e)


# 맞는 버전
class DrawSinusoidal3(DrawSinusoidal2):
    def __init__(self, amp, freq, bias, end_time, ts):
        super().__init__(amp, freq, bias, end_time)   # 부모의 __init__ 을 그대로 실행
        self.ts = ts                                  # 그 다음에 내 것 추가

    def calc_sin(self):                               # 0.01 대신 self.ts
        self.t = np.arange(0, self.end_time, self.ts)
        return self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias


ds3 = DrawSinusoidal3(1, 1, 0, 3, 0.01)
print(ds3.__dict__)
ds3.draw_sin()
print(len(ds3.t))

ds3 = DrawSinusoidal3(1, 1, 0, 3, 0.1)
ds3.draw_sin()      # 점이 성기게 찍혀서 꺾인 선이 보인다
print(len(ds3.t))
