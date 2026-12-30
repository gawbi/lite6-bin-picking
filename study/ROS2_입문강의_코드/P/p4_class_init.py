class DrawSin:
    def __init__(self, amp, freq, bias, end_time):
        self.amp = amp
        self.freq = freq
        self.bias = bias
        self.end_time = end_time


tmp = DrawSin(1, 1, 0, 3)    # instantiation (객체화). 이때 self 는 tmp
print(tmp.__dict__)
print(tmp.freq)

ttt = DrawSin(2, 5, 1, 10)   # 같은 class 로 하나 더. 이때 self 는 ttt
print(ttt.__dict__)

tmp.end_time = 5.            # 5. 은 5.0
print(tmp.__dict__)
print(ttt.__dict__)          # ttt 는 그대로
