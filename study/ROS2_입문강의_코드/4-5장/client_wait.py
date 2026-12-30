import rclpy as rp
from turtlesim.srv import TeleportAbsolute

rp.init()
test_node = rp.create_node('client_test')

service_name = '/turtle1/teleport_absolute'
cli = test_node.create_client(TeleportAbsolute, service_name)

req = TeleportAbsolute.Request()
req.x = 9.0        # 9. 또는 float(9)도 된다. y, theta는 0.0 그대로

# 1초씩 기다려 본다. 서버가 아직 없으면 False → 메시지 출력 후 다시 기다림
while not cli.wait_for_service(timeout_sec=1.0):
    print('Waiting for service')

future = cli.call_async(req)
while not future.done():
    rp.spin_once(test_node)
print('done:', future.done(), future.result())

test_node.destroy_node()
rp.shutdown()
