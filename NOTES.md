# Lite6 프로젝트 이식 노트 (2026-11-16)

연구노트(`261116_영문이니셜.pptx`)용 정리입니다. 위쪽 표는 멘토님이 보낸 양식(`261026_JHW.pptx`)의 칸과 같은 순서입니다.

| 항목 | 내용 |
|---|---|
| Project Title | 한성대 인턴십 - 빈피킹 (Lite6 시뮬레이션) |
| Objective | 1) Slack으로 받은 `lite6_project`(Isaac Sim 6.0.0 + Isaac Lab 3.0.0-beta 기준)를 Isaac Sim 6.2.0 + Isaac Lab 3.0.0으로 이식<br>2) URDF·STL 에셋을 USD로 변환하고 물리 속성 부여<br>3) Isaac Sim → MoveIt → 제어 노드 → EE Pose 명령까지 전체 실행 확인 |
| Prepared by | 김광빈 |
| Date | 2026-11-16 |
| Result | **Successful.** 4단계 실행 순서가 모두 동작하고, 목표 자세 2개에서 TCP 오차 0.4\~0.6mm, Isaac Sim 로봇과 MoveIt의 끝단 차이 1.7\~2.1mm |

## 1. 결과 요약

- **이식:** 6.2.0 / Lab 3.0.0에서 바뀐 API 3가지와 이 PC에 맞지 않던 경로, 종료 오류를 고쳤습니다. 수정한 파일은 6개입니다.
- **에셋:** 그리퍼 URDF와 크레이트 STL을 USD로 변환했고, 물리 검증 7개 항목이 모두 통과했습니다.
- **실행:** Slack의 실행 순서 1\~4가 모두 동작합니다. `run_all.sh` 한 번으로 4개 탭을 띄웁니다.

| 목표 (x y z roll pitch yaw) | MoveIt 실행 결과 TCP 오차 | Isaac 로봇 끝단 vs MoveIt |
|---|---|---|
| 0.25 0 0.20 180 0 0 | 0.40mm, 0.00° | 2.06mm |
| 0.20 0.15 0.25 180 0 45 | 0.60mm, 0.08° | 1.69mm |

- **TCP 오차:** MoveIt 가짜 로봇이 실제로 실행한 관절 상태의 TF(`link_base → link_eef` + 83.6mm)로 측정했습니다.
- **Isaac 비교:** Isaac Sim에 그려진 로봇의 `link_eef` world 위치와 MoveIt TF를 비교했습니다.
- **검증 방법:** 두 값 모두 `tools/check_pipeline.sh`로 다시 측정할 수 있습니다.

## 2. 환경

| 항목 | 값 |
|---|---|
| OS | Ubuntu 24.04.5, x86_64 (받은 코드는 ARM `linux-aarch64` 기준) |
| Isaac Sim | 6.2.0, 소스 빌드 `~/Simulation/IsaacSim/_build/linux-x86_64/release` |
| Isaac Lab | v3.0.0, `~/Simulation/IsaacLab` (`_isaac_sim` → 위 Isaac Sim) |
| ROS 2 | Jazzy, MoveIt 2.12.4, ros2_control 4.48.1 (2026-11-16 apt 설치) |
| Python | 시스템 3.12.3, Isaac Sim 3.12.14 (같은 3.12라 Isaac Sim 안에서 시스템 `rclpy` 사용 가능) |
| GPU | RTX 5070 Ti Laptop, 드라이버 595.99.02 |

## 3. 폴더 구조

```
~/lite6_project/
├── lite6_ws/        제어부: my_lite6_control (moveit2_action, ee_6d, sim/lite6_motion_sim.py)
├── lite6_sim_ws/    시뮬레이션부: my_lite6_bringup (lite6_map.py)
├── xarm_ros2/       xArm ROS 2 드라이버 (lite6_moveit_fake.launch.py)
├── assets/          lite6.usd(받은 것), lite6_gripper.urdf/.usd, yellow_crate.stl/.usd, tools/
├── docs/            pptx 4개, 시연 영상, text/(pptx 텍스트), guide_images/(가이드 스크린샷)
├── tools/check_pipeline.sh   실행 순서 1~4 자동 확인
├── env.sh           모든 터미널 공통 환경 (ROS_DOMAIN_ID=87, LOCALHOST)
├── run_all.sh       1~4를 gnome-terminal 탭 4개로 실행
└── logs/            빌드·실행 로그
```

## 4. 백업

| 대상 | 원본 위치 |
|---|---|
| 내 코드, 설정, 에셋 | `~/lite6_project` git 커밋 `9d9fb00` "Original files from Slack" |
| `xarm_ros2` | 자체 git 브랜치 `slack-original-20261116`, 커밋 `d1c96ff` (보낸 분의 로컬 수정 95개 포함) |

변경 내용은 `git diff`(바깥 저장소)와 `git -C xarm_ros2 status`로 볼 수 있습니다. 변경 사항은 아직 커밋하지 않았습니다.

## 5. 버전 이식: 6.0.0 + Lab 3.0.0-beta → 6.2.0 + Lab 3.0.0

### 바뀐 API

| 항목 | 이전 | 6.2.0 / Lab 3.0.0 | 조치 |
|---|---|---|---|
| `--headless` 인자 | 있음 | **삭제.** `--visualizer`를 주지 않으면 headless | 스크립트에 `--headless` 옵션을 직접 추가해 기존 사용법 유지 |
| `isaaclab.app.AppLauncher` | 사용 | **deprecated.** `add_launcher_args` + `launch_simulation` | 같은 동작으로 교체 (`require_kit=True`, `ExitStack`) |
| `AppLauncher.add_app_launcher_args` | 사용 | `add_launcher_args` | 교체 |
| `isaaclab.sh` (`lab`) | 사용 | deprecated, Lab 3.1에서 삭제 예정 | 아직 동작, 그대로 사용 (경고만 표시) |

그대로 동작해서 바꾸지 않은 API: `isaacsim.core.experimental.prims.Articulation`(`fetch_articulation_root_api_prim_paths`, `dof_names`, `set_dof_position_targets`), `PhysxSchema.JointStateAPI`, `PhysxSchema.PhysxArticulationAPI`

### 파일별 수정

**`lite6_sim_ws/.../my_lite6_bringup/lite6_map.py`**
- `AppLauncher` → `launch_simulation` (위 표)
- `--headless` 옵션 추가
- Kit experience 경로: `~/IsaacSim/_build/linux-aarch64/...` 하드코딩 → `$ISAACSIM_PATH` 또는 `$ISAACLAB_PATH/_isaac_sim` 기준
- 종료 오류: `rclpy.shutdown()` → `rclpy.try_shutdown()`, 루프 조건에 `rclpy.ok()` 추가 (Ctrl+C 뒤 `RCLError`)
- 추가: 시작 카메라를 로봇 쪽으로 (`lite6_motion_sim.py`와 같은 방식)
- 추가: `--log-every` (기본 5초)마다 Isaac 로봇 `link_eef` world 위치 출력 (MoveIt과 비교용)

**`lite6_ws/src/my_lite6_control/sim/lite6_motion_sim.py`** (새 위치, 원본은 `assets/`에 그대로)
- docstring대로 `my_lite6_control/sim/`에 있어야 설정 모듈을 import할 수 있어 이 위치에 복사
- `AppLauncher` → `launch_simulation`, `--headless` 옵션 추가
- 종료 오류: ROS 스핀 스레드가 Ctrl+C 뒤 내는 오류를 정리 (ROS 연결이 이미 끊긴 경우에만)

**`lite6_ws/src/my_lite6_control/config/default.yaml`**
- `sim.experience`: `linux-aarch64` 경로 → `$ISAACLAB_PATH/_isaac_sim/apps/isaacsim.exp.base.kit`
- `sim.robot_usd`: `~/IsaacSim/assets/uf_lite6.usd`(없음) → `~/lite6_project/assets/lite6.usd`

**`lite6_ws/src/my_lite6_control/config/robots/lite6.yaml`**
- 실제 로봇 그리퍼 서비스용 `service_setup`: `~/xarm_ros2/...` → `~/lite6_project/xarm_ros2/...`

**`moveit2_action.py`, `ee_6d.py`**
- 종료 오류: `rclpy.shutdown()` → `rclpy.try_shutdown()`

**`xarm_ros2`**
- `xarm_gazebo`, `demo/mbot_demo`, `thirdparty/realsense_gazebo_plugin`에 `COLCON_IGNORE` 추가: Gazebo 패키지는 이번 실행에 쓰이지 않고, 빌드하려면 Gazebo 전체 설치가 필요함
- 빌드 경고 1건: `xarm_controller`의 `on_init(HardwareInfo)` deprecated (ros2_control 4.48), 동작 영향 없음

## 6. 에셋

### lite6_gripper.urdf → lite6_gripper.usd
- **방법:** Isaac Lab `convert_urdf.py`. GUI의 `File > Import`와 같은 URDF importer API이고, `--fix_base`를 적용했습니다. `package://xarm_description`은 `xarm_ros2/xarm_description`으로 연결했습니다.
- **저장:** 시연 영상처럼 `stage.Flatten().Export()`로 한 파일에 저장했습니다(`assets/lite6_gripper.usd`, 1.44MB, 받은 `lite6.usd`와 비슷한 크기). 변환 원본은 `assets/lite6_gripper_usd/`에 있습니다.
- **결과:** 관절은 회전 6개(joint1\~6)와 직선 2개(finger_joint1\~2)입니다.

### yellow_crate.stl → yellow_crate.usd
`assets/tools/make_crate_usd.py`가 `IsaacSim_setting_guide.pptx` 6\~17장을 스크립트로 재현합니다.

| 가이드 단계 | 적용 |
|---|---|
| STL Import | STL이 **mm 단위**(380 × 240 × 105)여서 0.001배 → **0.38 × 0.24 × 0.105 m**. 가이드의 Scale 0.01(cm용)을 쓰면 3.8m가 됨. 이미 Z-up이라 회전 보정 없음 |
| 최상위 Xform + Rigid Body | `/yellow_crate`(defaultPrim)에 RigidBodyAPI |
| Collider Preset | **Convex Decomposition**. 열린 상자라 Convex Hull이면 내부가 막힘 |
| Albedo 색 | 노란색 UsdPreviewSurface |
| Mass | 0.5kg (**가정값**, 아래 남은 문제 참조) |
| Save | `assets/yellow_crate.usd` |

### 물리 검증 (`assets/tools/verify_assets.py`, 7/7 통과)

| 항목 | 결과 |
|---|---|
| 크레이트 크기, 질량 | 0.38 × 0.24 × 0.105 m, 0.5kg |
| 크레이트 낙하 | 바닥에 평평하게 안착 (z 0.0000m, 기울기 0.00°) |
| 크레이트 안에 5cm 상자 낙하 | 안쪽 바닥(z 0.042m)까지 들어감 (테두리 0.105m): convex decomposition 확인 |
| 그리퍼 관절 구성 | articulation 1개, 회전 6개 + 직선 2개 |
| 그리퍼 관절 추종 | 최대 오차 0.004rad (`lite6_map.py`와 같은 드라이브 20000/1000 적용) |

## 7. 실행 방법

### 한 번에 (`run_all.sh`)
```bash
~/lite6_project/run_all.sh               # 4개 탭 실행
~/lite6_project/run_all.sh --build       # colcon build 먼저
~/lite6_project/run_all.sh --sim motion  # 1번 탭에서 lite6_motion_sim.py 사용
```
탭 4에서 `0.25 0 0.2 180 0 0`처럼 목표를 입력합니다. 3번 탭에 `moveit2_action ready`가 뜬 뒤에 입력하세요.

확인 결과: `run_all.sh`로 띄운 뒤 4개 프로그램이 모두 실행됐고, 목표 `0.22 -0.10 0.22 180 0 -30`이 TCP 오차 0.4mm, 0.02°로 도착했습니다.

### 터미널 4개로 직접 실행
모든 터미널에서 먼저 `source ~/lite6_project/env.sh`를 실행합니다.
```bash
# 1) Lite6 Map
cd ~/lite6_project/lite6_sim_ws/src/my_lite6_bringup/my_lite6_bringup && lab lite6_map.py
# 2) MoveIt
cd ~/lite6_project/xarm_ros2/ && colcon build && source install/setup.bash
ros2 launch xarm_moveit_config lite6_moveit_fake.launch.py add_gripper:=true
# 3) 로봇 제어 노드
cd ~/lite6_project/lite6_ws/ && colcon build && source install/setup.bash
ros2 run my_lite6_control moveit2_action
# 4) EE Pose 명령
cd ~/lite6_project/lite6_ws/src/my_lite6_control/my_lite6_control/ && python3 ee_6d.py
```

### ROS 2와 Isaac Sim의 Python 충돌 방지
- **ROS 라이브러리:** Isaac Sim의 Python(3.12.14)과 ROS 2 Jazzy(3.12)가 같은 3.12라서, 두 스크립트는 시스템 `rclpy`를 그대로 import합니다.
- **내장 ROS 라이브러리:** Isaac Sim에도 자체 Jazzy 라이브러리가 들어 있지만, 쓰는 건 ROS 2 bridge 확장뿐입니다. 이 스크립트들은 base experience라 bridge를 불러오지 않아서 두 라이브러리가 한 프로세스에 섞이지 않습니다.
- **통신 설정:** RMW는 `rmw_fastrtps_cpp` 하나만 설치돼 있고, `env.sh`에서 모든 터미널이 같은 값을 쓰게 고정했습니다. 교육자료 3장대로 `ROS_DOMAIN_ID=87`, `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`도 함께 설정합니다.

## 8. lite6_motion_sim.py

`/joint_states`를 따라 움직이는 **가벼운 Lite6 관찰용 Isaac Sim 장면**입니다. 맵, 카메라, 이미지 토픽이 없습니다.

1. **장면 구성:** 바닥과 조명 2개로 장면을 만들거나, 설정의 `sim.map_usd`를 엽니다. 물리 장면이 없으면 추가합니다.
2. **로봇 설정:** 로봇 USD를 참조하고, 설정 파일의 관절 한계와 PD 드라이브(강성 1600, 감쇠 80), 그리퍼 드라이브, 초기 자세(`home`)를 USD 관절에 씁니다. 자기충돌은 끕니다.
3. **ROS 수신:** 별도 스레드에서 `/joint_states`(팔)와 `/gripper/command`(그리퍼 벌림 m)를 받습니다.
4. **동작 반영:** 매 프레임 받은 관절 위치를 드라이브 목표로 쓰고, 속도 피드포워드도 함께 줍니다(약 0.05초 지연 제거). 한계를 벗어난 명령은 잘라내고 한 번 경고합니다.
5. **상태 출력:** 몇 초마다 fps와 `/joint_states` 수신 주기를 출력합니다.

`lite6_map.py`와 비교하면, 설정 파일로 동작하고 그리퍼 명령, 속도 피드포워드, 관절 한계, 렌더 설정(MinimalRendering 60fps, 물리 120Hz)을 지원합니다. MoveIt과 함께 실행하면 `/joint_states`를 150Hz로 받으며 약 58fps로 동작하고, 두 목표 모두 TCP 오차 0.4mm로 통과했습니다.

## 9. 남은 문제

| 문제 | 영향 | 제안 |
|---|---|---|
| 크레이트 질량 0.5kg은 가정값 (STL 메시가 닫혀 있지 않아 부피 계산 불가) | 파지·이송 시뮬레이션의 힘이 실제와 다를 수 있음 | 실물 무게를 재서 `make_crate_usd.py --mass-kg`로 다시 생성 |
| 받은 `lite6.usd`의 `link_eef`에 질량·충돌체가 없어 PhysX 경고 | 크기 없는 기준 프레임이라 동작 영향 없음 | 필요하면 USD에서 `link_eef`의 RigidBodyAPI 제거 |
| 그리퍼 USD의 변환 기본 드라이브(강성 100)는 중력에 약 0.05rad 처짐 | `lite6_map.py`는 20000/1000으로 덮어써서 문제없음 | 그리퍼 USD를 단독으로 쓸 때만 게인 지정 |
| `isaaclab.sh`(= `lab`) deprecated, Lab 3.1에서 삭제 예정 | 현재는 경고만 | 3.1 업그레이드 시 `uv run isaaclab`로 전환 |
| Ctrl+C로 `lite6_map.py`를 끌 때 Kit 콜백 안의 `KeyboardInterrupt` 메시지 | 정상 종료되며 동작 영향 없음 | 없음 |
| 교육자료와 설정 주석에 나오는 `lite6_moveit_fake_custom.launch.py`, `moveit2`, `sequence_sim_action_fix` | `xarm_ros2`의 custom launch만 있고, 노드 2개는 zip에 없음 | Slack 실행 순서는 이것 없이 동작. 필요하면 보낸 분께 요청 |
| 실제 로봇(`real.yaml`, 그리퍼 서비스)은 시험하지 않음 | | 하드웨어 연결 시 확인 |

## 10. Next Step

- 멘토님 요청: 3D 카메라와 point cloud로 빈피킹 물체를 인식하고 6D pose를 추정하는 알고리즘 조사, GitHub 예제 실행
- `AI_vision_proj_v4.pptx` 학습, 질문 정리
- 크레이트에 부품을 채운 빈피킹 장면 구성, `lite6_map.py`에 크레이트 배치
- 다음 주 일정: ROS 2 Action Client·Server 구조, MoveIt 2 궤적 제어 실습
