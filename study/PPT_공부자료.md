# 인턴 교육 PPT 4종 공부 자료 (Lite6 프로젝트)

> 사내 교육 자료를 바탕으로 만든 개인 공부용 문서다. 이 컴퓨터 밖으로 내보내지 않는다.

## 이 자료 쓰는 법

- 개념마다 **핵심 개념 → 왜 필요한가 → 우리 작업에서 → 확인 문제** 순서다. 답을 열기 전에 먼저 소리 내어 답해 본다.
- "우리 작업에서"는 내가 실제로 한 일과 연결한 부분이다. "아직 안 해 봄"은 멘토님이 물으면 "자료로만 공부했다"고 솔직하게 말할 부분이다.
- "확인 필요"는 덱이 불분명하거나 덱끼리 서로 다른 곳이다. 추측하지 말고 멘토님께 여쭤본다. 맨 끝에 모아 두었다.
- 명령어는 외우지 않는다. "이 단계가 무엇을 위해 있고, 빠뜨리면 무엇이 깨지는가"를 말할 수 있으면 된다. 덱 슬라이드 번호는 "슬라이드 n"으로 적었다.

### 공부 순서와 시간 (총 약 4시간)

멘토님(비전 담당) 지시: "이번주까지는 위 피피티 공부하시고 모르는 거 질문해 주세요." 여기서 피피티는 AI_vision_proj_v4다. 그래서 **4장부터** 공부한다. 파일 안의 장 순서는 덱 순서 그대로 두었다.

| 순서 | 부분 | 시간 | 이유 |
|---|---|---|---|
| 1 | 4장 AI_vision_proj_v4 (이번 주 핵심) | 100분 | 멘토님이 이번 주에 공부하고 질문하라고 한 자료. 가장 자세히 썼다 |
| 2 | 4.17 멘토님께 드릴 질문 후보 다듬기 | 15분 | 공부하며 모르는 것을 질문 목록에 더하거나 고친다 |
| 3 | 1장 ROS2_MoveIt2 교육자료 | 60분 | 지금까지 한 제어 작업 전체. 다른 멘토님 질문이 가장 많이 나올 곳 |
| 4 | 2장 IsaacSim_setting_guide | 25분 | 6.0 기준 예전 환경과 STL을 USD 물체로 만드는 절차. crate 작업과 직결 |
| 5 | 3장 통합설치가이드 | 30분 | 6.2/3.0 설치 각 단계의 의미. 2장과 비교하면 포팅이 이해된다 |
| 6 | 마무리: 멘토님 예상 질문 10개 | 10분 | 실전 연습 |

## 일정과 공부 우선순위

| 주 (2026) | 할 일 | 그때까지 필요한 부분 |
|---|---|---|
| 11/09 (지난주) | Isaac Sim 셋업 (로봇, 제품, 현장 대략 배치, 그리퍼, 카메라), 공장 방문 | 3장 전체 (설치, Lite6 URDF→USD, add_gripper), 2장 2.5\~2.9 (제품 STL→USD) |
| 11/16 (이번 주) | **AI_vision_proj_v4 공부하고 모르는 것 질문 (멘토님 지시)**. Isaac Sim 셋업 마무리. 비전 담당은 모델 선정, 학습 루프 | **4장 전체와 4.17 질문 후보**. 셋업 마무리용: 2장 전체 (collider, mass, 저장), 3.15 (Fix Base, self-collision), 1.1\~1.11. 그리퍼는 3.13과 1.12. 카메라 설정 절차는 어느 덱에도 없다 (확인 필요) |
| 11/23 | **다음 주 과제 (멘토님)**: 3D 카메라와 point cloud로 bin picking 물체를 인식하고 6D pose를 추정하는 알고리즘 조사, 가능하면 GitHub 예제 실행. 일정표: Isaac Sim에서 비전 데이터 추출 → 학습 → sim 검증, grasp 각도 결정 | 4.11 끝의 "다음 주 과제와 연결", 4.2, 4.5, 4.9, 4.12, 4.15 (대칭 각도 정리), 1.7 (각도 표현), 1.10 (TCP) |
| 11/30 | sim에서 picking, 실제 영상으로 비전 검증 (sim-to-real), 약 50장으로 finetuning | 1.12, 1.13 (pick 시퀀스, 도착 판단), 4.6\~4.8 (센서와 반사 문제), 4.12 (finetuning) |
| 12/07 | 실제 비전 결과로 연구실 로봇 이동 (합격: 끝단이 목표 제품에 도달), 공장 로봇 sim 준비 (로봇 교체, 전체 실행, 충돌/로직 점검) | 1.15 (좌표 변환 합성), 4.3 (hand-eye calibration), 1.9 (Lite6 외 기종은 별도 검증), 3.11\~3.15 (새 로봇 URDF→USD 반복), 마무리 질문 7, 8 |
| 12/14\~ | 공장에서 sim 결과 확인 | 4.16 (tact time), 4.7, 4.8 (현장 조명과 반사) |

---

# 1장. ROS2_MoveIt2 인턴 교육자료 (슬라이드 20장)

덱의 목표: 목표 자세(6D Pose) 하나가 ROS 2 통신을 거쳐 로봇 동작이 되기까지를 설명할 수 있게 한다. 기준 환경은 Lite6 + MoveIt fake controller + Isaac Sim 이다.

## 1.1 전체 흐름: 발행 → IK와 계획 → 실행 (슬라이드 2, 7)

**핵심 개념**
- **Pose(자세)** 는 위치 3개(x, y, z)와 방향 3개(roll, pitch, yaw)를 합친 것이다. 그래서 "6D"다. **End-effector(EE, 끝단)** 는 로봇 팔의 맨 끝이다.
- 역할이 다섯으로 나뉜다.
  1. `ee_6d.py`: 사람이 입력한 목표를 `/target_pose` 토픽으로 **보내기만** 한다.
  2. T3 구독 노드(`moveit2` 또는 `sequence_sim_action_fix`): 목표를 받아 다음 단계에 일을 시킨다.
  3. MoveIt 2: 목표 자세를 관절각으로 바꾸고(IK), 충돌과 관절 한계를 고려해 궤적을 계획한다.
  4. FollowJointTrajectory 액션 + fake controller: 궤적을 실행하고 `/joint_states`(현재 관절각)를 내보낸다.
  5. Isaac Sim: `/joint_states`를 받아 화면에 보여 준다.
- 비유: ee_6d는 주문서를 우체통에 넣는 사람이다. 배송 기사(T3)와 물류센터(MoveIt)가 없으면 아무것도 오지 않는다.

**왜 필요한가**
한 프로그램에 다 넣으면 어디서 고장 났는지 알기 어렵다. 역할을 나누면 단계별로 따로 점검할 수 있고, T3만 바꿔 끼워 단일 이동과 pick 사이클을 오갈 수 있다.

**우리 작업에서**
Isaac Sim + MoveIt 2(fake controller) + moveit2_action 노드 + ee_6d.py를 함께 띄워 이 흐름 전체를 돌렸다. 단, 덱의 T3는 `moveit2`이고 내가 쓴 것은 `moveit2_action`이다 (1.11의 확인 필요 참고).

**확인 문제**

1. ee_6d.py만 실행하고 `0.25 0.10 0.30 180 0 0`을 입력했다. 로봇이 안 움직인다. 왜인가?

<details><summary>답 보기</summary>

ee_6d.py는 `/target_pose`에 메시지를 발행할 뿐이다. 그 메시지를 받아 IK, 계획, 실행을 시키는 T3 구독 노드, IK 서비스와 궤적 실행을 제공하는 T1(MoveIt + fake controller)이 없으면 아무도 메시지를 처리하지 않는다. 화면으로 보려면 T2(Isaac Sim)도 있어야 한다. 덱 슬라이드 7의 문장 그대로 "/target_pose 발행만으로는 움직이지 않는다."

</details>

2. 이 구성에서 Isaac Sim이 로봇을 "제어"하는가?

<details><summary>답 보기</summary>

덱 기준으로는 아니다. 궤적 실행은 fake controller가 맡고, Isaac Sim은 fake controller가 내보낸 `/joint_states`를 반영해 보여 주는 시각화(state visualizer) 역할이다.

</details>

## 1.2 모든 터미널 공통 설정: source, ROS_DOMAIN_ID, LOCALHOST (슬라이드 3)

**핵심 개념**
- 터미널 하나는 독립된 셸 프로세스다. 한 터미널에서 설정한 환경변수는 다른 터미널로 넘어가지 않는다. 그래서 T1\~T4 모두 같은 다섯 줄을 매번 다시 입력한다.
- `source .../setup.bash`는 그 워크스페이스의 패키지를 이 터미널에서 찾을 수 있게 경로를 등록한다. 순서가 있다. `/opt/ros/jazzy`(ROS 본체, 바닥) → `~/xarm_ros2`(MoveIt 런치 설정) → `~/lite6_ws`(우리 제어 패키지, 맨 위). 나중에 source한 쪽이 위에 겹쳐지고(overlay) 우선순위가 높다.
- **ROS_DOMAIN_ID** 는 ROS 2 노드들이 서로를 찾는 "방 번호"다. 번호가 같은 노드끼리만 보인다. 기본값은 0이다. 교육 환경은 87, 기존 사용자 영역은 23이다.
- **ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST** 는 같은 컴퓨터 안의 노드만 찾으라는 뜻이다. 같은 네트워크의 다른 PC와 섞이지 않는다.

**왜 필요한가**
같은 네트워크에서 다른 사람의 노드가 `/joint_states`를 내보내면 내 노드가 그것을 받아 엉뚱하게 동작할 수 있다. 방 번호와 탐색 범위를 좁혀 격리한다. source를 빠뜨리면 `ros2 run my_lite6_control ...`이 "패키지 없음"으로 실패한다.

**우리 작업에서**
MoveIt, Isaac Sim, moveit2_action, ee_6d.py를 각각 다른 터미널에 띄웠다. 이 설정이 하나라도 다르면 에러 없이 "그냥 안 보이는" 증상이 생긴다.

**확인 문제**

1. T3에는 `ROS_DOMAIN_ID=87`을 설정했고 T4에서는 깜빡했다. 무슨 일이 생기나?

<details><summary>답 보기</summary>

T4는 기본값 0번 방에서 `/target_pose`를 발행하고, T3는 87번 방에 있으므로 메시지를 받지 못한다. 에러가 나지 않아 찾기 어렵다. 각 터미널에서 `echo $ROS_DOMAIN_ID`로 확인한다 (덱 기대값 87).

</details>

2. 같은 이름의 패키지가 `xarm_ros2`와 `lite6_ws` 양쪽에 있다면 어느 쪽이 쓰이나?

<details><summary>답 보기</summary>

나중에 source한 쪽, 즉 덱 순서대로라면 `lite6_ws`가 우선이다. 순서를 바꾸면 엉뚱한 쪽이 잡힐 수 있으므로 덱 순서(jazzy → xarm_ros2 → lite6_ws)를 지킨다.

</details>

## 1.3 T1 MoveIt 2 + fake controller, T2 Isaac Sim (슬라이드 4)

**핵심 개념**
- **MoveIt 2** 는 로봇 팔의 경로 계획 프레임워크다. 핵심 노드 `move_group`이 IK 서비스(`compute_ik`)와 계획 액션(MoveGroup)을 제공한다.
- **fake controller** 는 실제 모터 없이 "받은 궤적을 완벽하게 따라갔다"고 가정하고 관절 상태를 내보내는 가짜 제어기다. 실제 로봇 드라이버 자리를 대신한다.
- **launch 파일** 은 여러 노드를 한 번에 띄우는 스크립트다. `add_gripper:=true`는 그리퍼가 달린 모델로 띄우라는 인자다.
- T2의 `isaaclab.sh -p 스크립트.py`는 Isaac Lab이 쓰는 파이썬 환경으로 스크립트를 실행한다 (3.7과 같은 옵션).
- 덱 규칙: Isaac Sim이 이미 떠 있으면 중복 실행하지 않는다.

**왜 필요한가**
진짜 로봇 없이 계획과 통신 흐름을 안전하게 연습한다. 덱(슬라이드 2)도 실제 산업용 로봇은 별도 드라이버와 안전 검증이 필요하다고 적었다.

**우리 작업에서**
MoveIt 2를 fake controller로 띄우고 Isaac Sim과 함께 돌렸다.

> **확인 필요**: T2 명령은 `~/IsaacLab/isaaclab.sh`인데, 통합설치가이드(3장)는 Isaac Lab을 `~/Simulation/IsaacLab`에 설치한다. 내 PC의 실제 경로에 맞춰 명령을 고쳐 써야 한다. 덱 메모도 "실제 파일 존재 여부를 먼저 확인"하라고 적었다.

**확인 문제**

1. fake controller로 성공한 동작은 실제 로봇에서도 성공한다고 말할 수 있나?

<details><summary>답 보기</summary>

아니다. fake controller는 명령을 완벽하게 따랐다고 가정한다. 실제 모터의 지연, 추종 오차, 하중, 안전 정지 같은 것이 없다. 덱도 실제 하드웨어 실습은 승인과 안전 검토 뒤에만 한다고 적었다.

</details>

## 1.4 T3 구독 노드와 T4 목표 입력 (슬라이드 5)

**핵심 개념**
- T3는 둘 중 **하나만** 띄운다. `moveit2`(목표로 한 번 이동) 또는 `sequence_sim_action_fix`(pick 사이클).
- T4의 ee_6d.py는 대화형 프롬프트를 띄우고, 그 안에서 숫자를 입력받는다. `0.25 0.10 0.30 180 0 0`은 x 0.25 m, y 0.10 m, z 0.30 m, roll 180도, pitch 0도, yaw 0도다. 길이는 m, 각도는 degree다.
- 성공 확인은 `/ik_done` 결과, 로봇 관절 상태, 시뮬레이터 동작을 함께 본다.

**왜 필요한가**
두 구독 노드를 동시에 띄우면 같은 `/target_pose`를 둘 다 받아 서로 다른 동작을 동시에 지시하게 된다. 그래서 덱이 금지한다.

**우리 작업에서**
T4에서 x, y, z, roll, pitch, yaw를 입력해 끝단을 움직였다. `sequence_sim_action_fix`(pick 사이클)는 아직 안 해 봄.

> **확인 필요**: `/ik_done`이라는 이름은 덱 스스로 "가정"이라고 적었다. 실제 이름은 `config/default.yaml`에서 확인한다.
>
> **확인 필요**: `geometry_msgs/Pose`에는 좌표계 이름(frame_id)이 들어 있지 않다(그건 `PoseStamped`에 있다). 그래서 `/target_pose`의 x, y, z가 어느 좌표계 기준인지는 받는 쪽 코드와 설정이 정한다. 덱에는 명시가 없으니 로봇 base 기준인지 확인한다.

**확인 문제**

1. `0.25 0.10 0.30 180 0 0`을 터미널 명령줄에 그대로 치면 어떻게 되나?

<details><summary>답 보기</summary>

셸 명령이 아니므로 "command not found" 같은 오류가 난다. 덱 메모대로 이 숫자는 ee_6d.py가 띄운 프롬프트 안에서 입력한다.

</details>

## 1.5 Topic, Service, Action의 차이 (슬라이드 6)

**핵심 개념**
- **Topic**: 방송이다. 보내는 쪽(publisher)은 누가 듣는지 모른 채 보내고, 받는 쪽(subscriber)은 콜백 함수로 받는다. 답장이 없다. 예: `/target_pose`, `/joint_states`.
- **Service**: 전화로 묻고 답 듣기다. 요청 하나에 응답 하나. 예: `compute_ik` ("이 자세면 관절각은?" → 관절각 또는 실패). 이때 현재 관절 상태를 출발점(seed)으로 함께 보낸다.
- **Action**: 배달 주문이다. 목표(goal)를 보내면 수락 여부가 오고, 진행 상황(feedback)을 받다가 최종 결과(result)를 받는다. 중간 취소도 된다. 오래 걸리는 일에 쓴다. 예: MoveGroup(계획), FollowJointTrajectory(실행).
- 메시지 타입 `geometry_msgs/msg/Pose` = position(x, y, z) + orientation(x, y, z, w).

**왜 필요한가**
일의 성격이 다르다. 목표는 던지기만 하면 되니 topic, IK는 즉시 답이 나오는 계산이니 service, 실행은 몇 초가 걸리고 성공 여부를 알아야 하니 action이다.

**우리 작업에서**
ROS 2로 관절을 제어할 때 토픽을 썼고, ee_6d.py는 `/target_pose` 토픽을 발행했다. moveit2_action 노드가 어떤 서비스와 액션을 쓰는지는 덱만으로는 단정할 수 없다. `ros2 node info <노드이름>`으로 구독, 발행, 서비스, 액션 목록을 직접 확인해 두면 질문에 바로 답할 수 있다.

**확인 문제**

1. "로봇이 목표에 도착했는지"를 돌려받아야 한다. topic, service, action 중 무엇이 맞나?

<details><summary>답 보기</summary>

action이다. 목표를 보낸 뒤 최종 결과(성공/실패)를 돌려받는 구조이고, 오래 걸리는 동작에 맞다. FollowJointTrajectory가 그 예다.

</details>

2. `/joint_states`, `compute_ik`, `FollowJointTrajectory`를 topic, service, action으로 분류하라.

<details><summary>답 보기</summary>

`/joint_states` = topic, `compute_ik` = service, `FollowJointTrajectory` = action.

</details>

## 1.6 ee_6d.py 입력 모드 (슬라이드 8)

**핵심 개념**
- 입력 개수에 따라 해석이 다르다.
  - 3개 `x y z`: 방향은 기본값 `DEFAULT_RPY = (180°, 0°, 0°)`.
  - 6개 `x y z roll pitch yaw`: 각도는 degree.
  - 7개 `x y z qx qy qz qw`: 방향을 quaternion으로 직접 준다.
- 한 번 입력하면 `/target_pose`로 한 번 발행한다.
- roll 180도를 기본으로 둔 이유는 덱에 없다. 다만 x축으로 180도 돌리면 끝단의 z축이 아래를 향한다. 위에서 내려다보며 집는 자세가 된다.
- 안전 범위: `moveit2.py`는 작업 공간 사전 검사 없이 IK를 시도한다. 시퀀스 노드는 `pose_is_safe()`로 먼저 거른다.

**왜 필요한가**
숫자 몇 개로 빠르게 목표를 바꿔 가며 실습하기 위해서다.

**우리 작업에서**
ee_6d.py로 끝단 x, y, z, roll, pitch, yaw 제어를 했다.

**확인 문제**

1. `0.3 0 0.2`만 입력하면 끝단은 어느 쪽을 보나?

<details><summary>답 보기</summary>

기본 RPY (180, 0, 0)이 쓰여 끝단 z축이 아래를 향한다.

</details>

2. `moveit2`로 실습할 때 입력 범위를 미리 정해 두라는 이유는?

<details><summary>답 보기</summary>

`moveit2.py`는 `pose_is_safe()` 같은 작업 공간 검사 없이 바로 IK를 시도한다. 테이블 아래나 닿지 않는 먼 곳 같은 값도 그대로 시도하므로, 사람이 범위를 정해 두어야 한다.

</details>

## 1.7 Euler → Quaternion, intrinsic과 extrinsic (슬라이드 9)

**핵심 개념**
- **Euler 각** 은 회전을 "축을 기준으로 세 번 돌리기"로 나타낸다. roll은 x축, pitch는 y축, yaw는 z축 회전이다. 180° = π rad ≈ 3.14 rad.
- 같은 세 숫자라도 **어느 축을 기준으로** 돌리느냐에 따라 결과가 다르다.
  - **extrinsic(고정축)**, SciPy 소문자 `'xyz'`: 세 번 모두 world의 고정된 축으로 돈다.
  - **intrinsic(자기 축)**, SciPy 대문자 `'XYZ'`: 매번 "방금 돌아간 물체 자신의 축"으로 돈다.
  - 관계: intrinsic X→Y→Z는 extrinsic z→y→x(순서를 뒤집은 것)와 같은 회전이다.
- 예시 (직접 계산해 확인함), rpy = (180, 0, 45):
  - intrinsic `'XYZ'`: x축 180도로 끝단이 뒤집혀 끝단 z가 아래를 본다. 그 상태에서 **끝단 z(아래 방향)** 로 45도 돌면, 위에서 내려다볼 때 world 기준 -45도 돈 것과 같다.
  - extrinsic `'xyz'`: 마지막 45도를 **world z(위 방향)** 로 돈다. world 기준 +45도다.
  - 둘 다 아래를 보지만 수평 방향이 90도 다르다. (180, 30, 0)이면 60도, (180, 30, 45)이면 약 107도 차이가 난다.
  - (180, 0, 0)처럼 0이 아닌 각이 하나뿐이면 둘이 같다. 기본 예제만 쓰면 차이를 못 느끼는 이유다.
- **Quaternion** 은 회전을 숫자 4개(x, y, z, w)로 나타낸다. 회전축 방향에 sin(각도/2)를 곱한 것이 x, y, z이고, cos(각도/2)가 w다. 예: x축으로 180도 → sin 90° = 1, cos 90° = 0 이므로 (x, y, z, w) = (1, 0, 0, 0). 또 q와 -q(네 숫자 부호를 모두 뒤집은 것)는 같은 회전이다.
- Euler는 순서 약속이 여러 가지라 헷갈리고, pitch가 ±90도 근처에서 두 축이 겹쳐 자유도 하나를 잃는 **짐벌 락** 이 있다. Quaternion은 이런 문제가 없어서 ROS 메시지는 quaternion을 쓴다.
- **순서 함정**: Pose 메시지와 `topic echo`는 [x, y, z, w] 순서, ee_6d.py 로그는 [w, x, y, z] 순서다.

**왜 필요한가**
사람은 roll, pitch, yaw로 생각하기 쉽고 계산은 quaternion이 편하다. 변환 약속(축 기준, 순서)을 정확히 맞추지 않으면 끝단이 엉뚱한 방향을 본다.

**우리 작업에서**
extrinsic과 intrinsic Euler 비교를 직접 했다 (`study/lesson1_euler.py`). 덱 기준 ee_6d.py는 `Rotation.from_euler('XYZ', ..., degrees=True)`, 즉 intrinsic이다.

> **확인 필요**: ROS 관례(REP 103)에서 roll, pitch, yaw는 보통 고정축 x, y, z 기준, 즉 SciPy 소문자 `'xyz'`(extrinsic)로 해석한다. ee_6d.py는 대문자 `'XYZ'`(intrinsic)를 쓴다. 한 축만 돌릴 때는 같지만 두 축 이상 돌리면 다르다. 팀이 의도한 약속이 intrinsic이 맞는지 멘토님께 확인하고, RViz나 tf2, 다른 사람 코드에 rpy 숫자를 넘길 때 주의한다.

**확인 문제**

1. `0.25 0.10 0.30 180 0 0`을 입력했다. `topic echo`의 orientation (x, y, z, w)와 ee_6d 로그의 quaternion은 각각 어떻게 보이나?

<details><summary>답 보기</summary>

echo: x = 1, y = 0, z = 0, w = 0. ee_6d 로그는 [w, x, y, z] 순서라 [0, 1, 0, 0]. 네 숫자 부호가 모두 반대로 나와도 같은 회전이다.

</details>

2. rpy (180, 0, 45)를 `'XYZ'`와 `'xyz'`로 각각 변환하면 끝단 자세가 같은가?

<details><summary>답 보기</summary>

다르다. 둘 다 끝단 z가 아래를 보지만 수평으로 돌아간 방향이 90도 다르다. intrinsic은 뒤집힌 끝단 z(아래)로 45도 돌아서 위에서 보면 -45도, extrinsic은 world z(위)로 +45도 돈다.

</details>

## 1.8 Publisher 단독 시험과 ROS 그래프 진단 (슬라이드 10, 12)

**핵심 개념**
- 로봇을 움직이기 전에 메시지가 제대로 가는지만 먼저 확인한다.
  - `ros2 topic echo /target_pose`: 오는 메시지를 화면에 찍는다.
  - `ros2 topic info /target_pose -v`: publisher와 subscriber가 누구인지 보여 준다.
  - 그 밖에 `ros2 node list`, `ros2 service list -t`, `ros2 action list -t`, `ros2 topic echo /joint_states --once`.
- `/target_pose`는 **명령값**(내가 원하는 것), `/joint_states`는 **관측값**(로봇이 실제로 있는 곳)이다.
- 토픽, 서비스, 액션 이름은 코드에 박혀 있지 않고 `config/default.yaml`의 `ros.*` 항목에서 읽는다. 그래서 실제 실행 중인 그래프 목록과 yaml을 대조한다.

**왜 필요한가**
문제를 반으로 나눠 찾기 위해서다. 통신이 안 되는 건지, 통신은 되는데 동작이 실패한 건지를 먼저 가른다.

**우리 작업에서**
관절 제어와 ee_6d 작업에서 쓴 토픽들이 바로 이것이다. 명령을 직접 쳐 보며 출력 모양을 눈에 익혀 둔다.

**확인 문제**

1. echo에 Pose가 잘 찍혔다. 동작도 성공했다고 볼 수 있나?

<details><summary>답 보기</summary>

아니다. echo는 통신 확인일 뿐이다. 동작 성공은 `/ik_done`, 액션 결과, `/joint_states` 변화로 확인한다.

</details>

2. `topic info -v`에서 subscriber가 0개다. 원인 후보 세 가지는?

<details><summary>답 보기</summary>

T3가 안 떠 있다. ROS_DOMAIN_ID나 discovery 범위가 터미널끼리 다르다. 토픽 이름이 yaml 설정과 다르다.

</details>

## 1.9 안 움직일 때 점검 순서 (슬라이드 11)

**핵심 개념**
- 순서: **통신 → IK → 계획 → 실행**.
  1. 양쪽 ROS_DOMAIN_ID와 discovery 설정이 같은가
  2. `/target_pose` 타입과 subscriber 연결
  3. `/joint_states`가 들어오고 관절 이름과 값이 맞는가
  4. IK 서비스와 MoveGroup 액션이 있는가
  5. FollowJointTrajectory 액션 서버, TCP, 관절 한계(joint limits)
- Lite6 이외 기종은 이 자료 범위 밖이다. 다른 로봇에 쓰려면 URDF, 드라이버, 컨트롤러, 안전 조건을 따로 검증한다.

**왜 필요한가**
앞 단계가 안 되면 뒤 단계는 볼 필요가 없다. 순서대로 보면 원인을 빨리 좁힌다.

**우리 작업에서**
같은 순서로 문제를 좁혀 보는 연습을 할 수 있다. 12/07 공장 로봇 준비(로봇 교체) 때 "Lite6 외 기종은 별도 검증" 문장이 그대로 해당된다.

> **확인 필요**: 슬라이드 11은 제어 코드로 `my_lite6_control/motion.py`를 적었는데, 슬라이드 7의 소스 목록(ee_6d.py, moveit2.py, sequence_sim_action_fix.py, config/default.yaml)에는 motion.py가 없다. motion.py가 `build_joint_goal` 같은 공용 함수를 담은 모듈인지 확인한다.

**확인 문제**

1. echo로 `/target_pose`는 보이는데 로봇이 안 움직인다. 다음으로 볼 것은?

<details><summary>답 보기</summary>

`/target_pose`에 subscriber(T3)가 붙어 있는지, `/joint_states`가 들어오는지(관절 상태가 없으면 목표를 거부한다), 그다음 `compute_ik`와 MoveGroup, FollowJointTrajectory 서버가 있는지 순서대로 본다.

</details>

## 1.10 IK: 목표 자세 → 관절각 (슬라이드 13)

**핵심 개념**
- **FK(순기구학)**: 관절각 6개 → 끝단 자세. 답이 하나로 정해진다.
- **IK(역기구학)**: 끝단 자세 → 관절각. 답이 여러 개일 수도(팔꿈치를 위로 굽히거나 아래로 굽히거나), 없을 수도(팔이 닿지 않는 곳) 있다.
- 수치적으로 IK를 풀 때는 출발점이 필요하다. 이것이 **seed** 다. 덱 코드는 현재 `/joint_states`를 seed로 쓴다. 지금 자세에 가까운 답이 나오므로 관절이 크게 뒤집히지 않는다. 관절 상태가 없으면 목표를 거부한다.
- **TCP와 EEF**: 덱에서 EEF는 플랜지(팔 마지막 링크 끝, 그리퍼가 붙는 원판)이고, **TCP(Tool Center Point)** 는 그리퍼 손가락 사이의 실제 작업점이다. 사용자는 TCP로 목표를 주고 IK가 플랜지 기준이면 보정해야 한다 (`eef_target_from_tcp`).
- 예시 (슬라이드 18의 식 `p_eef = p_tcp - R @ [0, 0, TCP_OFFSET]`, TCP_OFFSET = 0.0836 m를 써서 직접 계산): TCP 목표 (0.25, 0.10, 0.30), 끝단이 아래를 보는 roll 180이면 끝단 z가 world -z 방향이다. 그래서 플랜지 목표는 (0.25, 0.10, 0.3836), 즉 목표점보다 8.36 cm 위다.
- IK가 실패하면 궤적을 실행하지 않고 done=False를 발행한다.

**왜 필요한가**
"손을 여기에"를 "관절을 각각 몇 도로"로 바꾸지 못하면 모터에 명령을 줄 수 없다. TCP 보정을 빼먹으면 그리퍼 끝이 아니라 플랜지가 목표점에 가서, 그리퍼가 물체를 뚫고 들어간다.

**우리 작업에서**
ee_6d로 넣은 끝단 자세를 MoveIt이 IK로 관절각으로 바꿨다 (moveit2_action 노드 경유).

> **확인 필요**: `moveit2.py`의 `eef_target_from_tcp`가 쓰는 오프셋 값은 덱에 없다 (설정에서 읽음). 0.0836 m는 custom IK 예제(슬라이드 18)의 값이다. 두 값이 같은지 `default.yaml`에서 확인한다.

**확인 문제**

1. FK와 IK 중 답이 여러 개이거나 없을 수 있는 것은? 이유는?

<details><summary>답 보기</summary>

IK다. 같은 손 위치를 여러 관절 조합으로 만들 수 있고(팔꿈치 위/아래 등), 팔이 닿지 않는 곳이면 답이 없다. FK는 관절각이 정해지면 손 위치가 하나로 정해진다.

</details>

2. TCP 목표 z = 0.30 m, 그리퍼가 아래를 보고, 오프셋이 0.0836 m다. 플랜지 목표 z는?

<details><summary>답 보기</summary>

0.30 + 0.0836 = 0.3836 m. 그리퍼가 아래를 보므로 플랜지는 TCP보다 오프셋만큼 위에 있어야 한다.

</details>

## 1.11 계획과 실행의 분리: MoveGroup(plan_only) + FollowJointTrajectory (슬라이드 14)

**핵심 개념**
- **JointTrajectory(관절 궤적)** 는 "시각 t에 관절각은 이것"이라는 점들의 목록이다.
- `moveit2.py`는 MoveGroup에 `plan_only=True`로 요청해 **계획만** 받는다. MoveGroup은 충돌과 관절 한계를 고려해 궤적을 만든다.
- 받은 궤적을 `prepare_trajectory`로 다듬고, `header.stamp`(궤적 시작 시각)를 지금 시각으로 다시 찍는다.
- 그 궤적을 별도 FollowJointTrajectory 액션으로 보내 실행하고, 결과에 따라 done=True/False를 `/ik_done`으로 발행한다.
- **dedup**: 직전에 성공한 Pose와 충분히 가까운 목표가 오면 다시 계획하지 않는다.

**왜 필요한가**
계획과 실행을 나누면 실행 전에 궤적을 검사하거나 손볼 수 있고, 실행 결과를 따로 받아 성공/실패를 정확히 알 수 있다.

**우리 작업에서**
moveit2_action 노드로 MoveIt 계획과 실행을 돌렸다.

> **확인 필요**: 덱에 따르면 `moveit2_action.py`는 `build_joint_goal`을 부를 때 `plan_only` 인자를 직접 주지 않고, 덱은 "helper 기본값을 확인하기 전에는 두 구현이 같다고 설명하지 말라"고 적었다. 즉 내가 쓴 moveit2_action이 "계획만 하고 FJT로 실행"인지 "MoveGroup이 계획과 실행을 함께"인지 덱만으로는 알 수 없다. 코드에서 `build_joint_goal`의 `plan_only` 기본값을 확인해 둔다. 멘토님 질문이 나올 가능성이 높다.

**확인 문제**

1. MoveGroup에 `plan_only=True`로 요청하고 FollowJointTrajectory는 보내지 않았다. 로봇은?

<details><summary>답 보기</summary>

움직이지 않는다. 계획(궤적)만 만들어졌고 실행 명령은 가지 않았다.

</details>

2. 같은 목표를 연달아 두 번 보내면 `moveit2.py`는 어떻게 하나?

<details><summary>답 보기</summary>

직전 성공 Pose와 충분히 가까우면 다시 계획하지 않는다 (dedup).

</details>

## 1.12 Pick-and-Place 시퀀스와 상태 기계 (슬라이드 15, 16)

**핵심 개념**
- **상태 기계(state machine)** 는 "지금 몇 번째 단계인지"를 변수 하나로 들고 있다가, 조건이 맞으면 다음 단계로 넘어가는 구조다.
- 흐름(축약): INIT → MOVE(목표 대기) → TO_INIT → pre-grasp → DIVE → GRASP → LIFT → HOME → GOAL(중간 → 최종) → DROP → HOME → MOVE.
  - **pre-grasp(접근 위치)**: 물체 바로 위, 조금 떨어진 곳. 바로 내려가다 부딪히지 않게 한다.
  - DIVE는 내려가기, GRASP는 그리퍼 닫기(Float32 명령 + 대기 타이머), LIFT는 들어 올리기.
- 목표를 받으면 먼저 `pose_is_safe()`로 위험한 목표를 거른다.
- **동작 중 새 목표는 무시한다** (`_busy`이거나 MOVE 외 상태일 때). 이것은 `moveit2.py`의 "거리 기반 dedup"과 다른 개념이다.
- 실패하면 `abort_to_ready`가 HOME 복귀를 시도한다. Named Pose, 속도, 대기 시간, 접근 거리는 config에서 읽는다.

**왜 필요한가**
pick은 여러 동작이 순서대로 이어지는 일이다. 단계를 명시하면 어디서 실패했는지 로그로 알 수 있고, 동작 중에 끼어드는 명령을 막을 수 있다.

**우리 작업에서**
아직 안 해 봄. 11/30 sim picking 전에 T3를 `sequence_sim_action_fix`로 바꿔 한 사이클 로그를 직접 봐 둔다.

**확인 문제**

1. 사이클 도중(DIVE 단계)에 새 `/target_pose`가 들어오면?

<details><summary>답 보기</summary>

무시한다. 새 목표는 MOVE(대기) 상태이고 busy가 아닐 때만 받는다.

</details>

2. "동작 중 목표 무시"와 `moveit2.py`의 dedup은 무엇이 다른가?

<details><summary>답 보기</summary>

시퀀스 쪽은 목표 내용과 상관없이 사이클이 끝날 때까지 전부 무시한다. `moveit2.py`의 dedup은 새 목표의 좌표와 자세가 직전 성공 목표와 비슷한지 비교해, 비슷할 때만 건너뛴다.

</details>

## 1.13 도착 판단과 실패 복구 (슬라이드 17)

**핵심 개념**
- `/joint_states`에서 관절마다 "목표 - 현재"의 크기를 구하고, 그중 가장 큰 값(`max_diff`)이 임계값보다 작으면 도착으로 본다. 그 뒤 `settle_s`만큼 기다렸다가 성공 처리한다.
- 덱의 예시 값(YAML에서 최종 확인): `threshold_rad = 0.015`(약 0.86도), `settle_s = 0.5`초, `timeout_s = 30.0`초.
- 액션이 명백히 실패하면 바로 실패, 시간 초과면 timeout 실패다.
- **한계**: settle 타이머 동안 오차를 다시 검사하지 않는다. 그래서 덱은 이것을 실제 로봇 안전용 정밀 판정으로 보지 말라고 적었다.
- `sim_mirror_action`은 표시용이고 완료 기준이 아니다.

**왜 필요한가**
액션이 "성공"이라고 답해도 관절이 실제로 그 자리에 있는지는 관측값으로 확인하는 편이 안전하다.

**우리 작업에서**
아직 안 해 봄 (시퀀스 노드의 기능이다).

**확인 문제**

1. 관절 6개의 오차가 [0.001, 0.004, 0.020, 0.002, 0.000, 0.003] rad이다. 임계값 0.015 rad 기준으로 도착인가?

<details><summary>답 보기</summary>

아니다. 가장 큰 값 0.020이 0.015보다 크다. 평균이 아니라 최댓값으로 판단한다.

</details>

2. settle 0.5초 동안 로봇이 살짝 튕겨 오차가 커지면 이 코드는 어떻게 판단하나?

<details><summary>답 보기</summary>

다시 검사하지 않으므로 그대로 성공 처리한다. 덱이 직접 지적한 한계다.

</details>

## 1.14 Custom IK 방식 (슬라이드 18)

**핵심 개념**
- MoveIt의 IK 서비스 대신 로컬 모듈 `custom_ik_rotation.solve_ik`를 직접 호출하는 대안 구현이다. seed는 역시 현재 `/joint_states`다.
- 결과를 점 하나짜리 JointTrajectory로 만들어 `/lite6_traj_controller/joint_trajectory` **토픽** 으로 바로 보낸다 (액션이 아니다).
- `_move_linear`라는 이름과 달리 직선 보간이 없다. 제어기는 현재 관절각에서 목표 관절각으로 관절마다 움직이므로(관절 공간 이동) 끝단 경로는 보통 직선이 아니다.
- MoveIt의 경로 계획 단계가 없다. MoveIt 기반 시퀀스와 섞어 쓰지 않는다.

**왜 필요한가**
덱은 비교용 "대안 구현"으로 소개한다. MoveIt 방식과 나란히 보면 MoveIt이 무엇을 해 주는지(계획, 충돌 고려, 액션 결과)가 분명해진다.

**우리 작업에서**
아직 안 해 봄.

**확인 문제**

1. `_move_linear`를 호출했는데 끝단이 곡선을 그리며 움직였다. 버그인가?

<details><summary>답 보기</summary>

덱 기준으로는 원래 동작이다. 직선 경로 점을 만들지 않고 목표 관절각 하나만 보내므로, 관절 공간에서 이동해 끝단은 곡선을 그릴 수 있다.

</details>

## 1.15 좌표 변환 행렬의 합성 (슬라이드 19)

**핵심 개념**
- **변환 행렬 T(4×4)** 는 회전(3×3)과 위치(3개)를 한 행렬에 담는다. `T_A_B`는 "A 좌표계에서 본 B의 자세"다.
- 합성: `T_base_target = T_base_object @ T_object_target`. 아래 첨자가 사슬처럼 이어진다 (base→object, object→target). 행렬 곱은 순서를 바꾸면 결과가 달라진다.
- 역변환: `T_B_A = (T_A_B)⁻¹`. TCP 보정도 같은 원리다: `T_base_tcp = T_base_eef @ T_eef_tcp` 이므로 `T_base_eef = T_base_tcp @ (T_eef_tcp)⁻¹`.
- `tcp_calibration.py` 예시 (덱 입력 그대로, 직접 계산해 확인함):
  - 첫 줄 local `0 0 0.04 0 0 0`: 물체 좌표계의 z 방향으로 4 cm 떨어진 작업점.
  - 다음 줄 object `0.25 0.10 0.30 180 0 0`: 물체가 x축으로 180도 뒤집혀 있어 물체의 z는 world 아래쪽이다.
  - 결과: `0.25 0.10 0.26 180 0 0`. 0.30 + 0.04 = 0.34가 아니라 0.30 - 0.04 = 0.26이다.
- 입력은 XYZ intrinsic Euler(degree)이고 `q`로 끝낸다.

**왜 필요한가**
"카메라가 찾은 물체 자세"와 "물체의 어디를 잡을지"를 합쳐 로봇 목표를 만드는 계산이다. bin picking(4장)의 핵심이다.

**우리 작업에서**
`tcp_calibration.py`는 아직 안 해 봄. 같은 원리가 ee_6d의 TCP/EEF 보정과 12/07 "실제 비전 결과로 로봇 이동"에 그대로 쓰인다.

**확인 문제**

1. 위 예에서 결과 z가 0.34가 아니라 0.26인 이유는?

<details><summary>답 보기</summary>

local offset 0.04는 **물체 좌표계** 의 z 방향이다. 물체가 180도 뒤집혀 있어 그 z가 world 아래를 향하므로, world에서는 -0.04가 된다.

</details>

2. `T_base_object @ T_object_target`을 `T_object_target @ T_base_object`로 바꿔 쓰면?

<details><summary>답 보기</summary>

일반적으로 결과가 달라진다. 행렬 곱은 순서를 바꾸면 값이 바뀌고, 첨자 사슬(base→object→target)도 이어지지 않는다.

</details>

## 1.16 최종 실습과 보고 (슬라이드 20)

**핵심 개념**
- 목표는 "실행했다"가 아니라 **데이터 흐름, 성공 조건, 실패 지점을 설명** 하는 것이다.
- 과제: (1) T1 MoveIt fake, T2 Isaac Sim, T3 moveit2, T4 ee_6d.py를 띄워 `/target_pose`와 `/ik_done` 결과를 기록한다. (2) T3를 `sequence_sim_action_fix`로 바꿔 한 사이클의 상태 전이와 로그를 캡처한다. (3) 실패 사례와 토픽 연결 상태를 보고한다.
- 덱 메모: 외부에서 보고된 headless 테스트 성공은 덱 작성 중 독립 검증한 것이 아니다. 실제 하드웨어는 승인과 안전 검토 뒤에만 한다.

**왜 필요한가**
멘토님이 "왜 안 움직였나"를 물었을 때 로그와 근거로 답하려면 기록이 있어야 한다.

**우리 작업에서**
(1)은 T3를 moveit2_action으로 바꿔 해 봤다. (2)는 아직 안 해 봄.

**확인 문제**

1. 최종 체크 다섯 항목을 말해 보라.

<details><summary>답 보기</summary>

`/target_pose` 타입과 subscriber, `/joint_states` 정상 갱신, IK/계획/액션 성공, 중복 Pose와 busy 동작, 실패와 timeout 로그 기록.

</details>

---

# 2장. IsaacSim_setting_guide (슬라이드 17장)

덱의 내용: Isaac Sim 6.0.0 + Isaac Lab 3.0.0-beta2 기준의 예전 환경 설명(슬라이드 1\~5)과, STL 파일을 물리 속성이 있는 USD 물체로 만드는 GUI 절차(슬라이드 6\~17). 영어 덱이고 aarch64 경로를 쓴다.

## 2.1 왜 시뮬레이션이고, 각 구성 요소는 무엇을 하나 (슬라이드 1)

**핵심 개념**
- Ubuntu 24.04: 개발 운영체제. ROS 2 Jazzy가 공식 지원한다.
- ROS 2 Jazzy: 시뮬레이션, 제어 노드, 센서, 인식 모듈 사이의 통신. 관절 상태, 궤적, RGB 영상, depth 영상, point cloud를 주고받는다.
- Isaac Sim: 가상 로봇 환경. 물리, 충돌, RGB-D 카메라 시뮬레이션, ROS 2 연동, 합성 데이터 생성.
- Isaac Lab: Isaac Sim 위의 파이썬 프레임워크. 로봇과 환경 설정, 반복 실험 자동화, 합성 데이터(synthetic data, 시뮬레이션으로 만든 학습용 영상과 정답) 생성.

**왜 필요한가**
실제 하드웨어로 반복 실험하면 충돌, 파손 위험이 있고 셋업 시간이 든다. 파이프라인 대부분을 sim에서 먼저 검증한다.

**우리 작업에서**
이 구성을 그대로 썼고, 버전만 6.2/3.0으로 올렸다.

**확인 문제**

1. Isaac Sim과 Isaac Lab의 차이를 한 문장으로?

<details><summary>답 보기</summary>

Isaac Sim은 시뮬레이터 본체(물리, 렌더링, 센서, ROS 2 연동)이고, Isaac Lab은 그 위에서 실험과 데이터 생성을 파이썬으로 자동화하는 프레임워크다.

</details>

## 2.2 버전 짝 맞추기 (슬라이드 2, 3)

**핵심 개념**
- 이 덱의 짝은 Isaac Sim 6.0.0 + Isaac Lab `release/3.0.0-beta2` 브랜치다. 덱에 따르면 beta2는 Isaac Sim 6.0.0과 6.0.1을 공식 지원한다.
- **브랜치와 태그**: 브랜치는 커밋이 계속 쌓일 수 있는 움직이는 이름표이고, 태그(예: 3장의 `v6.2.0`, `v3.0.0`)는 한 시점에 고정된 이름표다.
- 설치 확인: Isaac Sim이 정상 실행되고 ROS 2 Bridge extension을 켤 수 있는지 본다.

**왜 필요한가**
Isaac Lab은 특정 Isaac Sim 버전의 API에 맞춰 만들어진다. 짝이 안 맞으면 import 오류나 동작 차이가 생긴다.

**우리 작업에서**
프로젝트를 Isaac Sim 6.0 / Isaac Lab 3.0-beta에서 6.2 / 3.0으로 포팅했다. 이 덱이 "포팅 전" 상태다.

> **확인 필요**: 어느 덱에도 "Isaac Lab 3.0.0이 Isaac Sim 6.2를 공식 지원한다"는 문장은 없다. 3장 가이드가 둘을 짝으로 쓰고 공식 설치 문서 링크를 달았으니, 공식 호환 표를 한 번 확인한다.

**확인 문제**

1. 한 달 뒤 같은 명령으로 다시 clone했다. 브랜치로 받은 경우와 태그로 받은 경우 무엇이 다를 수 있나?

<details><summary>답 보기</summary>

브랜치는 그동안 추가된 커밋이 들어와 내용이 바뀔 수 있다. 태그는 같은 시점에 고정돼 있어 내용이 같다. 재현이 중요하면 태그가 안전하다.

</details>

2. ROS 2 Bridge extension을 켤 수 있는지 확인하는 이유는?

<details><summary>답 보기</summary>

Isaac Sim이 ROS 2 토픽(예: `/joint_states`)을 주고받는 통로이기 때문이다. 안 켜지면 ROS 쪽 노드와 연결되지 않는다.

</details>

## 2.3 Conda 가상환경 (슬라이드 4)

**핵심 개념**
- **가상환경** 은 프로젝트마다 따로 쓰는 파이썬 상자다. 여기서는 Python 3.12 환경을 만든다.
- 순서: Miniconda 설치 → 환경 생성 → 활성화 → Isaac Lab clone → `./isaaclab.sh --install`.
- 덱은 설치 중 의존성 오류가 날 수 있으니 시스템에 맞게 조정하라고 적었다.

**왜 필요한가**
시스템 파이썬을 건드리지 않고 패키지 버전 충돌을 막는다.

**우리 작업에서**
6.2 설치(3장)에서는 conda가 선택 사항이었다. 설치 때 conda를 썼는지 내 기록으로 확인해 둔다.

> **확인 필요**: 환경 이름이 이 덱은 `isaac_env`, 3장 가이드는 `env_isaaclab`이다. 실제로 쓰는 이름을 확인한다.

**확인 문제**

1. conda 환경을 켠 채로 ROS 2 Jazzy 노드를 실행하면 왜 문제가 될 수 있나?

<details><summary>답 보기</summary>

ROS 2 Jazzy의 파이썬 패키지(rclpy 등)는 시스템 Python 3.12용으로 설치된다. conda를 켜면 `python3`가 conda 쪽 파이썬을 가리켜 패키지를 못 찾거나 다른 버전과 섞일 수 있다. 3장 가이드도 ROS 2 작업 전에 conda를 끄라고 한다.

</details>

## 2.4 `_isaac_sim` 링크와 테스트 실행 (슬라이드 5)

**핵심 개념**
- **심볼릭 링크** 는 다른 폴더를 가리키는 바로가기다. IsaacLab 폴더 안의 `_isaac_sim`이 Isaac Sim 빌드 결과 폴더를 가리킨다.
- 확인: `ls -l _isaac_sim`으로 가리키는 곳을 보고, `create_empty.py`를 실행해 창이 뜨면 연결 완료다.

**왜 필요한가**
Isaac Lab은 이 이름으로 Isaac Sim을 찾는다.

**우리 작업에서**
6.2로 포팅할 때 이 링크가 6.2 빌드를 가리키는지가 핵심 확인 지점이다 (3.6).

**확인 문제**

1. Isaac Sim 6.2를 빌드했는데 `_isaac_sim`이 여전히 6.0 빌드를 가리킨다면?

<details><summary>답 보기</summary>

Isaac Lab이 6.0 Isaac Sim으로 실행된다. 버전 짝이 안 맞아 오류가 나거나, 6.2에서 돌렸다고 생각한 실험이 실제로는 6.0에서 돈다.

</details>

## 2.5 STL 가져오기와 맨 위 Xform (슬라이드 6\~8)

**핵심 개념**
- **STL** 은 삼각형 면들의 좌표만 담은 3D 형상 파일이다. 색, 질량, **단위** 정보가 없다.
- **USD** 는 Pixar가 만든 장면 기술 형식이다. 장면(stage)은 **prim**(장면 속 요소)들의 나무 구조다. **Xform** 은 위치, 회전, 크기를 가진 prim으로 묶음 상자 역할을 한다.
- 절차: File → Import로 STL 불러오기 → 맨 위에 Xform을 만들어 STL을 넣기 → XYZRPY 값을 넣어 좌표 변환이 맞는지 확인.
- **단위**: STL 숫자에는 단위가 없다. Isaac Sim은 길이를 m 단위로 다루는 것이 기본이다 (Stage 속성 `metersPerUnit`으로 확인 가능). mm로 그린 모델은 0.001배 해야 한다. 예: 숫자 400 → 400 mm → 0.4 m.

**왜 필요한가**
제품(부품, 상자)이 시뮬레이션에 있어야 로봇이 집거나 피할 수 있다. 맨 위 Xform은 물체 전체를 한 덩어리로 옮기고 물리 속성을 붙이는 손잡이다.

**우리 작업에서**
crate STL(mm 단위)을 USD로 바꿨다.

> **확인 필요**: 슬라이드 8 "Enter X and Roll values in XYZRPY"가 어떤 값을 왜 넣는지 덱에 글로는 없다 (그림만 있다). STL이 위쪽 축을 다르게 쓰는 모델이라 roll을 돌리는 것인지 확인한다. 또 이 덱에는 mm → m 크기 조절 단계가 없다.

**확인 문제**

1. crate STL의 한 변이 숫자로 400이고 mm로 그린 모델이다. 크기 조절 없이 불러오면?

<details><summary>답 보기</summary>

m로 읽히면 한 변 400 m짜리 거대한 상자가 된다. 0.001배 해서 0.4 m로 맞춘다.

</details>

2. 메시를 바로 쓰지 않고 맨 위에 Xform을 따로 만드는 이유는?

<details><summary>답 보기</summary>

물체 전체를 한 묶음으로 옮기고 돌리며, rigid body와 질량을 한 곳에 붙이기 위해서다.

</details>

## 2.6 불필요한 prim 정리와 Rigid Body (슬라이드 9)

**핵심 개념**
- 맨 위 Xform만 남기고 World, Environment 같은 다른 prim은 지운다.
- **Rigid body(강체)** 는 모양이 변하지 않는 물체로 보고 중력, 충돌, 힘에 따라 움직이게 하는 물리 속성이다. 맨 위 Xform에 붙이면 아래 메시들이 한 덩어리로 움직인다.

**왜 필요한가**
rigid body가 없으면 물체는 고정된 장식이라 떨어지지도 밀리지도 않는다. 다른 prim을 지우는 이유는 덱에 없지만, 물체 파일에 물체만 남겨야 다른 장면에 넣을 때 바닥이나 조명 같은 것이 함께 딸려 오지 않는다고 이해하면 된다.

**우리 작업에서**
crate에 rigid body를 붙였다.

**확인 문제**

1. 메시 두 조각에 rigid body를 각각 따로 붙이면?

<details><summary>답 보기</summary>

두 조각이 따로 움직이는 별개의 물체가 된다. 한 덩어리로 움직이게 하려면 맨 위 Xform 하나에 붙인다.

</details>

## 2.7 Collider: Convex Hull과 Convex Decomposition (슬라이드 10, 11)

**핵심 개념**
- **Collider(충돌체)** 는 물리 엔진이 부딪힘을 계산할 때 쓰는 모양이다. 눈에 보이는 메시와 다를 수 있다. Mesh prim을 우클릭해 Apply Collider Preset으로 붙인다.
- **볼록(convex)**: 도형 안의 두 점을 이은 선분이 항상 도형 안에 있는 모양(공, 닫힌 상자). **오목**: 움푹 들어간 곳이 있는 모양(그릇, 위가 열린 상자).
- **Convex Hull**: 물체 전체를 볼록 껍질 하나로 감싼다. 단순하고 빠르다. 대신 움푹한 곳이 메워진다.
- **Convex Decomposition**: 물체를 여러 개의 볼록 조각으로 나눈다. 자세하고 정확하지만 조각이 많을수록 계산이 무겁다.
- Isaac Sim의 물리 엔진 **PhysX** 는 볼록한 모양끼리의 충돌을 빠르고 안정적으로 계산한다. 그래서 덱 표현대로 이 두 방식이 메시 충돌에 흔히 쓰인다.

**왜 필요한가**
충돌 모양이 틀리면 물체끼리 서로 뚫고 지나가거나, 빈 공간 위에 떠 있는 것처럼 보인다.

**우리 작업에서**
crate에 convex decomposition을 썼다. crate는 위가 열린 오목한 모양이라 convex hull을 쓰면 안이 꽉 찬 블록이 되어, 부품을 넣어도 상자 윗면에 얹힌다.

**확인 문제**

1. 위가 열린 상자에 convex hull을 쓰면 어떤 현상이 보이나?

<details><summary>답 보기</summary>

충돌체가 속이 꽉 찬 직육면체가 된다. 부품이 상자 안으로 들어가지 못하고 윗면 높이에 떠 있다.

</details>

2. 그러면 모든 물체에 convex decomposition을 쓰면 되나?

<details><summary>답 보기</summary>

조각 수만큼 계산이 늘어 시뮬레이션이 느려진다. 이미 볼록에 가까운 단순한 물체는 convex hull로 충분할 수 있다. 정확도와 속도를 맞바꾸는 선택이다.

</details>

## 2.8 Mass와 색 (슬라이드 12, 13)

**핵심 개념**
- 질량(Mass)은 맨 위 Xform에 넣는다. 단위는 1.0 = 1 kg, 그래서 0.02 = 20 g.
- 색은 DefaultMaterial → Albedo → Base Color에서 정한다. **Albedo** 는 조명 효과를 빼고 본 표면 고유의 색이다.

**왜 필요한가**
질량이 실제와 다르면 부딪혔을 때 밀려나는 정도가 달라진다. 너무 가벼우면 작은 충돌에도 쉽게 밀린다. 색과 재질은 비전 학습용 합성 데이터를 만들 때 영상에 그대로 나타난다 (4장의 sim-to-real 참고).

**우리 작업에서**
crate에 질량을 넣었다.

**확인 문제**

1. 부품 무게가 350 g이면 Mass 칸에 무엇을 넣나?

<details><summary>답 보기</summary>

0.35 (kg).

</details>

## 2.9 USD 저장과 Flatten (슬라이드 14\~17)

**핵심 개념**
- File → Save As로 `.usd` 저장. 덱은 Isaac Sim 6.0.0에 저장 문제가 있을 수 있어 스크립트 저장을 권한다.
- Window → Script Editor에서 현재 stage를 가져와 `stage.Flatten().Export(경로)`로 저장한다.
- **Flatten**: USD 장면은 여러 파일(layer)을 겹치고 다른 파일을 참조(reference)해서 만들 수 있다. Flatten은 그것들을 합친 최종 결과를 한 장으로 만든다. 다른 파일 없이 혼자 열리는 파일이 된다.
- 덱은 GUI 저장 파일과 스크립트 저장 파일의 크기가 다르다고 보여 주며, 6.0.0 문제 때문이라고 적었다.
- 마지막으로 Content 패널에서 저장한 파일을 다시 열어 제대로 로드되는지 확인한다.

**왜 필요한가**
저장 뒤 다시 열어 보지 않으면 깨진 파일을 모른 채 다음 단계(장면 조립, 데이터 생성)에 쓰게 된다.

**우리 작업에서**
crate USD를 저장하고 다시 여는 단계에 해당한다. 6.2에서 이 저장 문제가 있었는지는 기록하지 않았다면 다시 확인해 둔다.

> **확인 필요**: (1) 덱 스크립트 `Export("_")`의 `"_"`는 실제 저장 경로(예: `crate.usd`)로 바꿔야 하는 자리로 보인다. (2) 어느 쪽 파일이 더 크고 무엇이 빠지는지 덱에 설명이 없다. (3) 6.2에서도 같은 문제가 있는지 확인한다.

**확인 문제**

1. Flatten해서 저장한 파일의 장점은?

<details><summary>답 보기</summary>

참조하던 다른 파일 없이 혼자 열린다. 다른 폴더나 PC로 옮겨도 깨질 가능성이 줄어든다.

</details>

2. 저장한 뒤 꼭 할 확인은?

<details><summary>답 보기</summary>

Content 패널에서 다시 열어 모양, 위치, 충돌체, 질량이 그대로인지 본다.

</details>

---

# 3장. 통합설치가이드: Isaac Sim 6.2 + Isaac Lab 3.0 + ROS 2 Jazzy + Lite6 (슬라이드 17장)

이 장은 명령을 따라 치는 법이 아니라 **각 단계가 무엇을 위해 있고, 빠뜨리면 무엇이 깨지고, 어떻게 확인하는지** 를 정리한다. 이 덱에는 발표자 노트가 없다.

전체 그림:

```
Ubuntu 24.04 + Python 3.12 + GCC 11
 ├─ Isaac Sim 6.2.0 (소스 빌드)  ←  Isaac Lab 3.0.0 (_isaac_sim 링크로 연결)
 └─ ROS 2 Jazzy (apt 설치)
       └─ xarm_ros2 (jazzy 브랜치) → xacro → lite6.urdf → mesh 경로 수정
             → Isaac Sim URDF Importer → Lite6 USD
```

## 3.1 기준 환경과 CPU 아키텍처 (슬라이드 2, 8)

**핵심 개념 (무엇을 하는 단계)**
기준은 Ubuntu 24.04 LTS(코드명 Noble), Python 3.12.x, x86_64다. **아키텍처** 는 CPU 종류다. x86_64는 일반 PC, aarch64는 ARM 계열(덱 예: DGX Spark)이다. 아키텍처마다 설치 파일과 빌드 경로 이름이 다르다.

**왜 필요한가 (건너뛰면)**
다른 아키텍처용 설치 파일은 실행 자체가 안 된다. 빌드 경로(`linux-x86_64` 대 `linux-aarch64`)가 틀리면 환경변수와 링크가 빈 곳을 가리킨다.

**확인 방법**
`lsb_release -rs` → 24.04, `python3 --version` → 3.12.x, `uname -m` → x86_64 또는 aarch64.

**우리 작업에서**
설치 전체가 이 기준 위에서 이루어졌다.

> **확인 필요**: 2장 IsaacSim_setting_guide는 aarch64(Miniconda aarch64, `linux-aarch64/release`)이고 이 가이드는 x86_64다. 팀 PC가 어느 쪽인지, 두 덱이 서로 다른 기계를 위한 것인지 확인한다.

**확인 문제**

1. `uname -m` 결과가 aarch64다. 이 가이드에서 바꿔야 할 것은?

<details><summary>답 보기</summary>

Miniconda 설치 파일을 `Linux-aarch64.sh`로, Isaac Sim 빌드 경로를 `linux-aarch64/release`로 바꾸고, 추가 개발 패키지(python3.12-dev, libx11-dev 등)를 설치한다 (슬라이드 8).

</details>

## 3.2 GCC/G++ 11 준비 (슬라이드 2)

**핵심 개념 (무엇을 하는 단계)**
**컴파일러** 는 C/C++ 소스 코드를 실행 파일로 바꾸는 프로그램이다. Isaac Sim 소스 빌드에 쓰인다. `update-alternatives`는 여러 gcc 버전 가운데 `gcc` 명령이 어느 것을 가리킬지 정한다 (200은 우선순위). git, git-lfs, cmake, build-essential도 이때 함께 설치한다.

**왜 필요한가 (건너뛰면)**
Ubuntu 24.04의 기본 gcc는 13 계열이다. 덱은 11.x를 필수로 두었지만 이유는 적지 않았다. 일반적으로 빌드 도구와 미리 빌드된 의존 라이브러리가 특정 컴파일러 버전에 맞춰져 있어, 다른 버전으로 빌드하면 오류가 날 수 있다.

**확인 방법**
`gcc --version`, `g++ --version`이 11.x로 나온다.

**우리 작업에서**
Isaac Sim 6.2 소스 빌드 전에 했다.

> **확인 필요**: `update-alternatives`로 바꾸면 시스템 전체의 기본 gcc가 11이 된다. 이후 colcon으로 C++ ROS 패키지를 빌드할 때도 gcc 11이 쓰인다. 그대로 둬도 되는지, 빌드 뒤 되돌려야 하는지 확인한다.

**확인 문제**

1. `gcc --version`이 13.x로 나온다. 무엇을 의심하나?

<details><summary>답 보기</summary>

gcc-11이 설치되지 않았거나, update-alternatives 등록이 안 됐거나, 더 높은 우선순위의 다른 버전이 선택돼 있다.

</details>

## 3.3 Miniconda(선택)와 체크섬 (슬라이드 3)

**핵심 개념 (무엇을 하는 단계)**
개발용 Python 3.12 가상환경(`env_isaaclab`)을 만든다. 덱은 **Isaac Sim 소스 빌드에는 필수가 아니라고** 적었고, 이후 흐름은 `conda deactivate`로 돌아가 진행한다. **sha256sum** 은 파일 내용으로 계산한 지문이다. 공식 페이지 값과 같으면 파일이 깨지거나 바뀌지 않았다는 뜻이다.

**왜 필요한가 (건너뛰면)**
conda 자체는 건너뛰어도 빌드에 지장이 없다. 체크섬 비교를 건너뛰면 다운로드 중 깨졌거나 변조된 설치 파일을 모르고 실행할 수 있다.

**확인 방법**
환경 안에서 `python --version` → 3.12.x. 체크섬 값이 공식 값과 일치.

**우리 작업에서**
선택 단계다. 내가 conda를 썼는지 기록으로 확인해 둔다.

**확인 문제**

1. 체크섬을 비교하는 이유는?

<details><summary>답 보기</summary>

받은 설치 파일이 공식 파일과 똑같은지(손상, 변조가 없는지) 확인하기 위해서다. 설치 스크립트는 내 컴퓨터에서 실행되므로 중요하다.

</details>

## 3.4 Isaac Sim 소스 받기: 태그, 얕은 복제, submodule, Git LFS (슬라이드 4)

**핵심 개념 (무엇을 하는 단계)**
- `--branch v6.2.0`: 6.2.0 태그로 고정한다.
- `--depth 1`: 최신 커밋 하나만 받는다(얕은 복제). 용량과 시간이 준다.
- `--recursive`: 저장소 안에 들어 있는 다른 저장소(submodule)도 함께 받는다.
- **Git LFS**: 큰 파일(이미지, 바이너리 등)은 git에 "실제 파일을 가리키는 작은 텍스트(pointer)"만 두고 내용은 따로 보관한다. `git lfs install`은 이 컴퓨터에서 LFS를 켜고, `git lfs pull`은 실제 내용을 받는다. 반드시 저장소 안(`~/Simulation/IsaacSim`)에서 실행한다.

**왜 필요한가 (건너뛰면)**
LFS를 빠뜨리면 큰 파일 자리에 짧은 pointer 텍스트만 남아 빌드가 실패하거나 에셋이 깨진다. submodule을 빠뜨리면 필요한 하위 소스가 없어 빌드가 실패한다.

**확인 방법**
덱 체크리스트는 "IsaacSim 저장소에서 git lfs pull 실행"이다. 추가로 `git lfs ls-files`를 보면 `*` 표시는 내용을 받은 파일, `-` 표시는 pointer만 있는 파일이다.

**우리 작업에서**
Isaac Sim 6.2 소스 빌드 때 했다.

**확인 문제**

1. `git lfs pull`을 `~/Simulation`(저장소 바깥)에서 실행하면?

<details><summary>답 보기</summary>

그 폴더는 git 저장소가 아니라 동작하지 않고 오류가 난다. 덱이 "반드시 저장소 안에서"라고 강조한 이유다.

</details>

2. `--depth 1`의 단점은?

<details><summary>답 보기</summary>

과거 커밋 기록이 없어 이전 버전으로 되돌리거나 변경 이력을 볼 수 없다.

</details>

## 3.5 빌드, 환경변수, source와 실행의 차이 (슬라이드 5)

**핵심 개념 (무엇을 하는 단계)**
- `./build.sh`가 소스를 빌드해 `_build/linux-x86_64/release` 폴더를 만든다.
- `export ISAACSIM_PATH=...`, `ISAACSIM_PYTHON_EXE=...`로 빌드 결과 위치에 이름을 붙인다. export는 **그 터미널에서만** 유효하다.
- 실행 스크립트(`isaac-sim.sh`)는 `source`하지 않고 직접 실행한다. `source`는 스크립트를 **지금 셸 안에서** 돌린다. 스크립트가 바꾼 변수가 내 셸에 남고, 스크립트가 `exit`하면 내 터미널이 닫힌다. 직접 실행하면 별도 자식 프로세스에서 돈다.

**왜 필요한가 (건너뛰면)**
경로 변수가 틀리거나 비어 있으면 다음 단계의 링크와 실행이 모두 실패한다. 실행 스크립트를 source하면 내 셸이 오염되거나 닫힐 수 있다.

**확인 방법**
빌드 성공 메시지, release 폴더 생성, `ls "$ISAACSIM_PATH/isaac-sim.sh"`가 파일을 보여 주고, 실행하면 창이 뜬다. 다음 단계 전에 Isaac Sim을 종료한다.

**우리 작업에서**
Isaac Sim 6.2 소스 빌드와 첫 실행.

**확인 문제**

1. 새 터미널을 열었더니 `echo $ISAACSIM_PATH`가 비어 있다. 왜인가?

<details><summary>답 보기</summary>

export는 그 터미널(셸)에서만 유효하다. 새 터미널에서는 다시 설정해야 한다 (1.2의 ROS 설정과 같은 원리).

</details>

2. `setup.bash`는 source하는데 `isaac-sim.sh`는 source하면 안 되는 이유는?

<details><summary>답 보기</summary>

`setup.bash`는 내 셸에 환경변수를 심는 것이 목적이라 source해야 한다. `isaac-sim.sh`는 프로그램을 띄우는 실행 스크립트라 별도 프로세스로 돌려야 내 셸이 오염되지 않는다.

</details>

## 3.6 Isaac Lab 받기와 `_isaac_sim` 링크 (슬라이드 6)

**핵심 개념 (무엇을 하는 단계)**
Isaac Lab을 `v3.0.0` 태그로 `~/Simulation/IsaacLab`에 받고, `ln -sfn "$ISAACSIM_PATH" _isaac_sim`으로 빌드된 Isaac Sim을 연결한다. `-s`는 심볼릭 링크, `-f`는 이미 있으면 교체, `-n`은 기존 링크가 폴더를 가리켜도 그 안으로 들어가지 않고 링크 자체를 바꾸라는 뜻이다.

**왜 필요한가 (건너뛰면)**
링크가 없거나 틀리면 `isaaclab.sh`가 Isaac Sim의 파이썬과 라이브러리를 찾지 못한다.

**확인 방법**
`ls -l _isaac_sim/python.sh`가 파일을 보여 줘야 한다. 새 터미널이면 ISAACSIM_PATH를 다시 설정한다.

**우리 작업에서**
6.0 → 6.2 포팅의 핵심 지점이다. 링크가 6.2 release 폴더를 가리키는지 확인했어야 하는 곳이다.

**확인 문제**

1. `-n` 없이 `ln -sf`로 링크를 다시 만들면 어떤 일이 생길 수 있나?

<details><summary>답 보기</summary>

기존 `_isaac_sim`이 폴더를 가리키는 링크면, 그 폴더 **안에** 새 링크가 만들어지고 `_isaac_sim` 자체는 예전 대상을 계속 가리킨다. 포팅할 때 링크가 안 바뀐 줄 모르고 지나가기 쉽다.

</details>

## 3.7 Isaac Lab 설치와 동작 확인 (슬라이드 7)

**핵심 개념 (무엇을 하는 단계)**
`./isaaclab.sh -i`는 Isaac Lab 파이썬 패키지를 설치하고, `./isaaclab.sh -p 스크립트`는 지정한 파이썬 스크립트를 Isaac Sim 파이썬 환경으로 실행한다. 공식 예제 `create_empty.py`는 빈 장면을 띄운다.

**왜 필요한가 (건너뛰면)**
`-i` 없이 `-p`로 실행하면 Isaac Lab 모듈을 import하지 못한다.

**확인 방법**
Isaac Sim 창이 열리고 빈 검정 뷰포트가 보이면 성공이다.

**우리 작업에서**
Isaac Lab 3.0 설치 뒤 이 테스트를 했다. 1장 T2의 `lite6_motion_sim.py`도 같은 `-p`로 실행한다.

> **확인 필요**: 명령 끝의 `--viz kit`은 덱에 설명이 없다. 화면 표시 방식을 Kit(Isaac Sim 기본 창)로 고르는 옵션으로 보이지만, Isaac Lab 3.0 문서에서 정확한 뜻을 확인한다.

**확인 문제**

1. 창이 떴는데 화면이 검기만 하다. 실패인가?

<details><summary>답 보기</summary>

아니다. 빈 장면을 띄우는 예제라 검은 뷰포트가 정상이다. 덱의 검증 기준 그대로다.

</details>

## 3.8 ROS 2 시스템 준비: 로케일과 Universe (슬라이드 9)

**핵심 개념 (무엇을 하는 단계)**
**로케일** 은 언어와 문자 인코딩 설정이다. ROS 2 공식 설치 문서는 UTF-8 로케일을 요구한다. **Universe** 는 Ubuntu 커뮤니티가 관리하는 패키지 저장소로, ROS 2가 의존하는 패키지 일부가 여기에 있다. ROS 2 Jazzy는 시스템 Python 3.12로 작업하므로 conda는 꺼 둔다.

**왜 필요한가 (건너뛰면)**
Universe가 꺼져 있으면 의존 패키지를 apt가 찾지 못해 설치가 실패할 수 있다. conda를 켜 두면 2.3에서 본 파이썬 충돌이 생길 수 있다.

**확인 방법**
`locale` 출력에 UTF-8, `python3 --version` → 3.12.x.

**우리 작업에서**
ROS 2 Jazzy 설치 때 했다.

**확인 문제**

1. 로케일이 이미 `ko_KR.UTF-8`이다. `en_US.UTF-8`로 바꿔야 하나?

<details><summary>답 보기</summary>

아니다. 덱은 기존 설정이 UTF-8이면 유지해도 되고 필요할 때만 en_US.UTF-8을 적용하라고 적었다.

</details>

## 3.9 ROS 2 apt 저장소 등록 (슬라이드 10)

**핵심 개념 (무엇을 하는 단계)**
**apt** 는 Ubuntu 패키지 설치 도구다. **저장소(source)** 는 패키지를 내려받을 주소이고, **서명 키** 는 그 저장소의 패키지가 진짜인지 확인하는 열쇠다. 공식 `ros2-apt-source` 패키지가 둘을 한 번에 설정한다. 예전 apt-key 방식은 쓰지 않는다. Ubuntu 24.04의 코드명(VERSION_CODENAME)은 `noble`이어야 한다.

**왜 필요한가 (건너뛰면)**
저장소를 등록하지 않으면 `apt install ros-jazzy-desktop`이 "패키지를 찾을 수 없음"으로 실패한다.

**확인 방법**
dpkg 설치 뒤 `sudo apt update`가 오류 없이 ROS 저장소를 읽는다.

**우리 작업에서**
ROS 2 Jazzy 설치 때 했다.

**확인 문제**

1. 서명 키는 왜 필요한가?

<details><summary>답 보기</summary>

apt가 내려받은 패키지가 정말 ROS 저장소에서 온 것이고 중간에 바뀌지 않았는지 확인하기 위해서다.

</details>

## 3.10 ROS 2 Jazzy 설치와 talker/listener 확인 (슬라이드 11)

**핵심 개념 (무엇을 하는 단계)**
`ros-jazzy-desktop`은 ROS 2 본체와 RViz, 데모 등을 설치하고, `ros-dev-tools`는 colcon, rosdep 같은 개발 도구를 설치한다. `source /opt/ros/jazzy/setup.bash` 뒤 `echo $ROS_DISTRO` → jazzy, `ros2 pkg prefix rclpy`로 파이썬 라이브러리 위치를 확인한다. 마지막으로 C++ talker와 Python listener 데모를 두 터미널에 띄운다.

**왜 필요한가 (건너뛰면)**
talker/listener는 서로 다른 언어의 노드가 topic으로 통신하는지 보여 준다. C++과 파이썬 클라이언트 라이브러리, 통신 계층을 한 번에 확인한다. 이걸 건너뛰면 나중에 우리 노드가 안 될 때 설치 문제인지 코드 문제인지 가르기 어렵다.

**확인 방법**
talker 쪽 "Publishing", listener 쪽 "I heard"가 반복되면 정상이다.

**우리 작업에서**
ROS 2 Jazzy 설치 마지막에 했다.

**확인 문제**

1. talker는 "Publishing"을 찍는데 listener에 "I heard"가 안 나온다. 무엇을 의심하나?

<details><summary>답 보기</summary>

listener 터미널에서 setup.bash source를 빠뜨렸거나, 두 터미널의 ROS_DOMAIN_ID나 discovery 범위가 다르다.

</details>

## 3.11 Lite6 모델 준비의 흐름과 xarm_ros2 jazzy 브랜치 (슬라이드 12, 13)

**핵심 개념 (무엇을 하는 단계)**
- **URDF** 는 로봇의 링크(뼈대 조각), 조인트(관절), 메시(모양 파일), 관절 한계, 질량을 적은 XML 파일이다. **xacro** 는 URDF를 변수와 매크로로 짧게 쓰는 형식이고, 인자를 넣어 실행하면 URDF가 만들어진다.
- 흐름: ROS 2 Jazzy → xarm_ros2를 jazzy 브랜치로 clone → xacro로 URDF 생성 → mesh 경로 수정 → Isaac Sim URDF Importer → USD.
- `-b jazzy`로 ROS 배포판에 맞는 브랜치를 받는다. 기본 브랜치를 그대로 쓰지 않는다. `--recursive`로 submodule도 받는다.

**왜 필요한가 (건너뛰면)**
다른 배포판용 브랜치를 받으면 의존성과 API가 맞지 않아 빌드나 생성이 실패할 수 있다.

**확인 방법**
`ls xarm_ros2/xarm_description/urdf/`에 `xarm_device.urdf.xacro`가 보인다.

**우리 작업에서**
Lite6 URDF → USD 변환의 시작 단계다. 12/07 공장 로봇으로 바꿀 때도 같은 흐름을 그 로봇의 URDF로 반복하게 된다.

**확인 문제**

1. URDF와 USD의 차이는?

<details><summary>답 보기</summary>

URDF는 ROS가 쓰는 로봇 설명 형식(링크, 조인트, 메시 경로)이고, USD는 Isaac Sim이 쓰는 장면 형식(물리, 렌더링 정보를 포함한 전체 장면)이다. URDF Importer가 URDF를 USD로 바꾼다.

</details>

## 3.12 rosdep, colcon으로 xarm_description만 빌드 (슬라이드 14)

**핵심 개념 (무엇을 하는 단계)**
- **rosdep** 은 각 패키지의 `package.xml`에 적힌 의존성을 apt로 설치한다. `--ignore-src`는 워크스페이스에 소스가 이미 있는 패키지는 설치 대상에서 뺀다.
- **colcon** 은 ROS 2 빌드 도구다. `--packages-up-to xarm_description`은 이 패키지와 이것이 필요로 하는 워크스페이스 패키지만 빌드한다. URDF만 필요하므로 xArm 제어 패키지 전체를 빌드하지 않아 시간이 준다.
- 빌드 뒤 `source install/setup.bash`.

**왜 필요한가 (건너뛰면)**
빌드와 source를 하지 않으면 xacro가 `xarm_description` 패키지 위치를 찾지 못해 URDF 생성이 실패한다.

**확인 방법**
`ros2 pkg prefix xarm_description`이 설치 경로를 출력한다.

**우리 작업에서**
Lite6 URDF를 만들기 전에 했다.

**확인 문제**

1. `ros2 pkg prefix xarm_description`이 "Package not found"를 낸다. 원인 후보는?

<details><summary>답 보기</summary>

colcon 빌드가 실패했거나, 빌드 뒤 `install/setup.bash`를 source하지 않았다.

</details>

## 3.13 xacro로 Lite6 + 그리퍼 URDF 생성 (슬라이드 15)

**핵심 개념 (무엇을 하는 단계)**
`xarm_device.urdf.xacro`에 인자 `robot_type:=lite dof:=6 add_gripper:=true`를 넣어 `~/Simulation/robots/lite6/lite6.urdf`를 만든다. 덱은 `robot_type`이 `lite6`가 아니라 `lite`이고, `robot:=lite6`는 이 xacro에 정의된 인자가 아니라고 강조한다.

**왜 필요한가 (건너뛰면)**
인자를 틀리면 원하는 Lite6 + 그리퍼 모델이 나오지 않는다. 그리퍼가 빠진 URDF로 진행하면 pick 작업용 모델이 아니다.

**확인 방법**
`test -s 파일`: 파일이 있고 비어 있지 않으면 성공. 이후 importer에서 관절 6개와 그리퍼를 눈으로 확인(3.15).

**우리 작업에서**
Lite6 URDF → USD 변환 때 했다. 1장 T1의 `add_gripper:=true`와 같은 의미의 인자다.

**확인 문제**

1. `test -s`는 무엇을 확인하나?

<details><summary>답 보기</summary>

파일이 존재하고 크기가 0보다 큰지(비어 있지 않은지) 확인한다.

</details>

## 3.14 mesh 경로를 package://에서 file://로 (슬라이드 16)

**핵심 개념 (무엇을 하는 단계)**
`package://xarm_description/meshes/...`는 "ROS 패키지 xarm_description 폴더 기준" 주소다. ROS 도구는 패키지 위치를 찾아 이 주소를 풀 수 있지만, Isaac Sim의 URDF Importer는 그렇지 못할 수 있다. 그래서 출력 URDF 안의 이 문자열만 `file:///home/USER/Simulation/ros2_ws/...` 같은 절대 경로로 바꾼다. 원본 xacro와 저장소는 건드리지 않는다.

**왜 필요한가 (건너뛰면)**
메시 파일을 못 찾아 로봇이 흰색이거나 일부 모양이 빠진 채로 import된다 (3.15의 체크 항목).

**확인 방법**
`grep -n "package://" lite6.urdf` 결과가 없으면 남은 참조가 없다.

**우리 작업에서**
Lite6 URDF를 Isaac Sim에 넣기 전에 했다.

**확인 문제**

1. 이렇게 만든 `lite6.urdf`를 다른 사람 PC로 복사하면?

<details><summary>답 보기</summary>

`file:///home/(내 사용자 이름)/...` 경로가 그 PC에는 없어 메시가 깨질 수 있다. 그 PC에서 같은 절차로 다시 만드는 편이 낫다.

</details>

## 3.15 URDF Importer로 USD 만들기, Fix Base, self-collision (슬라이드 17)

**핵심 개념 (무엇을 하는 단계)**
- Isaac Sim에서 File > Import로 `lite6.urdf`를 고르고, USD 출력 위치와 **Fix Base** 를 설정한 뒤 import하고 USD로 저장한다. 이미 Isaac Sim이 떠 있으면 새로 띄우지 않고 그 창을 쓴다.
- **Articulation** 은 관절로 이어진 링크 묶음을 물리 엔진이 한 시스템으로 함께 푸는 구조다. Importer가 URDF를 articulation이 있는 USD로 바꾼다.
- **Fix Base** 는 로봇 바닥을 world에 고정한다. 테이블에 볼트로 박힌 로봇과 같다.
- 덱 유의 사항: URDF Import는 로봇 형상을 USD로 가져오는 작업일 뿐이다. ROS 2 구동과 컨트롤러 연결은 별도 단계다.
- **Self-collision** 은 같은 로봇의 링크끼리 서로 충돌 검사를 하는 설정이다. 꺼져 있으면 팔이 자기 몸을 통과해도 물리 엔진이 막지 않는다.

**왜 필요한가 (건너뛰면)**
Fix Base를 빠뜨리면 로봇이 중력에 쓰러지거나, 팔을 움직일 때 반동으로 몸통이 움직인다. 저장 뒤 다시 열어 보지 않으면 깨진 USD를 모른 채 쓰게 된다.

**확인 방법**
덱 최종 체크: 회전 관절 6개, Lite6 그리퍼 형상, 흰색이나 누락 메시 없음, root 고정과 위치, USD 저장 후 다시 열기.

**우리 작업에서**
Lite6 URDF → USD 변환을 했고, 그 USD로 ROS 2 관절 제어(별도 단계)를 했다. 그리고 USD에서 PhysX self-collision이 꺼져 있던 것을 찾아 켰다.

> **확인 필요**: 이 가이드의 import 설정과 최종 체크에는 self-collision 항목이 없는데, 우리 USD에서는 꺼져 있었다. importer 옵션에서 켤지, 만든 뒤 articulation 속성으로 켤지, 가이드에 항목을 추가할지 멘토님과 정한다. 또 관절로 바로 붙은 부모-자식 링크 쌍은 PhysX articulation이 보통 충돌 검사에서 빼지만, 메시가 겹치는 다른 링크 쌍이 있으면 켜는 순간 로봇이 떨리거나 튈 수 있다. 켠 뒤 가만히 둔 상태에서 떨림이 없는지 본다.

**확인 문제**

1. Fix Base를 끄고 import하면 어떤 일이 생기나?

<details><summary>답 보기</summary>

로봇 바닥이 고정되지 않아 중력에 쓰러지거나, 팔을 움직일 때 몸통이 따라 흔들린다.

</details>

2. Isaac Sim USD의 self-collision이 꺼져 있으면 MoveIt 계획도 자기 충돌을 무시하나?

<details><summary>답 보기</summary>

아니다. MoveIt은 자기 로봇 모델(URDF와 SRDF)로 따로 충돌 검사를 한다. PhysX self-collision은 Isaac Sim 물리 시뮬레이션 안의 설정이다. 둘은 별개다.

</details>

---

# 4장. AI_vision_proj_v4 (슬라이드 25장): 이번 주 핵심 자료

> 멘토님(비전 담당) 지시: "이번주까지는 위 피피티 공부하시고 모르는 거 질문해 주세요." 이 장을 가장 먼저, 가장 깊게 공부한다. 공부하면서 막히는 곳은 4.17 "멘토님께 드릴 질문 후보"에 바로 적어 두고, 이번 주 안에 여쭤본다.
>
> 다음 주 과제: 3D 카메라와 point cloud로 bin picking 물체를 인식하고 6D pose를 추정하는 알고리즘을 조사하고, 가능하면 GitHub 예제를 돌려 본다. 이 장의 어떤 개념이 그 바탕이 되는지는 4.11 끝 "다음 주 과제와 연결"에 정리했다.

덱 구성 (덱 날짜 2026.11.03):

| 목차 | 내용 | 슬라이드 | 이 장의 절 |
|---|---|---|---|
| 01 | 전용 git 저장소 만들기 | 3 | 4.1 |
| 02 | Vision 기초 개념: 용어, 이미징 센서와 문제점, Segmentation | 4\~10 | 4.2\~4.9 |
| 03 | Heuristics 기반 검출 (Side plate 문양 각도, Pump cover 구분 과제) | 11\~14 | 4.10 |
| 04 | Bin picking: 대상물, 인식 방법, 개발 절차, 동작 로직, 예시, 후처리, Tact time, Sim/Real | 15\~25 | 4.11\~4.16 |

## 4.0 먼저 전체 그림 (슬라이드 10, 17, 19, 21을 이어 붙인 것)

**핵심 개념**
덱 여러 장에 흩어진 흐름을 한 줄로 이으면 이렇다.

```
[촬영] RGBD 카메라 ──> RGB 영상 + Depth 영상
   │
[인식] instance segmentation ──> 물체별 mask N개
   │      mask로 그 물체의 point cloud만 잘라 냄
   │
[자세] 6D pose 추정 ──> N × 6DOF (카메라 기준)
   │      후처리: 중복 제거, ICP 보정, 대칭 정리, 타당성 검사, 순위
   │
[변환] hand-eye calibration 결과로 로봇 base 기준으로 바꿈
   │
[잡기] grasp 후보 N × M ──> 하나 선택 ──> 로봇 경로
          (pre-grip → grip → close → drop → open, N번 반복)
```

- 앞쪽 세 칸(촬영, 인식, 자세)이 이 덱의 중심이자 비전 팀이 "새 모델로 바꾸려는" 부분이다. 덱은 이 부분이 가장 오래 걸린다고 강조한다 (슬라이드 19).
- 마지막 칸(잡기)의 로봇 경로는 1장 MoveIt 흐름과 같은 종류의 일이다.

**왜 필요한가**
각 절을 읽을 때 "지금 이 그림의 어느 칸 이야기인가"를 알면 덱이 한 줄로 꿰어진다.

**우리 작업에서**
마지막 칸의 로봇 경로 부분(목표 자세 → IK → 궤적 실행)은 1장 흐름으로 sim에서 해 봤다. 앞쪽 칸들은 아직 안 해 봄.

**확인 문제**

1. 카메라가 준 6D pose를 로봇에 그대로 목표로 넣으면 왜 안 되나?

<details><summary>답 보기</summary>

pose가 카메라 기준이기 때문이다. 로봇은 자기 base 기준 좌표가 필요하므로, hand-eye calibration 결과로 좌표를 바꾼 뒤 써야 한다 (4.3).

</details>

2. 위 그림에서 "새 모델로 바꾸려는" 부분은 어디인가?

<details><summary>답 보기</summary>

인식(segmentation)과 자세(6D pose) 칸이다. 지금 흐름에서는 SAM6D와 Foundation Pose 자리이고, 덱은 이것을 새 segmentation 모델과 새 6D pose generator로 바꾸는 길(CAD 미사용 방식)도 제시한다 (슬라이드 17, 19).

</details>

## 4.1 전용 git 저장소 (슬라이드 3)

**핵심 개념**
"Bin Picking Project, AI Vision Part 전용 저장소"를 만드는 것이 첫 번째 할 일로 적혀 있다. git 저장소는 코드와 그 변경 이력을 보관하는 곳이다. 언제 무엇을 바꿨는지 기록이 남고, 예전 상태로 되돌릴 수 있다.

**왜 필요한가**
비전 실험은 코드, 설정, 학습 결과가 계속 바뀐다. 한 곳에 이력이 남아야 "어제 잘 되던 설정"으로 돌아가거나 팀원과 같은 코드를 쓸 수 있다.

**우리 작업에서**
아직 안 해 봄. 사내 자료와 데이터를 다루므로 저장소를 어디에(사내 비공개 위치) 둘지 먼저 여쭤본다 (4.17).

**확인 문제**

1. 학습용 영상 데이터를 코드 저장소에 같이 넣기 전에 생각할 것은?

<details><summary>답 보기</summary>

데이터가 크면 저장소가 무거워지고(3.4의 Git LFS 같은 방식이 필요해질 수 있다), 사내 데이터라 공개되면 안 된다. 어디에 어떻게 둘지 팀 규칙을 먼저 확인한다.

</details>

## 4.2 6DOF와 Pose, 4×4 행렬 (슬라이드 5)

**핵심 개념**
- **6DOF(6자유도)**: 3D 공간에서 물체가 놓인 상태를 정하는 값 6개. 위치 3개(x, y, z) + 회전 3개(roll, pitch, yaw). ee_6d.py에 넣던 6개 숫자와 같은 종류다.
- **Pose**: 위치 + 방향. "어디에, 어느 방향으로 놓였나". 덱은 보통 4×4 변환 행렬로 나타낸다고 적었다. 모양은 이렇다.

```
| r11 r12 r13  x |
| r21 r22 r23  y |
| r31 r32 r33  z |
|  0   0   0   1 |
```

  - 왼쪽 위 3×3은 회전이다. 첫째, 둘째, 셋째 열은 각각 물체의 x축, y축, z축이 기준 좌표계에서 가리키는 방향이다.
  - 오른쪽 열 (x, y, z)는 위치다. 맨 아래 줄 (0, 0, 0, 1)은 곱셈을 편하게 하려고 붙인 고정값이다.
  - 예: 물체가 카메라 기준 (0, 0, 0.5) m에 카메라와 같은 방향으로 놓였다면, 3×3 부분은 단위행렬(대각선만 1)이고 오른쪽 열은 (0, 0, 0.5)다.
  - 4×4로 쓰는 이유는 회전과 이동을 행렬 곱 한 번으로 이어 붙일 수 있어서다 (1.15의 `T_base_target = T_base_object @ T_object_target`).
  - 같은 회전을 Euler 각이나 quaternion으로도 나타낼 수 있다 (1.7). 모델마다 출력 형식이 다르니 변환 약속을 확인해야 한다.
- **6D pose estimation**: 영상에서 물체의 6DOF pose를 추정하는 것. 덱은 이것을 "본 과제의 핵심"이라고 적었다 (예: Foundation Pose, 6D pose generator).
- **N × 6DOF**: bin 안에서 찾은 N개 물체 각각의 pose 목록. 슬라이드 17, 19 흐름의 출력이다.

**왜 필요한가**
bin 속 부품은 비스듬히 기울어 쌓여 있다. 위치만 알면 그리퍼를 어느 방향으로 대야 할지 모른다. 방향까지 알아야 잡을 수 있다.

**우리 작업에서**
6DOF 목표를 ee_6d.py로 넣어 봤고, Euler와 quaternion 변환도 공부했다 (1.7). 영상에서 pose를 추정하는 일은 아직 안 해 봄. 다음 주 조사 과제는 4.11 끝 "다음 주 과제와 연결"을 본다.

**확인 문제**

1. 4×4 행렬의 오른쪽 열이 (0.1, -0.05, 0.6)이다. 무슨 뜻인가?

<details><summary>답 보기</summary>

기준 좌표계 원점에서 x로 0.1 m, y로 -0.05 m, z로 0.6 m 떨어진 곳에 물체(좌표계의 원점)가 있다는 뜻이다.

</details>

2. 회전 3×3의 셋째 열이 (0, 0, -1)이다. 물체의 z축은 어느 쪽을 향하나?

<details><summary>답 보기</summary>

기준 좌표계의 -z 방향이다. 기준 z가 위쪽이라면 물체 z축은 아래를 향한다 (1.6의 roll 180 자세와 같은 상황).

</details>

## 4.3 Hand-eye calibration과 카메라 좌표계 (슬라이드 5, 23)

**핵심 개념**
- 카메라가 주는 pose는 **카메라 기준** 이다. 카메라 좌표계는 흔히 렌즈가 보는 앞쪽이 z, 영상 오른쪽이 x, 아래쪽이 y다 (교과서와 OpenCV 관례). 로봇 base 좌표계(보통 위쪽이 z)와 축 방향부터 다르다.
- 로봇이 쓰려면 바꿔야 한다: `T_base_object = T_base_camera @ T_camera_object`.
- **Hand-eye calibration** 은 이 바꿈에 필요한 "카메라와 로봇의 위치 관계"를 미리 재 두는 일이다 (덱 슬라이드 5의 정의).
- 카메라 배치에 따라 재는 대상이 다르다 (슬라이드 23의 두 배치, 괄호는 교과서 용어).
  - 고정 카메라, bin 위 (eye-to-hand): `T_base_camera` 하나를 재 두면 계속 같다.
  - 손목 카메라 (eye-in-hand): 플랜지와 카메라 사이 `T_flange_camera`를 잰다. 촬영할 때마다 `T_base_camera = T_base_flange @ T_flange_camera`인데, `T_base_flange`는 그 순간 관절각으로 FK를 계산해 얻는다 (1.10).
- 오차는 거리만큼 커진다. 예(가정한 숫자): 물체가 카메라에서 0.6 m 떨어져 있고 calibration 회전 오차가 1도면, 위치 오차는 약 0.6 × 0.0175 ≈ 0.01 m, 즉 1 cm 정도다 (1도 ≈ 0.0175 rad, 작은 각에서 호의 길이 ≈ 반지름 × 각도).

**왜 필요한가**
비전이 아무리 정확해도 이 관계가 틀리면 로봇은 엉뚱한 곳으로 간다. 12/07 합격 기준("끝단이 목표 제품에 도달")이 이 값에 직접 걸려 있다.

**우리 작업에서**
아직 안 해 봄. 바탕이 되는 변환 합성(1.15)과 FK(1.10)는 공부했다.

**확인 문제**

1. 손목 카메라일 때 촬영 순간의 `T_base_camera`는 어떻게 구하나?

<details><summary>답 보기</summary>

촬영 순간의 관절각으로 FK를 계산해 `T_base_flange`를 얻고, hand-eye calibration으로 미리 잰 `T_flange_camera`를 곱한다: `T_base_camera = T_base_flange @ T_flange_camera`.

</details>

2. 카메라에서 0.6 m 떨어진 물체, calibration 회전 오차 1도. 위치 오차는 대략 얼마인가?

<details><summary>답 보기</summary>

약 1 cm. 0.6 m × 0.0175 rad ≈ 0.0105 m.

</details>

## 4.4 자주 쓰는 용어 (슬라이드 6)

**핵심 개념**

| 용어 | 뜻 |
|---|---|
| RGB / Depth / RGBD | RGB는 일반 컬러 영상, Depth는 픽셀마다 카메라까지의 거리, RGBD는 둘을 함께 주는 카메라나 영상 |
| Point cloud | depth 영상을 3D 점 (x, y, z)의 집합으로 바꾼 것. pose 추정과 충돌 검사에 쓴다 (4.5) |
| Detection(검출) | 물체 위치를 사각형 box로 찾기. "어디에, 몇 개?" |
| Segmentation(분할) | 픽셀 단위로 물체 영역(mask)을 구분하기 (4.9) |
| Grasp, Grasp generation | 그리퍼가 잡는 위치와 방향. 물체마다 후보 M개를 만들고 그중 하나를 고른다 |
| CAD 모델 | 부품의 3D 설계 파일. pose 추정과 grasp 생성의 기준 형상 |
| Inference(추론) | 학습이 끝난 모델에 새 영상을 넣어 결과를 얻기. 실시간 동작 시간에 포함된다 |
| Pretraining / Finetuning | 많은 sim 데이터로 먼저 학습하고, 적은 실제 데이터로 미세 조정 |
| Sim-to-Real gap | sim 영상과 실제 영상의 차이(조명, 노이즈, 반사) 때문에 실제에서 성능이 떨어지는 현상 |
| Tact time | 부품 1개를 처리(인식 → 집기 → 놓기)하는 평균 시간. 생산성 지표 (4.16) |

**왜 필요한가**
이 용어들이 덱 나머지 전체와 비전 회의에 계속 나온다. 특히 "N × M grasp"는 물체 N개마다 grasp 후보 M개, 즉 후보가 모두 N × M개라는 뜻이다.

**우리 작업에서**
아직 안 해 봄. Isaac Sim의 RGB-D 카메라 시뮬레이션은 2장 슬라이드 1에 언급만 되어 있다.

**확인 문제**

1. pretraining과 finetuning을 나누는 이유는?

<details><summary>답 보기</summary>

실제 데이터는 모으고 정답을 다는 비용이 커서 적다. sim으로 많은 데이터를 만들어 먼저 학습하고, 적은 실제 데이터로 실제 환경에 맞춘다. 일정상 11/30에 실제 데이터 약 50장으로 finetuning한다.

</details>

2. 물체 4개, 물체마다 grasp 후보 5개면 후보는 모두 몇 개이고, inference 시간은 왜 tact time에 들어가나?

<details><summary>답 보기</summary>

4 × 5 = 20개. inference는 실시간 동작 중에 촬영할 때마다 모델을 돌리는 시간이라, 부품 하나를 처리하는 시간에 그대로 더해진다.

</details>

## 4.5 Depth 영상에서 point cloud로 (슬라이드 6의 point cloud 정의를 풀어 쓴 것)

**핵심 개념**
- depth 영상은 픽셀 (u, v)마다 거리 Z 하나만 들고 있다. 이것을 3D 점 (X, Y, Z)로 바꾸려면 **카메라 내부 파라미터(intrinsics)** 가 필요하다: fx, fy(초점 거리를 픽셀 단위로 쓴 값), cx, cy(영상 중심 픽셀).
- 닮은 삼각형 비례식(교과서 핀홀 카메라 모델):
  - X = (u − cx) × Z ÷ fx
  - Y = (v − cy) × Z ÷ fy
- 예(가정한 숫자): fx = 600, cx = 320, 픽셀 u = 380, Z = 0.5 m이면 X = (380 − 320) × 0.5 ÷ 600 = 0.05 m. 영상 중심에서 오른쪽으로 60픽셀이면 0.5 m 앞에서는 5 cm 옆이라는 뜻이다.
- depth가 비어 있는(0인) 픽셀은 점이 만들어지지 않는다. 그래서 depth 구멍은 point cloud에서 "빈 자리"가 된다 (4.7).
- 이렇게 만든 점들은 **카메라 기준** 좌표다 (4.3).

**왜 필요한가**
pose 추정, ICP 정합, bin 바닥 제거, 충돌 검사가 모두 point cloud 위에서 이루어진다. 다음 주 조사할 알고리즘들의 입력이기도 하다.

**우리 작업에서**
아직 안 해 봄.

**확인 문제**

1. fx = 600, cx = 320, u = 260, Z = 0.6 m. X는?

<details><summary>답 보기</summary>

(260 − 320) × 0.6 ÷ 600 = −60 × 0.6 ÷ 600 = −0.06 m. 중심에서 왼쪽(−x)으로 6 cm.

</details>

2. 같은 픽셀 거리(중심에서 60픽셀)라도 Z가 두 배가 되면 X는 어떻게 되나?

<details><summary>답 보기</summary>

두 배가 된다. X는 Z에 비례한다. 멀리 있는 물체일수록 픽셀 하나가 차지하는 실제 길이가 커진다.

</details>

## 4.6 어떤 센서로 보나 (슬라이드 7)

**핵심 개념**
"어디에 있나"(RGB)와 "어떻게 놓였나"(Depth)가 모두 필요해서 주로 RGBD(3D) 카메라를 쓴다.

| 방식 | 원리 | 장점 | 한계 | 덱 예시 |
|---|---|---|---|---|
| 2D(RGB) | 일반 컬러 영상 | 저렴, 고해상도, 빠름, 학습 자료 풍부 | 깊이가 없어 쌓인 부품 높이, 기울기를 알기 어려움 | |
| Stereo | 카메라 2대의 시차로 거리 계산. Active stereo는 IR 패턴 추가 | 저렴, 비교적 빠름 | 무늬 없는 면, 반사 면에서 매칭 실패 → depth 구멍 | Intel RealSense D400 |
| Structured light | 프로젝터가 줄무늬를 쏘고 휘어진 모양으로 3D 계산 | 정밀, 산업용 bin picking에 많이 씀 | 여러 장 촬영 → 시간 증가, 촬영 중 정지, 금속 반사 영향 | Zivid, Photoneo |
| ToF | 빛이 갔다 돌아오는 시간으로 거리 측정 | 빠름(실시간), 소형 | 해상도, 정밀도 낮음, 다중 반사 오차 | Orbbec Femto |

원리를 조금 더 (교과서 수준):
- **Stereo 시차**: 손가락을 눈앞에 두고 한쪽 눈씩 감으면 손가락 위치가 달라 보인다. 그 차이(시차 d, 픽셀)는 가까울수록 크다. 거리 Z = f × B ÷ d (f: 초점 거리 픽셀값, B: 두 카메라 사이 거리).
  - 예(가정한 숫자): f = 600, B = 0.05 m이면 f × B = 30. Z = 0.5 m에서 d = 60픽셀, Z = 1.0 m에서 d = 30픽셀. 매칭이 1픽셀 틀리면 0.5 m에서는 약 0.8 cm, 1.0 m에서는 약 3.4 cm 틀린다. 멀어질수록 depth 오차가 빠르게 커진다.
- **ToF**: 거리 = 빛의 속도 × 왕복 시간 ÷ 2. 빛은 1초에 약 3억 m를 가므로, 1 m 거리의 왕복(2 m)은 약 6.7 나노초(10억분의 6.7초)밖에 안 걸린다. 그래서 아주 정밀한 시간 측정이 필요하고, 빛이 여러 번 튕겨 늦게 돌아오면(다중 반사) 거리가 틀린다.
- **Structured light**: 알려진 무늬를 쏘고 그 무늬가 물체 표면에서 얼마나 휘었는지로 모양을 계산한다. 무늬를 여러 장 바꿔 찍을수록 정밀하지만 시간이 든다.
- 덱 결론: 우리 부품은 광택 있는 금속이라 어떤 센서든 "반사"가 가장 큰 문제다.

**왜 필요한가**
센서 원리를 알아야 depth가 왜 비는지, 왜 멀수록 부정확한지, 왜 촬영이 오래 걸리는지를 설명할 수 있다. 다음 주 알고리즘 조사에서도 "어떤 카메라 데이터로 시험한 예제인가"를 봐야 한다.

**우리 작업에서**
아직 안 해 봄. 실제 셀 카메라가 어느 방식인지 여쭤볼 것 (4.17).

**확인 문제**

1. 무늬 없는 흰 벽을 passive stereo로 보면 어떻게 되나? active stereo는 어떻게 보완하나?

<details><summary>답 보기</summary>

두 영상에서 같은 점을 짝지을 단서가 없어 매칭이 실패하고 depth에 구멍이 생긴다. active stereo는 IR 패턴을 쏴 표면에 인공 무늬를 만들어 매칭을 돕는다.

</details>

2. 같은 stereo 카메라로 bin을 0.5 m에서 찍다가 1.0 m로 멀리했다. depth 정밀도는?

<details><summary>답 보기</summary>

나빠진다. 거리가 두 배면 시차가 절반이 되어, 같은 1픽셀 매칭 오차가 훨씬 큰 거리 오차가 된다 (위 예에서 약 0.8 cm → 약 3.4 cm).

</details>

## 4.7 금속 부품의 반사 문제 (슬라이드 8)

**핵심 개념**
- **확산 반사(무광 표면)**: 빛이 사방으로 퍼져 일부가 카메라에 들어온다 → depth 정상.
- **정반사(금속 표면)**: 거울처럼 "들어온 각도 = 나가는 각도"로 한 방향으로만 반사된다. 그 방향에 카메라가 없으면 빛이 안 들어와 depth 구멍이 생기고, 정면으로 반사되면 오히려 너무 밝아 과포화된다.
- 증상: depth 구멍, 튀는 점(노이즈), RGB 하이라이트 → segmentation과 pose 정확도가 떨어진다.
- 해결 다섯 갈래:
  1. 조명, 광학: 확산 조명(dome, diffuser), 편광 필터로 반사광 억제.
  2. 촬영 설정: 노출을 바꿔 여러 장 합성(HDR), 카메라를 살짝 기울여 정반사 피하기.
  3. 센서 선택: 금속 대응 모드가 있는 structured light 카메라 검토.
  4. 소프트웨어: depth 구멍 보간, depth completion(AI로 빈 depth 채우기), RGB 기반 segmentation으로 보완.
  5. 데이터: 반사와 구멍이 있는 실제 영상으로 finetuning, sim에서 반사 재질을 랜덤하게 바꿔 학습.
- 주의: HDR과 다중 패턴은 촬영 시간을 늘린다 → tact time과 맞바꾸는 관계 (4.16).

**왜 필요한가**
반사 문제를 모르면 "모델이 나쁘다"고 오해하기 쉽다. 실제로는 입력 depth가 비어 있는 경우가 많다.

**우리 작업에서**
아직 안 해 봄. 11/30 실제 영상 검증 때 직접 보게 된다.

**확인 문제**

1. 금속 부품 표면의 일부에서만 depth가 빈다. 왜 하필 일부인가?

<details><summary>답 보기</summary>

정반사는 "들어온 각도 = 나가는 각도"라서, 표면 기울기에 따라 반사광이 카메라를 빗나가는 곳과 들어오는 곳이 갈린다. 빗나가는 면에서는 구멍, 정면 반사되는 면에서는 과포화가 생긴다.

</details>

2. sim에서 반사 재질을 랜덤하게 바꿔 학습하는 이유는?

<details><summary>답 보기</summary>

실제 금속 반사는 조명과 각도마다 달라 sim 하나의 설정으로 똑같이 맞추기 어렵다. 다양한 반사를 보여 주면 모델이 특정 반사 모양에 덜 휘둘린다 (domain randomization의 한 예).

</details>

## 4.8 그 밖의 이미징 문제 (슬라이드 9)

**핵심 개념**

| 문제 | 원인 | 영향 | 해결 방향 |
|---|---|---|---|
| 가림(Occlusion), 그림자 | 부품끼리 겹침, 프로젝터와 카메라 시점 차이 | 물체 일부만 보임, 일부 depth 없음 | 카메라를 bin 위 수직 배치, 맨 위 부품부터, 일부만 보여도 인식하도록 학습 |
| 상호 반사 | 쌓인 금속 사이에서 빛이 여러 번 튕김 | 실제보다 깊거나 휜 depth | 센서 선택, 이상치 제거, CAD 정합(ICP)으로 보정 |
| 주변 조명 변화 | 공장 조명, 햇빛, 시간대, 로봇 팔 그림자 | RGB 밝기, 색 변화 → segmentation 저하 | 차광 커버, 전용 조명, 밝기/색 augmentation, 색 보정 |
| 경계, 어두운 면 | 경계에서 앞뒤 깊이가 섞임, 검은 면은 빛을 흡수 | 경계에 떠 있는 점(flying pixel), depth 누락 | edge 필터링, 노출 조정, mask 경계 안쪽 점만 사용 |
| Sim-to-Real 차이 | sim의 노이즈, 반사가 실제와 다름 | sim 학습 모델이 실제에서 성능 저하 | 센서 노이즈 모사, domain randomization, real 데이터 finetuning |

- **augmentation**: 학습 영상의 밝기, 색 등을 일부러 바꿔 데이터를 늘리는 것.
- **domain randomization**: sim에서 조명, 재질, 색, 카메라 위치 등을 일부러 넓게 흔들어 학습시키는 것. 실제 환경이 그 넓은 범위 안의 "하나"가 되게 하려는 생각이다.
- 덱 핵심 문장: RGB와 Depth는 약점이 다르다. RGB는 "어디에"(segmentation), Depth는 "어떻게 놓였나"(pose)에 쓰고 서로 보완한다.

**왜 필요한가**
공장에서 sim 결과를 확인할 때(12/14\~) 바로 부딪힐 문제들이다. 표의 "해결 방향" 다수가 후처리(4.15)와 데이터 전략(4.12)으로 이어진다.

**우리 작업에서**
아직 안 해 봄.

**확인 문제**

1. flying pixel이란 무엇이고 어떻게 줄이나?

<details><summary>답 보기</summary>

물체 경계에서 앞 물체와 뒤 배경의 깊이가 섞여, 실제로는 아무것도 없는 공중 위치에 찍힌 점이다. edge 필터링이나 mask 경계 안쪽 점만 쓰는 방법으로 줄인다.

</details>

2. 덱이 RGB와 Depth를 "서로 보완"한다고 한 이유는?

<details><summary>답 보기</summary>

약점이 다르기 때문이다. 금속 반사로 depth가 비어도 RGB에서는 물체 경계가 보일 수 있고, 조명 변화로 RGB 색이 바뀌어도 depth의 모양 정보는 그대로일 수 있다. 그래서 RGB는 영역 찾기, Depth는 자세 계산에 주로 쓴다.

</details>

## 4.9 Segmentation (슬라이드 10)

**핵심 개념**
- 단계별 비교:
  - Classification: 영상 전체에 라벨 하나("부품 있음"). 위치는 모른다.
  - Object detection: 물체마다 box. box 안에 다른 물체가 섞인다.
  - Semantic segmentation: 픽셀 단위로 부품/배경 구분. 같은 종류끼리는 구분하지 않는다.
  - **Instance segmentation**: 픽셀 단위 + 물체 하나하나 구분. bin picking에 필요하다.
- 파이프라인: RGBD 영상 → instance segmentation(N개 mask) → mask로 해당 부품의 point cloud만 추출 → 6D pose 추정(N × 6DOF) → grasp 생성.
- **mask** 는 영상과 같은 크기의 흑백 그림이다. 그 물체에 속한 픽셀은 1, 아니면 0. instance segmentation은 물체마다 mask 하나씩, N장을 낸다.
- **IoU(Intersection over Union)**: 두 영역이 얼마나 겹치는지 재는 값 = 겹친 넓이 ÷ 합친 넓이. 예: 넓이 100인 두 영역이 50만큼 겹치면 합친 넓이는 100 + 100 − 50 = 150, IoU = 50 ÷ 150 ≈ 0.33. 정답 mask와 비교해 성능을 재거나, 중복 결과를 지울 때(NMS, 4.15) 쓴다.
- SAM6D의 "SAM"은 Segment Anything Model이다 (segmentation 단계를 맡는다).

**왜 필요한가**
겹쳐 쌓인 같은 부품을 하나씩 분리해야 각각 집을 수 있다.

**우리 작업에서**
아직 안 해 봄. 11/23 sim 데이터 추출 때 mask 정답을 어떻게 뽑을지와 바로 연결된다.

**확인 문제**

1. 같은 부품 5개가 겹쳐 있다. semantic segmentation 결과로 집을 수 있나?

<details><summary>답 보기</summary>

어렵다. "부품" 영역이 한 덩어리로 나와 5개가 구분되지 않는다. instance segmentation이 필요하다.

</details>

2. pose를 추정하기 전에 mask로 point cloud를 잘라 내는 이유는? 그리고 두 mask의 IoU가 0.9라면 무엇을 의심하나?

<details><summary>답 보기</summary>

그 물체의 점만 남겨, 이웃 부품이나 bin 바닥 점 때문에 pose가 틀어지지 않게 하려고 잘라 낸다. 서로 다른 물체라면 IoU가 이렇게 높기 어렵다. 같은 물체를 두 번 찾은 중복 결과로 의심한다 (NMS로 하나만 남긴다).

</details>

## 4.10 Heuristics 기반 검출 (슬라이드 11\~14)

**핵심 개념**
- **Heuristic(휴리스틱)** 은 학습된 AI 대신 사람이 정한 규칙(밝기 임계값, 모양, 크기 비교, 대칭성 등)으로 판단하는 방법이다. 덱 표현: "AI 없이 규칙 기반 영상처리만으로 검출".
- **Side plate 예 (문양 회전 각도 추정, 슬라이드 12, 13)**. 덱에 적힌 단계와, 각 단계를 이렇게 이해하면 된다는 해석:
  1. 대칭인 hole 검출: 구멍은 모양(원)이 뚜렷하고 위치가 대칭이라 기준점으로 삼기 좋다.
  2. Hole 기준 양쪽 분할: 기준선 양쪽을 따로 떼어 비교할 준비를 한다.
  3. 그림자, 조명에 따른 색 보정: 한쪽만 그늘지면 양쪽 비교가 틀어지므로 먼저 밝기를 맞춘다.
  4. 양쪽 pixel 크기의 차이로 패턴과 비패턴 구분: 문양이 있는 쪽과 없는 쪽에서 세어지는 픽셀 양이 다르다는 점을 이용해 어느 쪽에 문양이 있는지 정하고, 그로부터 회전 각도를 낸다.
  - 단계 이름은 덱 그대로이고, 각 단계의 "이유"는 그림을 보고 한 해석이다. 특히 4번의 "pixel 크기"가 정확히 무엇을 센 값인지는 확인 필요.
- **인턴 과제 (슬라이드 14)**: Heuristics로 돌기 유무에 따라 중형과 대형 pump cover를 구분하는 알고리즘 개발.
- 과제를 풀 때의 일반적인 출발점 (덱에 없는 교과서 수준 아이디어, 정답이 아님):
  - 영상 조건부터 정한다: 같은 조명, 같은 카메라 거리. 조건이 흔들리면 규칙이 무너진다.
  - 부품 영역을 배경에서 분리한다: 밝기 이진화(threshold), 또는 depth가 있으면 높이로 분리.
  - 돌기 후보를 찾는다: 윤곽(contour) 모양, 작은 덩어리(blob) 크기, depth가 있으면 주변보다 튀어나온 높이.
  - 판정 규칙을 정하고, 여러 장으로 몇 장이나 맞는지 센다. 규칙의 임계값을 왜 그 값으로 정했는지 설명할 수 있어야 한다.
- 덱은 이 경험(hole 대칭 검출, 색 보정)이 나중에 bin picking 후처리(4.15)에서 바로 쓰인다고 적었다.
- 일반적인 장단점: 학습 데이터 없이 빨리 만들 수 있고, 왜 그렇게 판단했는지 설명하기 쉽다. 대신 조명, 위치 변화에 약하고 규칙을 손으로 조정해야 한다.

**왜 필요한가**
AI 출력도 결국 규칙으로 걸러야 하고(4.15), AI 없이 풀리는 문제는 더 단순하고 믿을 만하게 풀 수 있다.

**우리 작업에서**
아직 안 해 봄. 인턴 과제로 지정되어 있다.

**확인 문제**

1. heuristic 방식에서 그림자, 조명 색 보정이 특히 중요한 이유는?

<details><summary>답 보기</summary>

규칙이 밝기나 색의 고정 임계값에 기대는 경우가 많아, 그림자나 조명이 바뀌어 값이 달라지면 같은 규칙이 틀린 답을 낸다.

</details>

2. 돌기 유무를 RGB로만 볼 때와 depth도 쓸 때, 어느 쪽이 조명 변화에 덜 흔들릴 가능성이 큰가?

<details><summary>답 보기</summary>

depth를 쓰는 쪽이다. 돌기는 "높이 차이"라서 depth에 모양으로 나타나고, 밝기나 색 변화의 영향을 덜 받는다. 다만 금속 반사로 depth가 빌 수 있으니(4.7) 실제 영상으로 확인해야 한다.

</details>

## 4.11 Bin picking 인식의 두 방식: CAD 사용과 미사용 (슬라이드 15\~17)

**핵심 개념**
- 대상 부품은 5종이다 (슬라이드 16, 사진만 있음).
- **① CAD 사용**: RGBD → SAM6D → Foundation Pose → N × 6DOF → N × M grasp. CAD 파일은 SAM6D와 Foundation Pose가 쓰고, grasp는 CAD로 미리(offline) 만들어 둔다.
  - 덱 흐름상 SAM6D가 앞(물체 찾기, segmentation)을, Foundation Pose가 뒤(6D pose)를 맡는다. 두 모델 모두 공개 연구 모델이고, 학습 때 보지 못한 새 물체라도 CAD 모델을 주면 다룰 수 있게 만든 것이 공통 특징이다 (공개 논문 기준). 둘 사이에 정확히 무엇이 넘어가는지는 확인 필요.
- **② CAD 미사용**: RGBD → 새 segmentation 모델 → 새 6D pose generator → N × 6DOF → grasp generation. 추론 때 CAD가 필요 없다. 학습은 sim dataset pretraining → real dataset finetuning (4.12).
- **Offline grasp generation**: 실시간에 계산하지 않고, CAD로 잡을 후보를 미리 만들어 두었다가 실행 때는 고르기만 하는 방식이다. 물체 좌표계 기준 grasp 후보 `T_object_grasp`를 미리 만들어 두면, 실행 때 `T_base_object @ T_object_grasp`로 로봇 목표가 된다 (1.15와 같은 계산).
- 최종 output은 TBD(미정)다.

| | ① CAD 사용 | ② CAD 미사용 |
|---|---|---|
| 추론 때 필요한 것 | RGBD + 부품 CAD | RGBD만 |
| 덱의 모델 | SAM6D, Foundation Pose | 새 segmentation, 새 6D pose generator (탐색 중) |
| grasp | CAD로 미리 생성 | grasp generation |
| 학습 | 덱에 별도 학습 단계 없음 | sim pretraining → real finetuning |

**왜 필요한가**
CAD가 있으면 기준 형상으로 pose를 정밀하게 맞추고(ICP 등) grasp를 미리 만들 수 있다. CAD가 없거나 부품이 자주 바뀌는 현장이라면 영상만으로 인식하는 모델이 필요하다. 두 길을 다 알아야 어느 쪽으로 갈지 논의할 수 있다.

**우리 작업에서**
아직 안 해 봄.

**확인 문제**

1. 덱에 나온 CAD의 두 가지 쓰임은?

<details><summary>답 보기</summary>

pose 추정의 기준 형상(SAM6D, Foundation Pose, ICP 정합)과 grasp 후보를 미리 만드는 기준(offline grasp generation).

</details>

2. offline grasp 후보 `T_object_grasp`가 있고 비전이 `T_base_object`를 줬다. 로봇 목표는?

<details><summary>답 보기</summary>

`T_base_grasp = T_base_object @ T_object_grasp`. 1.15의 `tcp_calibration.py`와 같은 합성이다.

</details>

> **다음 주 과제와 연결**: 멘토님이 다음 주까지 "3D 카메라와 point cloud로 bin picking 물체를 인식하고 6D pose를 추정하는 알고리즘"을 조사하고, 가능하면 GitHub 예제를 돌려 보라고 하셨다. 그 조사는 이 덱의 다음 개념 위에 선다.
> - 출력 형식: 6DOF pose, 4×4 행렬, N × 6DOF, 카메라 기준인지 로봇 기준인지 (4.2, 4.3)
> - 입력: RGBD 또는 point cloud, depth → point cloud 변환과 카메라 내부 파라미터 (4.4, 4.5)
> - 인식 단계: instance segmentation → mask로 point cloud 자르기 (4.9)
> - 방식 구분: CAD 사용(SAM6D + Foundation Pose 같은 흐름)과 CAD 미사용 (이 절)
> - 보정과 후처리: ICP, RANSAC, 대칭 처리, 타당성 검사 (4.15)
> - 학습과 평가: sim pretraining, real finetuning, val test, ADD/ADD-S (4.12)
> - 현실 조건: 금속 반사, 가림, 같은 부품 여러 개, 추론 시간과 tact time (4.7, 4.8, 4.16)
>
> 알고리즘마다 같은 질문으로 비교표를 만들면 정리가 쉽다: 입력이 무엇인가(RGB, depth, point cloud), CAD가 필요한가, 같은 물체 여러 개를 한 번에 다루는가, 추론 시간과 필요한 GPU, 예제가 어떤 카메라 데이터로 되어 있는가, 라이선스(회사에서 써도 되는가).

## 4.12 모델 개발 절차, 데이터, 평가 (슬라이드 18, 24, 25)

**핵심 개념**
- 덱의 절차: 모델 탐색(새 segmentation, 6D pose generator) → 설치하고 테스트 → sim dataset 수집 → pretraining → val test(sim) → pretrained model을 real dataset으로 finetuning → val test(real).
- 특징: 같은 부품 여러 개를 동시에 인식해야 한다 (bin 안에 N개가 쌓여 있다). 공장에서 실제로 쓰는 부품으로 만든다.
- Sim은 Isaac Sim 환경(슬라이드 24), Real은 실제 로봇 셀(슬라이드 25)이다. 두 슬라이드는 사진만 있다.
- **sim dataset이 유리한 이유** (교과서 수준): sim에서는 물체를 어디에 어떤 자세로 놓았는지 프로그램이 이미 안다. 그래서 RGB, depth와 함께 정답 mask와 정답 6D pose를 사람 손 없이 정확하게, 원하는 만큼 뽑을 수 있다 (2장 슬라이드 1의 "synthetic data generation"). 실제 영상은 정답을 사람이 만들어야 해서 비싸다.
- **Validation(검증) test**: 학습에 쓰지 않은 데이터로 성능을 재는 것.
- **6D pose를 어떻게 채점하나** (교과서 수준, 덱에는 없음): 흔히 **ADD** 를 쓴다. CAD 모델의 점들을 정답 pose와 추정 pose로 각각 옮겨 놓고, 대응하는 점끼리 거리의 평균을 낸다. 흔히 물체 지름의 10% 이내면 맞았다고 본다. 대칭 물체는 "다르지만 똑같아 보이는" 자세가 여럿이라, 가장 가까운 점끼리 거리를 재는 **ADD-S** 를 쓴다 (4.15의 대칭 문제와 같은 뿌리).

**왜 필요한가**
일정 그대로다. 11/23 sim 데이터 추출 → 학습 → sim 검증, 11/30 실제 약 50장으로 finetuning → 실제 검증. 평가 방법을 알아야 "좋아졌다"를 숫자로 말할 수 있다.

**우리 작업에서**
아직 안 해 봄. 다만 Isaac Sim 셋업(로봇, 제품, crate, 그리퍼, 카메라)이 sim dataset을 만드는 바탕이 된다. 제품 STL을 USD로 만들 때 넣은 색과 재질(2.8)은 합성 영상에 그대로 나타난다.

**확인 문제**

1. val test를 학습에 쓴 데이터로 하면 어떻게 되나?

<details><summary>답 보기</summary>

모델이 이미 본 답을 다시 맞히는 셈이라 성능이 실제보다 좋게 나온다. 처음 보는 데이터에서의 성능을 알 수 없다.

</details>

2. 원통 모양 부품을 ADD로 채점하면 어떤 문제가 생기나?

<details><summary>답 보기</summary>

원통은 축을 따라 돌려도 똑같아 보여서, 추정이 사실상 맞아도 회전 각도가 정답 값과 다르면 ADD는 큰 오차로 계산한다. 그래서 대칭 물체는 ADD-S처럼 대칭을 고려한 채점을 쓴다.

</details>

## 4.13 층(layer)별 bin picking 동작 로직 (슬라이드 19)

**핵심 개념**
- Setup: offline grasp generation, bin 상태 확인, bin에 auto-focus.
- Real time: RGBD 영상 → Vision(SAM6D, Foundation Pose) → N × 6DOF → N × M grasp → 선택과 trajectory pruning → 로봇 경로: initial position → pre-grip position → (transform axes) → grip position → close → drop position → open.
- N번 반복하거나 실패할 때까지. Force sensor가 끝단 힘을 감시하고, CCTV가 drop 위치와 층에 물체가 남았는지 확인한다.
- 덱 강조: Vision 모듈을 대신할 새 모델 만들기가 가장 오래 걸린다.
- 1장 pick 시퀀스(1.12)와 짝: pre-grip ↔ pre-grasp, grip position ↔ DIVE, close ↔ GRASP, drop position ↔ GOAL, open ↔ DROP.

**왜 필요한가**
비전 결과가 실제 로봇 동작으로 이어지는 전체 순서다. 우리 sim 작업(MoveIt, 시퀀스)이 이 그림의 로봇 경로 부분에 해당한다.

**우리 작업에서**
로봇 경로 부분은 1장 흐름(MoveIt + fake controller)으로 일부 해 봤다. 비전과 grasp 선택은 아직 안 해 봄.

> **확인 필요**: 슬라이드 19에 "Grasp OPTION 2: CAD로 미리 생성한 grasp 사용"이 있는데 OPTION 1이 무엇인지 덱에 없다. "Transform axes"가 hand-eye 결과로 카메라 좌표를 로봇 좌표로 바꾸는 단계인지, "trajectory pruning"이 경로가 불가능하거나 충돌하는 grasp 후보를 쳐내는 단계인지도 덱에 설명이 없다.

**확인 문제**

1. Force sensor는 이 로직에서 무슨 일을 하나?

<details><summary>답 보기</summary>

끝단에 걸리는 힘을 감시한다. 슬라이드 23에 따르면 force sensor 이상은 다시 촬영할 조건 중 하나다 (예: 잡기 실패나 예상하지 못한 접촉).

</details>

2. 이 로직의 pre-grip position은 1장 시퀀스의 무엇과 같고, 왜 있나?

<details><summary>답 보기</summary>

1장의 pre-grasp(접근 위치)와 같다. 물체 바로 위 조금 떨어진 곳에 먼저 가서, 마지막 짧은 구간만 천천히 내려가 이웃 부품이나 bin과 부딪히지 않게 한다.

</details>

## 4.14 Detection + Pose 예시 화면 읽기 (슬라이드 20)

**핵심 개념**
- 빽빽한 bin에서 pick 대상 4개를 검출했다(4 picks, 4 confident). 번호는 pick 순서다.
- 각 대상에 3D bounding box, 중심점, 좌표축을 그린다. 색 관례는 x 빨강, y 초록, z 파랑이다 (RGB 순서 = xyz 순서. RViz와 Isaac Sim 화면도 같은 관례).
- 결과 표는 rank 순으로 정리된 수치(4행 × 30열)다.

**왜 필요한가**
비전 결과 화면을 보고 "축이 맞는지, 순서가 그럴듯한지"를 판단하는 기본기다.

**우리 작업에서**
비전 결과 화면은 아직 안 해 봄.

> **확인 필요**: 결과 표 30개 열이 무엇(pose, score, box 등)인지 덱에 없다.

**확인 문제**

1. 화면의 파란 축은 무엇이고, 부품 위에 그려진 파란 축이 bin 바닥 쪽을 향한다면 무엇을 확인해야 하나?

<details><summary>답 보기</summary>

z축이다. 물체 좌표계의 z를 어떻게 정의했는지(CAD 원점과 축)와 grasp 후보가 그 축을 기준으로 만들어졌는지 확인한다. 축 약속이 다르면 그리퍼가 반대 방향에서 접근할 수 있다.

</details>

## 4.15 후처리(Post-processing) (슬라이드 21)

**핵심 개념**
네트워크 출력(mask, 6DOF, score)에는 오검출과 노이즈가 섞인다. 규칙 기반으로 거르고 보정한다.
1. **Mask 정리**: 점수 낮은 결과 제거(threshold), 겹친 중복 결과 제거(**NMS**, Non-Maximum Suppression: IoU가 큰 결과들 중 점수가 가장 높은 것만 남김), 작은 조각과 구멍 정리(**morphology**: mask 경계를 조금 깎고(침식) 불리는(팽창) 연산), 너무 작게 보이는(많이 가려진) 부품 제외.
2. **Point cloud 정리**: mask 안 depth만 추출, 튀는 점 제거(outlier removal), bin 바닥과 벽 평면 제거(**RANSAC**), depth 구멍 보간.
   - RANSAC: 점 3개를 무작위로 뽑아 평면 하나를 만들고, 그 평면에 가까운 점이 몇 개인지 센다. 이것을 여러 번 반복해 가장 많은 점이 맞는 평면을 고른다. 튀는 점이 섞여 있어도 다수결로 버틸 수 있다.
3. **Pose 보정**: CAD와 point cloud 정합(**ICP**, Iterative Closest Point), 대칭 부품의 회전 각도 정리, 여러 후보 pose 중 점수 높은 것 선택.
   - ICP: CAD 점마다 가장 가까운 측정 점을 짝짓고, 짝 사이 거리가 줄도록 CAD를 조금 옮긴다. 이것을 거리가 더 줄지 않을 때까지 반복한다. **출발 자세가 충분히 가까워야** 맞는 답으로 수렴한다. 처음부터 많이 틀리면 엉뚱한 자리에 끼워 맞춰진다. 그래서 신경망이 대략의 pose를 주고 ICP가 미세 보정하는 순서다.
4. **타당성 검사**: bin 경계 안인가, 물리적으로 가능한 자세인가(공중, 바닥 아래 X), CAD를 영상에 투영하면 mask와 맞는가, 그리퍼 접근 때 충돌은 없는가.
5. **순위 결정**: 높이(맨 위 먼저), 노출 비율(덜 가려진 것), 신뢰도, 로봇 도달 용이성 → pick 순서(슬라이드 20의 번호).
- 대칭 부품 예(덱): 기어처럼 일정 각도마다 같은 모양이면 여러 각도가 모두 정답이다. 대칭을 고려해 각도를 하나로 정해야 grasp가 흔들리지 않는다.
- 덱 문장: 03의 Heuristics 경험(hole 대칭 검출, 색 보정)이 바로 이 단계에서 쓰인다.

**왜 필요한가**
AI 출력만으로는 로봇에 바로 넘길 수 없다. 중복, 노이즈, 불가능한 자세를 걸러야 안전하게 집는다.

**우리 작업에서**
아직 안 해 봄. "그리퍼 접근 시 충돌 검사"는 1장 MoveIt이 계획할 때 충돌을 고려하는 것과 연결된다. 11/23 "grasp 각도 결정"에 대칭 정리가 그대로 쓰인다.

**확인 문제**

1. 이빨 6개짜리 기어(예)는 몇 도마다 같은 모양인가? 이것이 pose 추정에서 왜 문제인가?

<details><summary>답 보기</summary>

360 ÷ 6 = 60도마다 같다. pose 추정이 10도, 70도, 130도 중 무엇을 내도 모두 "정답"이라 매번 다른 값이 나올 수 있고, 그대로 쓰면 grasp 방향이 흔들린다. 그래서 한 범위(예: 0\~60도)로 정리한다.

</details>

2. ICP만으로 pose를 처음부터 구하지 않고 신경망 결과 뒤에 붙이는 이유는?

<details><summary>답 보기</summary>

ICP는 가까운 점끼리 짝지어 조금씩 옮기는 방식이라 출발 자세가 정답에 가까워야 제대로 수렴한다. 신경망이 대략의 pose를 주면 ICP가 미세 보정한다. 출발이 많이 틀리면 엉뚱한 곳에 맞춰진다.

</details>

3. NMS가 없으면 무슨 일이 생기나?

<details><summary>답 보기</summary>

같은 부품에 결과가 여러 개 남아, 부품 개수를 틀리게 세거나 같은 부품을 두 번 집으려 한다.

</details>

## 4.16 이미징과 Tact time (슬라이드 22, 23)

**핵심 개념**
- **A. 매번 촬영**: 1회 촬영 → 1개 pick. **B. 한 번에 N개**: 1회 촬영 → N개 검출 → 연속 pick. **C. B + 파이프라이닝**: 고정 카메라라면 로봇이 place하는 동안 다음 촬영과 추론을 겹쳐 실행.
- 덱 그림의 막대 길이는 개념 설명용이다(실측 아님). 3개 pick이면 vision 처리가 3회에서 1회로 준다.
- GPU에서 N개 pose와 grasp를 한꺼번에(batch) 계산하면 1개씩 N번보다 빠르다.
- 설계 포인트 네 가지:
  1. **pick 순서**: 먼저 집은 부품이 이웃을 건드리면 나머지 pose가 틀어진다. 맨 위, 접촉이 적은 것부터, 서로 떨어진 부품을 연달아.
  2. **다시 촬영할 때**: 매번이 아니라 grasp 실패, force sensor 이상, 집은 부품 주변의 후보, 남은 후보 없음일 때.
  3. **카메라 배치**: 고정 카메라는 로봇이 bin 밖에 있을 때 촬영하고 이동 중에 처리할 수 있다. 손목 카메라는 촬영 위치로 가서 멈춰야 하므로 촬영 횟수를 줄이는 것이 더 중요하다.
  4. **품질과 시간**: HDR, 다중 패턴은 depth 품질을 올리지만 시간이 늘어난다. 한 번 잘 찍고 여러 개를 처리하면 그 비용을 나눠 낼 수 있다. ROI(관심 영역)만 처리해 시간을 줄인다.

**왜 필요한가**
공장에서는 "잘 집는가"만큼 "얼마나 빨리 집는가"가 중요하다. 다음 주 알고리즘 조사에서도 추론 시간이 비교 항목이 된다.

**우리 작업에서**
아직 안 해 봄.

**확인 문제**

1. (덱 값이 아닌 연습용 가정) 촬영과 추론에 2초, pick and place 1개에 5초가 걸린다. 부품 3개를 A 방식과 B 방식으로 처리하면 총 몇 초인가?

<details><summary>답 보기</summary>

A: 3 × (2 + 5) = 21초. B: 2 + 3 × 5 = 17초. 촬영과 추론 횟수가 줄어든 만큼 빨라진다.

</details>

2. B 방식의 위험과 덱이 제시한 대응은?

<details><summary>답 보기</summary>

첫 부품을 집으면서 이웃 부품을 건드리면 남은 pose가 틀어진다. 대응은 pick 순서를 잘 정하고(맨 위, 접촉 적은 것, 서로 떨어진 것), grasp 실패나 force 이상 같은 조건에서만 다시 촬영하는 것이다.

</details>

## 4.17 멘토님께 드릴 질문 후보

이번 주 안에 여쭤볼 목록이다. 공부하면서 더 막힌 곳이 있으면 같은 형식(슬라이드 번호 + 질문)으로 더한다. [확인]은 덱 내용을 분명히 하려는 질문, [다음 단계]는 앞으로 할 일을 위한 질문이다.

1. [슬라이드 3, 다음 단계] 전용 git 저장소는 제가 만들면 될까요? 사내 저장소 위치와 이름 규칙이 있는지, 학습 데이터(영상)는 저장소와 따로 두어야 하는지 알려 주실 수 있을까요?
2. [슬라이드 5, 23, 확인] 실제 셀 카메라는 bin 위 고정인가요, 손목 장착인가요? hand-eye calibration은 이미 되어 있나요, 아니면 저희가 해야 하나요?
3. [슬라이드 7, 다음 단계] 실제 셀에서 쓰는 3D 카메라는 stereo, structured light, ToF 중 어느 방식이고 모델명이 무엇인가요? 다음 주 알고리즘 조사 때 그 카메라의 출력 형식(depth 해상도, point cloud)에 맞는 예제를 고르고 싶습니다.
4. [슬라이드 8, 확인] 금속 반사 대응 다섯 가지 중 현재 셀에 이미 적용된 것(확산 조명, 편광 필터, HDR 등)이 있나요?
5. [슬라이드 13, 확인] Side plate 검출의 "양쪽 pixel 크기의 차이"는 어떤 픽셀을 센 값인가요? 예를 들어 이진화 뒤 밝은 픽셀 수인가요?
6. [슬라이드 14, 다음 단계] Pump cover 과제의 입력 영상은 실제 사진인가요, sim 영상인가요? RGB만 써야 하나요, depth도 써도 되나요? 목표 정확도나 마감이 있을까요?
7. [슬라이드 17, 다음 단계] CAD 사용 방식과 CAD 미사용 방식 중 다음 주 조사는 어느 쪽에 비중을 두면 될까요? output TBD는 무엇이 정해지면 결정되나요?
8. [슬라이드 17, 19, 확인] SAM6D가 Foundation Pose에 넘기는 것은 mask인가요, 초기 pose인가요? 또 슬라이드 19의 "Grasp OPTION 2"가 CAD 기반 offline grasp라면 OPTION 1은 무엇인가요?
9. [슬라이드 18, 24, 다음 단계] Isaac Sim에서 sim dataset을 만들 때 어떤 정답(mask, 6D pose, depth)을 어떤 형식으로 저장하나요? 맞춰야 할 데이터셋 형식(예: 6D pose 벤치마크에서 쓰는 BOP 형식)이 정해져 있나요?
10. [슬라이드 18, 다음 단계] 11/30 finetuning에 쓸 실제 데이터 약 50장의 정답 라벨(mask, pose)은 어떤 방법으로 만들 계획인가요?
11. [슬라이드 20, 21, 확인] 결과 표 30개 열에는 어떤 값이 들어가나요? pick 순위는 높이, 노출 비율, 신뢰도, 도달 용이성을 어떻게 섞어서 정하나요?
12. [슬라이드 22, 23, 다음 단계] 목표 tact time이 정해져 있나요? 조사할 알고리즘의 추론 시간은 어느 정도까지 허용되고, 사용할 수 있는 GPU 사양은 무엇인가요?

---

# 마무리: 멘토님이 물어볼 만한 질문 10개

1. bin picking에 왜 instance segmentation이 필요하고, 그 결과를 6D pose 추정에 어떻게 쓰나?

<details><summary>답 보기</summary>

bin 안에는 같은 부품 여러 개가 겹쳐 쌓여 있어서, 물체 하나하나를 픽셀 단위로 나눠야 각각 집을 수 있다. semantic segmentation은 같은 종류를 한 덩어리로 칠해서 부족하다. instance segmentation이 낸 mask N장으로 각 부품의 point cloud만 잘라 내고, 그것으로 6D pose를 추정해 N × 6DOF를 만든다. 자른 덕분에 이웃 부품이나 bin 바닥 점에 pose가 흔들리지 않는다.

</details>

2. 금속 부품에서 depth가 비는 이유와 대응 방법은?

<details><summary>답 보기</summary>

금속은 거울처럼 정반사해서 빛이 한 방향으로만 튕긴다. 그 방향에 카메라가 없으면 빛이 안 들어와 depth 구멍이 생기고, 정면 반사면 과포화된다. 대응은 다섯 갈래다: 확산 조명과 편광 필터, HDR이나 카메라 기울이기, 금속 대응 센서, depth 보간과 RGB segmentation 보완, 반사 영상으로 finetuning과 sim 재질 랜덤화. HDR과 다중 패턴은 촬영 시간을 늘려 tact time과 맞바꾼다.

</details>

3. CAD 사용 방식과 CAD 미사용 방식은 무엇이 다르고, sim 데이터는 어디에 쓰이나?

<details><summary>답 보기</summary>

CAD 사용 방식(SAM6D + Foundation Pose)은 부품 CAD를 기준 형상으로 써서 pose를 맞추고 grasp도 CAD로 미리 만든다. CAD 미사용 방식은 RGBD만으로 새 segmentation과 6D pose generator가 인식하고, 추론 때 CAD가 필요 없다. 이 방식은 sim에서 정답이 자동으로 붙은 데이터를 많이 만들어 pretraining하고, 적은 실제 데이터로 finetuning한다.

</details>

4. ee_6d.py를 실행했는데 로봇이 안 움직인다. 어디부터 보겠나?

<details><summary>답 보기</summary>

통신 → IK → 계획 → 실행 순서로 본다. (1) 모든 터미널의 source와 `ROS_DOMAIN_ID=87`, LOCALHOST 설정이 같은지. (2) `ros2 topic info /target_pose -v`로 T3 subscriber가 붙었는지, echo로 Pose가 오는지. (3) `/joint_states`가 들어오는지 (없으면 IK seed가 없어 목표를 거부한다). (4) `compute_ik`와 MoveGroup이 있는지. (5) FollowJointTrajectory 서버와 결과, `/ik_done`.

</details>

5. 우리 시스템에서 topic, service, action은 각각 어디에 쓰였나?

<details><summary>답 보기</summary>

topic: `/target_pose`(목표 명령), `/joint_states`(관절 상태). service: `compute_ik`(현재 관절을 seed로 IK 요청). action: MoveGroup(계획), FollowJointTrajectory(궤적 실행과 결과). 실행처럼 오래 걸리고 결과가 필요한 일은 action, 즉시 답이 나오는 계산은 service, 던지기만 하면 되는 값은 topic이다.

</details>

6. intrinsic과 extrinsic Euler는 무엇이 다르고, ee_6d.py는 어느 쪽인가? 왜 (180, 0, 0)에서는 차이가 안 보이나?

<details><summary>답 보기</summary>

extrinsic은 매번 world의 고정 축으로, intrinsic은 매번 방금 돌아간 물체 자신의 축으로 돈다. ee_6d.py는 SciPy 대문자 `'XYZ'`라 intrinsic이다. 0이 아닌 각이 하나뿐이면 첫 회전 뒤에 더 돌 것이 없어 두 방식 결과가 같다. (180, 0, 45)처럼 두 축 이상이면 다르다. 이 예에서는 끝단 z가 뒤집혀 아래를 보므로 intrinsic yaw 45도는 world 기준 -45도가 되어 extrinsic과 90도 차이 난다. ROS 관례(REP 103)의 rpy는 고정축 기준이라 팀 약속을 확인해야 한다.

</details>

7. 이 구성에서 fake controller와 Isaac Sim은 각각 무슨 일을 하나? 실제 로봇으로 가면 무엇이 바뀌나?

<details><summary>답 보기</summary>

fake controller는 받은 궤적을 완벽히 따랐다고 가정하고 `/joint_states`를 내보낸다. 덱 기준 Isaac Sim은 그 `/joint_states`를 반영해 보여 주는 시각화 역할이다. 실제 로봇으로 가면 fake controller 자리에 실제 드라이버와 컨트롤러가 들어가고, 추종 오차, 지연, 안전 정지가 생긴다. 덱은 별도 드라이버와 안전 검증, 승인 뒤에만 하라고 한다. 다른 기종은 URDF, 드라이버, 컨트롤러, 안전 조건을 따로 검증한다.

</details>

8. USD에서 PhysX self-collision이 꺼져 있으면 무엇이 문제인가? MoveIt 충돌 검사와는 어떻게 다른가?

<details><summary>답 보기</summary>

꺼져 있으면 Isaac Sim 물리 안에서 팔 링크가 서로 통과해도 막히지 않아, 실제로는 불가능한 자세가 sim에서 "된다"고 보일 수 있다. 그래서 켰다. (내가 실제로 어떻게 발견하고 어디서 켰는지는 내 말로 덧붙인다.) MoveIt은 URDF와 SRDF로 자기 충돌 검사를 따로 하므로 PhysX 설정과 별개다. 다만 지금 구성처럼 Isaac Sim이 `/joint_states`를 그대로 반영하는 구조라면 PhysX 충돌이 실행 결과에 어떻게 반영되는지는 멘토님과 확인할 부분이다. 켠 뒤에는 겹친 링크 쌍 때문에 로봇이 떨리지 않는지도 본다.

</details>

9. crate USD를 만들 때 rigid body, collider, mass를 어디에 왜 붙였나? 단위는?

<details><summary>답 보기</summary>

rigid body와 mass는 맨 위 Xform에 붙여 crate 전체가 한 덩어리로 움직이게 했다. collider는 모양이 있는 Mesh prim에 붙였고, crate가 위가 열린 오목한 모양이라 convex decomposition을 썼다. convex hull이면 안이 메워져 부품이 상자 안으로 못 들어간다. STL은 단위가 없고 mm로 그려진 모델이라 Isaac Sim의 m 단위에 맞게 0.001배로 맞춰야 한다. 질량은 1.0 = 1 kg (0.02 = 20 g).

</details>

10. Isaac Sim 6.0 / Isaac Lab 3.0-beta2에서 6.2 / 3.0으로 포팅할 때 무엇을 확인했나?

<details><summary>답 보기</summary>

(1) 버전 짝: 태그 `v6.2.0`과 `v3.0.0`으로 고정. (2) Isaac Sim 소스 빌드 조건: GCC 11, git lfs pull. (3) `ISAACSIM_PATH`가 6.2 release 폴더를 가리키는지. (4) `_isaac_sim` 링크가 6.2 빌드를 가리키는지 (`ln -sfn`, `ls -l _isaac_sim/python.sh`). (5) `create_empty.py`로 동작 확인. (6) 스크립트 안의 경로(`~/IsaacLab`과 `~/Simulation/IsaacLab` 차이)와 aarch64/x86_64 경로 차이. (7) 저장한 USD를 6.2에서 다시 열어 확인. 코드 API가 바뀐 부분은 덱에 없으니 내가 실제로 고친 내용을 기록 기준으로 덧붙인다.

</details>

---

# 확인 필요 모음 (멘토님께 가져갈 목록)

AI_vision_proj_v4 관련은 4.17 질문 후보에도 들어 있다.

1. AI 덱: Grasp OPTION 1, "Transform axes"와 "trajectory pruning"의 뜻. (4.13)
2. AI 덱: 결과 표 30열의 내용. (4.14)
3. AI 덱: SAM6D와 Foundation Pose 사이에 넘어가는 것, Side plate의 "pixel 크기" 정의. (4.11, 4.10)
4. Isaac Sim 카메라 설정 절차가 어느 덱에도 없음. (일정표, 4.17)
5. ee_6d.py의 intrinsic `'XYZ'`가 팀 약속인지 (ROS REP 103 관례는 고정축 `'xyz'`). (1.7)
6. 내가 쓴 `moveit2_action`이 `plan_only` 기본값에 따라 "계획만 + FJT 실행"인지 "MoveGroup이 계획과 실행"인지. (1.11)
7. `/ik_done` 실제 토픽 이름, `/target_pose`의 기준 좌표계. (1.4)
8. `motion.py`의 역할 (슬라이드 11에만 등장). (1.9)
9. `eef_target_from_tcp`의 오프셋 값이 0.0836 m와 같은지. (1.10)
10. Isaac Lab 경로: 1장 덱 `~/IsaacLab` 대 설치가이드 `~/Simulation/IsaacLab`. (1.3)
11. 아키텍처: setting_guide는 aarch64, 통합설치가이드는 x86_64. conda 환경 이름도 다름. (2.3, 3.1)
12. Isaac Lab 3.0.0과 Isaac Sim 6.2의 공식 호환 여부. (2.2)
13. STL 가져오기의 "X, Roll 값" 의미와 mm → m 크기 조절 단계가 덱에 없음. (2.5)
14. `Export("_")`의 경로 자리, GUI/스크립트 저장 크기 차이의 원인, 6.2에서도 생기는지. (2.9)
15. update-alternatives로 gcc 11을 시스템 기본으로 둬도 되는지. (3.2)
16. `--viz kit` 옵션의 정확한 뜻. (3.7)
17. self-collision 설정이 설치가이드에 없음. 어디서 켤지, 가이드에 추가할지. (3.15)

# 관련 레슨 (공부 사이트)

- [object-pose](https://gawbi.github.io/robotics-roadmap/#/p/object-pose): 6D pose 추정, ICP, ADD (4.2, 4.11, 4.12, 4.15)
- [object-detection](https://gawbi.github.io/robotics-roadmap/#/p/object-detection): detection, segmentation, IoU, NMS (4.9, 4.15)
- [camera-geometry](https://gawbi.github.io/robotics-roadmap/#/p/camera-geometry): RGBD, depth → point cloud, 센서 원리 (4.4\~4.6)
- [hand-eye-calibration](https://gawbi.github.io/robotics-roadmap/#/p/hand-eye-calibration): 카메라와 로봇 좌표 연결 (4.3)
- [grasping](https://gawbi.github.io/robotics-roadmap/#/p/grasping): grasp 생성과 선택 (4.11, 4.13)
- [classical-pick](https://gawbi.github.io/robotics-roadmap/#/p/classical-pick): pick 시퀀스 (1.12, 4.13)
- [transforms](https://gawbi.github.io/robotics-roadmap/#/p/transforms): 4×4 변환 합성, TCP 보정 (1.15, 4.2, 4.3)
- [euler-conventions](https://gawbi.github.io/robotics-roadmap/#/p/euler-conventions): intrinsic과 extrinsic (1.7)
- [ros2-basics](https://gawbi.github.io/robotics-roadmap/#/p/ros2-basics): topic, service, action, source, domain (1.2\~1.8, 3.10)
- [ros2-control](https://gawbi.github.io/robotics-roadmap/#/p/ros2-control): fake controller, FollowJointTrajectory (1.3, 1.11)
- [motion-planning](https://gawbi.github.io/robotics-roadmap/#/p/motion-planning): MoveGroup 계획 (1.11)
- [inverse-kinematics](https://gawbi.github.io/robotics-roadmap/#/p/inverse-kinematics): IK, seed, custom IK (1.10, 1.14)
- [forward-kinematics](https://gawbi.github.io/robotics-roadmap/#/p/forward-kinematics): FK, 손목 카메라 위치 계산 (1.10, 4.3)
- [mujoco-sim](https://gawbi.github.io/robotics-roadmap/#/p/mujoco-sim): 다른 시뮬레이터로 rigid body, collider, mass 개념 비교 (2.6\~2.8)
