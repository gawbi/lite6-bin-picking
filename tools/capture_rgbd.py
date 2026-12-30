#!/usr/bin/env python3
"""RealSense ROS 토픽에서 컬러, 컬러에 정렬된 depth, 컬러 카메라 K를 한 세트로 저장한다.

먼저 카메라 노드를 align_depth.enable:=true로 띄우고, source ~/lite6_project/env.sh 후 실행한다.
    python3 ~/lite6_project/tools/capture_rgbd.py [저장 폴더]
저장: <시각>_color.png, <시각>_depth.png (uint16, mm), <시각>_depth_view.png (확인용 색), <시각>_info.json
"""
import json
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import CameraInfo, Image

NS = '/camera/camera'
TOPICS = {
    'color': (Image, f'{NS}/color/image_raw'),
    'depth': (Image, f'{NS}/aligned_depth_to_color/image_raw'),
    'info': (CameraInfo, f'{NS}/color/camera_info'),
}


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / 'lite6_project/data/real').expanduser()
    out.mkdir(parents=True, exist_ok=True)

    rclpy.init()
    node = rclpy.create_node('rgbd_capture')
    latest = {}
    for key, (typ, topic) in TOPICS.items():
        # best effort 구독은 reliable/best effort 발행 둘 다 받을 수 있다
        node.create_subscription(typ, topic, lambda m, k=key: latest.__setitem__(k, m), qos_profile_sensor_data)

    deadline = time.time() + 10
    while time.time() < deadline and len(latest) < len(TOPICS):
        rclpy.spin_once(node, timeout_sec=0.1)
    # 노출이 안정되도록 1초 더 받고 가장 최근 프레임을 쓴다
    settle = time.time() + 1
    while time.time() < settle:
        rclpy.spin_once(node, timeout_sec=0.1)
    missing = set(TOPICS) - set(latest)
    node.destroy_node()
    rclpy.shutdown()
    if missing:
        sys.exit(f'토픽을 못 받음: {sorted(missing)}. 카메라 노드와 ROS_DOMAIN_ID를 확인하세요.')

    bridge = CvBridge()
    color = bridge.imgmsg_to_cv2(latest['color'], 'bgr8')
    depth = bridge.imgmsg_to_cv2(latest['depth'], 'passthrough')  # uint16, 단위 mm
    info = latest['info']
    assert depth.dtype == np.uint16 and depth.shape == color.shape[:2], (depth.dtype, depth.shape, color.shape)

    stamp = lambda m: m.header.stamp.sec + m.header.stamp.nanosec * 1e-9
    gap_ms = abs(stamp(latest['color']) - stamp(latest['depth'])) * 1000

    name = time.strftime('%Y%m%d_%H%M%S')
    cv2.imwrite(str(out / f'{name}_color.png'), color)
    cv2.imwrite(str(out / f'{name}_depth.png'), depth)
    # 확인용: 0.2~1.5 m를 색으로, depth 없음(0)은 검게
    view = cv2.applyColorMap(cv2.convertScaleAbs(np.clip(depth, 200, 1500) - 200, alpha=255 / 1300), cv2.COLORMAP_JET)
    view[depth == 0] = 0
    cv2.imwrite(str(out / f'{name}_depth_view.png'), view)
    (out / f'{name}_info.json').write_text(json.dumps({
        'width': info.width, 'height': info.height, 'frame_id': info.header.frame_id,
        'K': list(info.k), 'D': list(info.d), 'distortion_model': info.distortion_model,
        'depth_unit': 'mm', 'color_depth_stamp_gap_ms': round(gap_ms, 1),
    }, indent=2))

    valid = depth[depth > 0]
    print(f'저장: {out}/{name}_*  ({color.shape[1]}x{color.shape[0]}, 컬러-depth 시각 차 {gap_ms:.0f} ms)')
    print(f'depth 유효 픽셀 {valid.size / depth.size:.0%}, 범위 {valid.min()}~{valid.max()} mm, 중앙값 {int(np.median(valid))} mm')


if __name__ == '__main__':
    main()
