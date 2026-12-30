#!/usr/bin/env python3
"""카메라 영상에서 Zivid 보드(ArUco 마커 + 체커보드)를 찾아 카메라 -> 보드 거리를 실시간으로 보여준다.

마커: 거리를 두 방법으로 재서 나란히 보여준다.
  PnP  : 마커 네 꼭짓점의 픽셀 위치 + 실제 크기(MARKER_MM) + K -> 마커의 위치와 자세
  depth: 마커 안쪽 depth 중앙값 + K -> 마커 중심의 3D 점 (deproject 함수)
  두 값이 몇 mm 안에서 맞으면 K, depth, 마커 크기가 모두 맞다는 뜻이다.
체커보드: 안쪽 코너 20개(칸 20mm)로 보드 자세를 구한다. 마커보다 정확하고 크기 가정이 없다.
  hand-eye 때 로봇으로 찍을 바깥 코너 0, 3, 16, 19번의 카메라 좌표를 터미널에 찍는다.
  코너 20개가 모두 보여야 검출된다 (케이블이나 로봇이 가리면 실패).

먼저 카메라 노드를 align_depth.enable:=true로 띄운다.
    source ~/lite6_project/env.sh
    python3 ~/lite6_project/tools/board_distance.py      # 창에서 q로 종료
"""
import time

import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import CameraInfo, Image

NS = '/camera/camera'
DICT = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_1000)  # 12/01 사진에서 ID 239로 검출됨
MARKER_MM = 30.0  # depth로 잰 값은 29~30mm. 자로 검은 사각형 한 변을 재서 고칠 것
# SOLVEPNP_IPPE_SQUARE가 요구하는 꼭짓점 순서: 왼쪽 위, 오른쪽 위, 오른쪽 아래, 왼쪽 아래 (x 오른쪽, y 위쪽)
MARKER_OBJ = np.array([[-1, 1, 0], [1, 1, 0], [1, -1, 0], [-1, -1, 0]], np.float32) * MARKER_MM / 2

BOARD = (4, 5)  # 5x6칸 보드의 안쪽 코너 (가로 4, 세로 5). 칸 수가 아니라 교차점 수
SQUARE_MM = 20.0
# findChessboardCornersSB가 돌려주는 순서(가로 4개씩 한 줄)와 같은 순서의 보드 좌표 (mm)
BOARD_OBJ = np.array([[i, j, 0] for j in range(BOARD[1]) for i in range(BOARD[0])], np.float32) * SQUARE_MM
BOARD_FLAGS = cv2.CALIB_CB_EXHAUSTIVE | cv2.CALIB_CB_ACCURACY  # 1280x720에서 약 40ms
HAND_EYE_IDS = (0, 3, 16, 19)  # 바깥 네 모서리 코너. hand-eye 때 로봇 끝단으로 찍을 후보


def deproject(u, v, z_mm, K):
    """픽셀 (u, v)와 그 픽셀의 depth z(mm)를 카메라 좌표계 3D 점 np.array([x, y, z]) (mm)로 바꾼다.

    K = [[fx, 0, cx], [0, fy, cy], [0, 0, 1]]
    카메라 좌표계: x 오른쪽, y 아래, z 카메라가 보는 방향 (공부계획 152번 줄 질문의 식)
    """
    fx, fy, cx, cy = K[0, 0], K[1, 1], K[0, 2], K[1, 2]
    return np.array([(u - cx) * z_mm / fx, (v - cy) * z_mm / fy, z_mm])


def self_check():
    K = np.array([[600.0, 0, 640], [0, 600.0, 360], [0, 0, 1]])
    assert np.allclose(deproject(640, 360, 500, K), [0, 0, 500]), '주점 (cx, cy)는 광축 위에 있어야 한다'
    assert np.allclose(deproject(1240, 360, 1000, K), [1000, 0, 1000]), 'fx 픽셀 오른쪽 = 45도 오른쪽'
    assert np.allclose(deproject(640, 60, 600, K), [0, -300, 600]), '이미지 위쪽은 y가 음수'


def depth_center(depth, corners, K):
    """마커 안쪽 depth 중앙값으로 마커 중심의 3D 점(mm). depth가 없으면 None."""
    mask = np.zeros(depth.shape, np.uint8)
    cv2.fillConvexPoly(mask, corners.astype(np.int32), 1)
    z = depth[(mask == 1) & (depth > 0)]
    if z.size == 0:
        return None
    u, v = corners.mean(axis=0)
    return deproject(u, v, float(np.median(z)), K)


def corner_depth_point(depth, u, v, K, r=2):
    """(u, v) 둘레 5x5 픽셀의 depth 중앙값으로 3D 점(mm). depth가 없으면 None."""
    win = depth[int(round(v)) - r:int(round(v)) + r + 1, int(round(u)) - r:int(round(u)) + r + 1]
    z = win[win > 0]
    return deproject(u, v, float(np.median(z)), K) if z.size else None


def measure_board(color, gray, depth, K, D, use_depth, marker_center):
    """체커보드 코너 20개로 보드 자세를 구해 코너와 축을 그리고 측정 결과 문자열을 돌려준다."""
    found, pts = cv2.findChessboardCornersSB(gray, BOARD, BOARD_FLAGS)
    if not found:
        text = 'BOARD not found (all 20 inner corners must be visible)'
        cv2.putText(color, text, (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        return [text]
    pts = pts.reshape(-1, 2)
    # 직사각형 보드는 180도 뒤집힌 순서로 잡힐 수 있다. 0번 = 마커에서 먼 끝으로 고정
    if marker_center is not None and \
            np.linalg.norm(pts[0] - marker_center) < np.linalg.norm(pts[-1] - marker_center):
        pts = pts[::-1].copy()
    _, rvec, tvec = cv2.solvePnP(BOARD_OBJ, pts, K, D)
    proj, _ = cv2.projectPoints(BOARD_OBJ, rvec, tvec, K, D)
    err = np.linalg.norm(proj.reshape(-1, 2) - pts, axis=1).mean()
    if err > 1.0:  # 정상 검출은 0.1px 이하. 케이블 등이 코너를 가리면 엉뚱한 격자를 잡아 수 px가 된다
        text = f'BOARD unreliable (reproj {err:.1f}px): clear the cable/robot off the board'
        cv2.putText(color, text, (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        return [text]
    P = (cv2.Rodrigues(rvec)[0] @ BOARD_OBJ.T).T + tvec.ravel()  # 코너 20개의 카메라 좌표 (mm)

    cv2.drawChessboardCorners(color, BOARD, pts.reshape(-1, 1, 2), True)
    cv2.drawFrameAxes(color, K, D, rvec, tvec, 2 * SQUARE_MM)
    for k in HAND_EYE_IDS:
        cv2.putText(color, str(k), (int(pts[k][0]) + 6, int(pts[k][1]) - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    text = f'BOARD reproj {err:.2f}px  center {np.linalg.norm(P.mean(axis=0)):.1f}mm'
    if marker_center is None:
        text += '  (no marker: corner order may flip)'
    if use_depth:
        dz = [pd[2] - p[2] for (u, v), p in zip(pts, P)
              if (pd := corner_depth_point(depth, u, v, K)) is not None]
        if dz:
            text += f'  depth-PnP z {np.mean(dz):+.1f}mm'
    cv2.putText(color, text, (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    xyz = '  '.join(f'#{k} ({P[k][0]:.0f}, {P[k][1]:.0f}, {P[k][2]:.0f})' for k in HAND_EYE_IDS)
    return [text, f'  모서리 코너 카메라 좌표(mm): {xyz}']


def measure(color, depth, K, D, use_depth):
    """color 위에 마커, 체커보드, 축을 그리고 측정 결과 문자열 목록을 돌려준다."""
    gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)
    # shortcut: OpenCV 4.6 API. 4.7 이상으로 올리면 cv2.aruco.ArucoDetector로 바꿀 것
    corners, ids, _ = cv2.aruco.detectMarkers(gray, DICT)
    lines, marker_center = [], None
    if ids is not None:
        cv2.aruco.drawDetectedMarkers(color, corners, ids)
        marker_center = corners[0].reshape(4, 2).mean(axis=0)
    for c, marker_id in zip(corners, ids.ravel() if ids is not None else []):
        c = c.reshape(4, 2)
        ok, rvec, tvec = cv2.solvePnP(MARKER_OBJ, c, K, D, flags=cv2.SOLVEPNP_IPPE_SQUARE)
        if not ok:
            continue
        cv2.drawFrameAxes(color, K, D, rvec, tvec, MARKER_MM)
        t = tvec.ravel()
        text = f'ID {marker_id}  PnP {np.linalg.norm(t):.1f}mm (x {t[0]:.0f} y {t[1]:.0f} z {t[2]:.0f})'
        p = depth_center(depth, c, K) if use_depth else None
        if p is not None:
            text += f'  depth {np.linalg.norm(p):.1f}mm  diff {np.linalg.norm(p) - np.linalg.norm(t):+.1f}'
        lines.append(text)
        org = (int(c[:, 0].min()), max(20, int(c[:, 1].min()) - 10))
        cv2.putText(color, text, org, cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 0), 2)
    return lines + measure_board(color, gray, depth, K, D, use_depth, marker_center)


def main():
    try:
        self_check()
        use_depth = True
    except NotImplementedError:
        use_depth = False
        print('deproject()가 아직 비어 있어서 PnP 거리만 보여줍니다.')

    rclpy.init()
    node = rclpy.create_node('board_distance')
    bridge = CvBridge()
    latest = {}
    for key, typ, topic in [('color', Image, f'{NS}/color/image_raw'),
                            ('depth', Image, f'{NS}/aligned_depth_to_color/image_raw'),
                            ('info', CameraInfo, f'{NS}/color/camera_info')]:
        node.create_subscription(typ, topic, lambda m, k=key: latest.__setitem__(k, m), qos_profile_sensor_data)

    last_print = 0.0
    try:
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.05)
            msg = latest.pop('color', None)  # 새 컬러 프레임이 올 때만 처리
            if msg is not None and 'depth' in latest and 'info' in latest:
                info = latest['info']
                K, D = np.array(info.k).reshape(3, 3), np.array(info.d)
                color = bridge.imgmsg_to_cv2(msg, 'bgr8')
                depth = bridge.imgmsg_to_cv2(latest['depth'], 'passthrough')
                lines = measure(color, depth, K, D, use_depth)
                cv2.imshow('board_distance (q: quit)', color)
                if time.time() - last_print > 1.0:
                    print('\n'.join(lines))
                    last_print = time.time()
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    finally:
        cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
