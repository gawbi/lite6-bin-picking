import rclpy as rp
from turtlesim.msg import Pose

rp.init()
test_node = rp.create_node('sub_test')

cnt = 0   # 함수 밖에 둔 변수. 콜백이 끝나도 값이 남는다


def callback(data):
    global cnt              # 밖의 cnt를 함수 안에서 바꾸려면 global
    cnt += 1
    print(f'> cnt: {cnt}  X: {data.x:.2f}  Y: {data.y:.2f}')
    if cnt >= 3:            # 3번 받았으면
        raise Exception('Subscription Stop')  # 예외를 일으켜 spin을 빠져나간다


test_node.create_subscription(Pose, '/turtle1/pose', callback, 10)

try:
    rp.spin(test_node)      # spin_once 대신 spin. 3번 받고 스스로 멈춘다
except Exception as e:
    print('멈춤:', e)

test_node.destroy_node()
rp.shutdown()
