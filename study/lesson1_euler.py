"""1회차: Euler 회전 (extrinsic vs intrinsic)

ee_6d.py 22~23번째 줄:
    Rotation.from_euler('xyz', [roll, pitch, yaw])   # extrinsic: 소문자 = 고정된 world 축
    Rotation.from_euler('XYZ', [roll, pitch, yaw])   # intrinsic: 대문자 = 함께 도는 끝단 축

실행:  python3 ~/lite6_project/study/lesson1_euler.py
TODO 두 개를 채우면 scipy 결과와 맞는지 자동으로 채점합니다.
"""

import numpy as np
from scipy.spatial.transform import Rotation


def rot_x(deg):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def rot_y(deg):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rot_z(deg):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def extrinsic_xyz(roll, pitch, yaw):
    """world x축으로 roll → world y축으로 pitch → world z축으로 yaw 순서로 돌린 회전행렬.
    행렬 곱 A @ B 는 'B를 먼저, A를 나중에' 적용한다. 고정된 축 기준 회전은 나중 것이 왼쪽에 붙는다."""
    # TODO(직접): rot_x, rot_y, rot_z 와 @ 를 써서 한 줄로
    raise NotImplementedError


def intrinsic_XYZ(roll, pitch, yaw):
    """끝단 X축으로 roll → (돌아간) 끝단 Y축으로 pitch → (또 돌아간) 끝단 Z축으로 yaw.
    자기 축 기준 회전은 나중 것이 오른쪽에 붙는다."""
    # TODO(직접): rot_x, rot_y, rot_z 와 @ 를 써서 한 줄로
    raise NotImplementedError


def angle_between(a, b):
    """두 자세 사이의 회전 각도 (도)."""
    return np.degrees(np.arccos(np.clip((np.trace(a.T @ b) - 1) / 2, -1, 1)))


CASES = [(180, 0, 0), (180, 0, 45), (180, 30, 0), (180, 30, 45)]

if __name__ == "__main__":
    np.set_printoptions(precision=2, suppress=True)
    try:
        for rpy in CASES:
            ext, intr = extrinsic_xyz(*rpy), intrinsic_XYZ(*rpy)
            assert np.allclose(ext, Rotation.from_euler("xyz", rpy, degrees=True).as_matrix()), f"extrinsic 틀림 {rpy}"
            assert np.allclose(intr, Rotation.from_euler("XYZ", rpy, degrees=True).as_matrix()), f"intrinsic 틀림 {rpy}"
            # 회전행렬의 열 = 끝단 축이 world에서 가리키는 방향 (0열: 끝단 x, 2열: 끝단 z)
            print(f"rpy={rpy}")
            print(f"  extrinsic  끝단 x={ext[:, 0]}  끝단 z={ext[:, 2]}")
            print(f"  intrinsic  끝단 x={intr[:, 0]}  끝단 z={intr[:, 2]}")
            print(f"  두 자세 차이 {angle_between(ext, intr):.0f}°")
        print("\n통과: 두 함수 모두 scipy와 일치")
    except NotImplementedError:
        print("TODO 두 개를 먼저 채우세요 (extrinsic_xyz, intrinsic_XYZ)")
