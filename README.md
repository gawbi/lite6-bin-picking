# Lite6 빈피킹 시뮬레이션 (Isaac Sim 6.2, MoveIt 2)

한성대 현장실습 과제로, 상자 속 부품을 집는 UFACTORY Lite6 로봇팔 시뮬레이션을 Isaac Sim 6.2.0과 Isaac Lab 3.0.0으로 옮기고 MoveIt 2와 연결한 기록입니다. 처음 받은 코드는 Isaac Sim 6.0.0과 Isaac Lab 3.0.0-beta 기준이었고, 이 저장소는 그것을 이식하고 검증한 작업본입니다.

## 한 일

- 6.2.0과 Lab 3.0.0에서 바뀐 API 3가지, 맞지 않던 경로, 종료 오류를 고쳤습니다. 수정한 파일은 6개입니다.
- 그리퍼 URDF와 상자 STL을 USD로 바꾸고 물리 속성을 넣었습니다. 물리 검증 7개 항목이 통과했습니다.
- Isaac Sim, MoveIt, 제어 노드, 끝단 자세 명령까지 네 단계가 이어서 도는 것을 확인했습니다. `run_all.sh` 한 번으로 탭 4개를 띄웁니다.

## 결과

| 목표 (x y z roll pitch yaw) | MoveIt 실행 결과 TCP 오차 | Isaac 로봇 끝단과 MoveIt의 차이 |
|---|---|---|
| 0.25 0 0.20 180 0 0 | 0.40mm, 0.00° | 2.06mm |
| 0.20 0.15 0.25 180 0 45 | 0.60mm, 0.08° | 1.69mm |

두 값 모두 `tools/check_pipeline.sh`로 다시 잴 수 있습니다. 목표 자세는 두 개뿐이고, 실물 로봇과는 연결하지 않았습니다.

## 환경

Ubuntu 24.04, Isaac Sim 6.2.0(소스 빌드), Isaac Lab 3.0.0, ROS 2 Jazzy, MoveIt 2.12.4. 자세한 값과 이식하며 고친 내용은 `NOTES.md`에 있습니다.

## 폴더

- `lite6_ws/`: 제어부(MoveIt 액션, 끝단 6D 자세 명령)
- `lite6_sim_ws/`: 시뮬레이션부
- `assets/`: 로봇과 상자 모델, 변환과 검증 스크립트
- `tools/`: 실행 순서 자동 확인, RGB-D 촬영
- `research_note/`, `notion_export/`: 주차별 연구노트
- `study/`: 공부하며 적은 노트
- `final_submission/`: 최종 발표 자료

xArm ROS 2 드라이버(`xarm_ros2`)는 저장소에 넣지 않았습니다. 실습 기관의 서류와 다른 사람이 만든 발표 자료도 뺐습니다.
