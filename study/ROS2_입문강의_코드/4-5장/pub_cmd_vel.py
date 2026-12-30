import time
import rclpy as rp
from geometry_msgs.msg import Twist

rp.init()
test_node = rp.create_node('pub_test')

msg = Twist()            # Twist 인스턴스. 처음엔 모든 값이 0.0
print(msg)
msg.linear.x = 2.0       # 앞으로 2.0
msg.angular.z = 2.0      # 반시계로 2.0 rad/s 회전
print(msg)

# (데이터 타입, 토픽 이름, QoS depth=10)
pub = test_node.create_publisher(Twist, '/turtle1/cmd_vel', 10)

# .py에서만 필요: turtlesim과 연결되기 전에 보내면 메시지가 사라진다
while pub.get_subscription_count() == 0:
    time.sleep(0.1)

pub.publish(msg)         # 한 번 발행 → 거북이가 1초 정도 움직임

cnt = 0


def timer_callback():    # 타이머 주기마다 실행되는 함수
    global cnt
    cnt += 1
    print(cnt)
    pub.publish(msg)
    if cnt > 3:          # 4번 발행하고 멈춤
        raise Exception('Publisher Stop')


timer_period = 1.0       # 초 단위. 영상은 처음 0.1(100ms), 나중에 1.0
timer = test_node.create_timer(timer_period, timer_callback)

try:
    rp.spin(test_node)
except Exception as e:
    print('멈춤:', e)

test_node.destroy_node() # 노드 정리
rp.shutdown()
