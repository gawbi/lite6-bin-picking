import rclpy as rp
from turtlesim.msg import Pose

rp.init()                               # rclpy 시작 (한 프로그램에서 한 번만)
test_node = rp.create_node('sub_test')  # 'sub_test'라는 노드를 만든다


def callback(data):                     # 토픽이 들어올 때마다 실행되는 함수
    print('--->')
    print('/turtle1/pose :', data)      # 메시지 통째로
    print('X :', data.x)                # 필드 하나씩
    print('Y :', data.y)
    print('Theta :', data.theta)


# (데이터 타입, 토픽 이름, 콜백, QoS depth=10)
test_node.create_subscription(Pose, '/turtle1/pose', callback, 10)

rp.spin_once(test_node)   # 메시지 한 번만 처리하고 돌아온다

try:
    rp.spin(test_node)    # 계속 처리한다. Ctrl+C로 멈춤
except KeyboardInterrupt:
    pass

test_node.destroy_node()
rp.try_shutdown()         # Ctrl+C 뒤에도 에러 없이 종료
