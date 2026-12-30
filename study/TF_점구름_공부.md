# TF와 점구름 공부 (11/24~)

손으로 적으면서 따라 한다. 코드 박스는 그대로 친다. **[태블릿 기록]**의 "적을 것"은 옮겨 적고, 빈칸(____)은 실습 결과로 채운다.

**한 줄 요약:** 카메라가 본 부품의 점(카메라 좌표) -> **TF**로 로봇 좌표로 바꿈 -> 로봇이 그 위치로 가서 집음. 부품의 점을 고르는 게 **점구름 처리**다.

```
[RealSense] -> depth 영상 -> (K 행렬) -> 점구름 -> 책상 지우기 -> 부품 덩어리 -> 덩어리 중심 (카메라 좌표)
                                                                                      |
                                                                    TF: link_base <- camera_link
                                                                                      v
                                                                          부품 위치 (로봇 좌표) -> MoveIt -> 집기
```

---

## 1. TF (좌표계 변환) — 약 30분

### 개념
- **좌표계(frame):** 원점과 x, y, z 방향을 정한 것. 로봇 베이스 `link_base`, 손목 `link_eef`, 카메라 `camera_link`처럼 물체마다 하나씩 있다.
- **변환(transform):** 한 좌표계에서 다른 좌표계로 가는 **위치(x, y, z)와 회전(roll, pitch, yaw)**. 4x4 행렬 하나로 쓸 수 있다.
- **TF 트리:** 좌표계들이 부모-자식으로 이어진 나무. `link_base -> link1 -> ... -> link_eef`. 어느 두 좌표계든 트리를 따라 곱하면 변환이 나온다.
- **static TF:** 안 움직이는 관계(책상에 고정한 카메라). 한 번만 알려 주면 된다.
- **움직이는 TF:** 관절처럼 계속 바뀌는 관계. 로봇 드라이버가 관절각으로 계속 계산해서 보낸다.
- 손목에 단 카메라(eye-in-hand)는 `link_eef -> camera_link`가 static이고, 로봇이 움직이면 트리를 따라 `link_base -> camera_link`가 저절로 바뀐다.

### 실습
터미널 1 (카메라 위치를 TF로 알려 주기, 켜 둠):
```bash
~/my_lite6_lab/camera_setup/publish_camera_tf.sh
```
터미널 2:
```bash
source ~/lite6_project/env.sh
ros2 run tf2_ros tf2_echo link_base camera_link      # 로봇 베이스에서 본 카메라 위치 (Ctrl+C)
ros2 run tf2_ros tf2_echo camera_link link_base      # 반대 방향. 숫자가 어떻게 바뀌는지 비교
ros2 run tf2_tools view_frames                       # 트리 그림이 frames_날짜.pdf로 저장됨
rviz2                                                # Fixed Frame = link_base, Add -> TF
```

### [태블릿 기록 TF]

**적을 것**
- 좌표계 = 원점 + 방향. 변환 = 위치 + 회전 (4x4 행렬)
- TF 트리 = 좌표계 부모-자식 나무. 트리를 따라 곱하면 아무 두 좌표계 사이 변환이 나온다
- static TF = 안 움직임 (고정 카메라) / 움직이는 TF = 관절 (드라이버가 계속 보냄)
- 손목 카메라: `link_eef -> camera_link`는 고정, `link_base -> camera_link`는 로봇이 움직이면 바뀜
- 부품 위치를 로봇 좌표로: **p_base = T_base_cam · p_cam** (곱하는 순서: 왼쪽이 "어디서 보느냐")

**실습 결과 (채우기)**
- `tf2_echo link_base camera_link`: 위치 ____, 회전(RPY) ____
- 반대 방향 `camera_link link_base`: 위치 ____. 반대로 하면 왜 이렇게 바뀌나? ____
- `view_frames` 그림: 트리 모양을 그려 보기 ____
- rviz2에서 카메라 축 색: x 빨강 / y 초록 / z 파랑. camera_link의 x(빨강)는 어디를 향하나? ____

---

## 2. 점구름 다루기 — 약 1시간

### 개념
- **점구름:** depth 영상의 픽셀마다 K 행렬로 3D 점을 만든 것. X = (u - cx)Z/fx, Y = (v - cy)Z/fy, Z = depth
- **voxel 다운샘플:** 공간을 작은 정육면체(예: 3mm)로 나누고 칸마다 점 하나만 남김. 점 수가 줄어 빨라진다
- **RANSAC 평면 찾기:** 점 3개를 무작위로 골라 평면을 만들고, 그 평면 가까이(예: 6mm)에 점이 몇 개 있는지 센다. 여러 번 반복해서 점이 가장 많은 평면 = 책상
- **DBSCAN 군집화:** 반경(eps) 안에 이웃이 충분히(min_points) 있으면 같은 덩어리로 묶는다. 덩어리 하나 = 부품 후보

### 실습
```bash
~/lite6_project/.venv_docs/bin/python ~/my_lite6_lab/pointcloud/segment_parts.py
```
- 결과 그림: `~/my_lite6_lab/pointcloud/result.png` (작업 영역 / 파랑 = 책상 / 색마다 덩어리 하나)
- 스크립트 위쪽 "실험할 값"을 하나씩 바꿔 다시 돌린다. 바꾸기 전에 결과를 먼저 **예상**해서 적는다.

### [태블릿 기록 점구름]

**적을 것**
- 순서: depth -> 점구름 -> 작업 영역 자르기 -> voxel -> RANSAC(책상) 지우기 -> DBSCAN(부품)
- RANSAC = 무작위 3점으로 평면 -> 가까운 점 수 세기 -> 반복해서 최다 평면
- DBSCAN = 반경 안 이웃 수로 덩어리. 반경 크면 합쳐지고, 작으면 쪼개짐
- 11/24 결과: 점 184,336개 -> voxel 3mm 후 14,540개 -> 책상 5,655개 제거 -> 덩어리 13개 (큰 것 5개)
- **붙어 있는 부품은 한 덩어리로 합쳐졌다.** 점구름만으로는 붙은 부품을 못 나눈다 -> 그래서 2D 사진으로 부품을 하나씩 나누는 instance segmentation이 빈피킹의 병목이다 (6D 조사 F 갈래)

**실험 (예상을 먼저 적고 돌리기)**

| 바꾼 값 | 예상 | 결과 (덩어리 수, 그림) |
|---|---|---|
| `MIN_POINTS` 40 (11/24에 해 봄) | | 3개, 잡음 8,793점. 3mm 간격이면 반경 안 이웃이 수십 개뿐이라 너무 큼 |
| `MIN_POINTS` 10 (기본) | | 13개 |
| `CLUSTER_EPS_M` 0.020 | ____ | ____ |
| `CLUSTER_EPS_M` 0.005 | ____ | ____ |
| `PLANE_DIST_M` 0.020 | ____ (납작한 부품은?) | ____ |
| `VOXEL_M` 0.008 | ____ | ____ |

---

## 3. 둘을 잇기 (도전 과제)

1. `segment_parts.py`에서 가장 큰 덩어리의 **중심점**(점들의 평균)을 출력해 본다. 이건 카메라 좌표다.
2. 카메라 좌표의 점을 로봇 좌표로 바꾸려면 p_base = T_base_cam · p_cam. T_base_cam은 1번 TF 실습에서 읽은 값이다.
3. 지금 카메라 위치는 보정 전 추정값이라 결과가 몇 cm 틀린다. **hand-eye 보정**이 이 T를 정확히 구하는 작업이다 -> 카메라를 손목에 단 뒤(나사 받은 뒤) 할 일.

**적을 것:** 덩어리 중심 (카메라 좌표) ____ -> 로봇 좌표 ____. 틀린 정도를 줄이는 방법 = hand-eye 보정

---

## 주의
- 점구름의 좌표는 카메라 **optical** 기준이다 (z 앞, x 오른쪽, y 아래). `camera_link`(x 앞, y 왼쪽, z 위)와 다르다. RealSense 드라이버가 둘 사이 TF를 같이 보내 준다.
- 오늘 데이터는 USB 2 포트(640x480)로 찍었다. USB 3면 더 촘촘하다.
