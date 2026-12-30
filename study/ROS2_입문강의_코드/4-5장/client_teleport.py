import rclpy as rp
from turtlesim.srv import TeleportAbsolute

rp.init()
test_node = rp.create_node('client_test')

service_name = '/turtle1/teleport_absolute'
# (서비스 타입, 서비스 이름) → 클라이언트 객체
cli = test_node.create_client(TeleportAbsolute, service_name)

req = TeleportAbsolute.Request()   # 요청 메시지. --- 위쪽의 x, y, theta
req.x = 1.0
req.y = 1.0
req.theta = 3.14
print(req)

cli.wait_for_service()             # 서비스 서버가 보일 때까지 기다림 (.py에서는 꼭 필요)

future = cli.call_async(req)       # 요청을 보내고 바로 돌아옴. 결과는 future에
while not future.done():           # 응답이 올 때까지
    rp.spin_once(test_node)        # 한 번씩 돌면서 응답을 처리
    print(future.done(), future.result())

test_node.destroy_node()
rp.shutdown()
