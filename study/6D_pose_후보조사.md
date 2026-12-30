# 빈피킹 6D pose 후보 조사

> 2026-11-16 기준.
> - 1차 조사(오전)는 대표 방법 10개를 다뤘다.
> - 2차 조사(오후)는 범위를 넓혔다. 고전, 하이브리드, BOP 챌린지 우승작, 합성 데이터 학습, 분할 단계, pose 없이 잡기, 상용 소프트웨어까지 본다.
> - 근거는 공식 저장소, 논문, BOP 리더보드, 라이선스 파일이다. 핵심 라이선스는 GitHub API로 한 번 더 확인했다.
> - 멘토님께 낼 자료로 쓰기 전에 링크를 직접 열어 확인하고, 비교표와 추천은 내 말로 다시 쓴다.
> - 라이선스와 특허 해석은 법무 판단이 아니다.
> - BOP 점수는 연도, 과제(localization / detection), 지표(AR / AP)가 다르면 서로 직접 비교하지 않는다.

## 요약

1. **지금 산업용 빈피킹에서 가장 잘 되는 구조는 "학습한 2D 검출기 + CAD 기반 pose 모델(추가 학습 없음) + 다시점"이다.**
   - BOP 2025 산업용 트랙(IPD, XYZ-IBD, ITODD-MV)과 2025 빈피킹 챌린지(BPC) 상위 팀이 모두 이 구조였다.
   - BPC 우승 논문에 따르면, 대상 물체로 학습한 pose 모델(GDRN+ICP, AP 0.719)이 새 물체용 pose 모델(SAM-6D 0.886, FoundationPose 0.855)보다 낮았다. 반대로 **검출기는 대상 물체로 학습한 것**(YOLOv12-X)을 썼다.
   - BOP 2024 보고서도 새 물체의 2D 검출(AP 52.0)이 학습한 검출기(79.8)보다 한참 낮다며 이를 "primary bottleneck"이라고 적었다.
2. **상위권 방법 중 코드가 공개됐고 상업 사용이 가능한 것은 WAPR 하나뿐이다.**
   - 코드는 LGPL-2.1, 가중치는 CC BY-ND 4.0이다. README에 RTX 5090 실행 기록이 있다.
3. **산업계 표준은 "2D 학습 분할 → depth에서 PPF 매칭 → ICP" 구조다.** HALCON과 Mech-Vision 문서가 이 구조를 쓴다.
   - ITODD에서 PPF 앞에 검출기를 붙이자 AR이 0.316에서 0.483으로 올랐고, 속도는 약 12배 빨라졌다.
   - 단, **Drost PPF에는 MVTec 특허가 걸려 있다.** US8830229이고, Google Patents 표시로는 2032-06-20 만료 예정이다.
4. **라이선스 함정이 많다.**
   - 비상업 전용:
     - pose: FoundationPose 코드, FoundPose, Any6D, DOPE, CenterPose
     - 잡기: Contact-GraspNet, GraspNet, AnyGrasp, Dex-Net, GraspGen
     - 분할: UCN, UOAIS
     - 데이터: MetaGraspNet, XYZ-IBD, ITODD
   - AGPL-3.0은 Ultralytics YOLO다. 회사에서 쓰려면 유료 Enterprise 라이선스가 필요하다.
   - GPL-3.0은 Go-ICP와 BlenderProc이다.
   - 상업 사용 가능(확인함):
     - 고전 도구: Open3D, OpenCV, KISS-Matcher, TEASER++
     - 학습 모델: GDRNPP, RF-DETR-Seg, SAM 2.1, Detectron2, HappyPose
     - 데이터 도구: GraspDataGen
   - **새로 알게 된 것:** Isaac ROS가 쓰는 NGC의 FoundationPose 모델은 코드와 **다른 라이선스**(NVIDIA Deep Learning Models License)를 따른다. 1~4절에서 비상업 조항은 보이지 않았다. 법무 확인이 필요하다.
5. **이 노트북 GPU(Blackwell, sm_120) 문제는 여전하다.**
   - 실행 기록이 있는 것:
     - Ultralytics: RTX 5070 Ti
     - WAPR: RTX 5090
     - Grounded-SAM-2: 5090 지원 PR 병합
   - SAM 3는 설치 안내가 cu128 기준이다(실행 기록은 미확인).
   - 실패 보고가 있는 것:
     - Isaac ROS FoundationPose 5.0.0: Blackwell 노트북에서 pose가 안 나옴(#103)
     - Any6D: 5080(#19)
     - MinkowskiEngine(#620)
     - Detectron2: 빌드(#5503)
   - CPU로 도는 방법(OpenCV PPF, Open3D, KISS-Matcher)은 이 문제와 무관하다.

## 방법 지도

```
카메라 (gray 또는 RGB + depth)
  → ① 물체 영역 찾기 ............ F   ← 가장 약한 고리. 학습한 검출기가 압도적
  → ② 대략적인 pose ............. A, C, D, E
  → ③ 다듬기 (ICP, render-and-compare)
  → ④ 잡기 자세 고르기 .......... CAD에 미리 계산한 grasp (H의 GraspDataGen)
G는 ①~③을 건너뛰고 점군에서 바로 잡기 자세를 낸다.
B는 ①을 학습으로, ②③을 고전 방법으로 하는 조합이다.
```

| 갈래 | 뜻 | 대표 |
|---|---|---|
| A. 고전 | 학습 없음, CAD + depth | PPF, FPFH+RANSAC+ICP, LINEMOD, TEASER++ |
| B. 하이브리드 | 학습한 분할 + 고전 pose | König & Drost 2020, HALCON, Mech-Vision |
| C. 물체별 학습 | 물체마다 합성 데이터로 학습 | GDRNPP, ZebraPose, SurfEmb, DOPE |
| D. 새 물체용 | CAD만 주면 추가 학습 없이 동작 | WAPR, FoundationPose, SAM-6D, MegaPose, FreeZeV2 |
| E. CAD 없이 | 참고 이미지나 스캔만 사용 | Any6D, OnePose++, GS-Pose |
| F. 분할 단계 | ①을 담당 | RF-DETR-Seg, Mask R-CNN, YOLO, SAM 2.1, CNOS |
| G. pose 없이 잡기 | 점군에서 잡기 자세를 바로 예측 | Contact-GraspNet, AnyGrasp, GPD |
| H. 데이터 만들기 | 학습 데이터와 grasp 생성 | Isaac Sim Replicator, BlenderProc, GraspDataGen |

## BOP 2025 산업용 트랙과 2025 빈피킹 챌린지

### BOP 연도별 1위 (새 물체, CAD 사용)

| 연도와 과제 | 1위 | 점수 |
|---|---|---|
| 2023, 6D localization | GenFlow | AR 67.4 (Classic-Core), ITODD 55.4 |
| 2024, 6D localization | FreeZeV2.1 | AR 82.1, ITODD 74.2. 이미지당 24.9 s로 느림 |
| 2024, 같은 과제의 빠른 대안 | Co-op | 이미지당 0.8 s, GenFlow보다 13% 높음 |
| 2025, 산업용 6D detection (다시점 포함) | IPT-Pose-Industrial (Intrinsic) | AP_Ind 0.850 (IPD .923, XYZ-IBD .792, ITODD-MV .833). 코드 없음 |
| 2025, 산업용 단일 시점 | FRTPose-WAPR.v2 | AP_Ind 0.714 (.608 / .744 / .790) |
| 2025, 산업용 공개 코드 1위 | SAM6D | 0.529 |

- AP_Ind는 IPD, XYZ-IBD, ITODD-MV의 AP 평균이다.
- BOP-Industrial 트랙은 2025년에 처음 생겼다.
- 2026-11 현재 리더보드 1위는 3PTv2(0.916)이고, 코드가 없다.

**단일 시점 RGB-D, 산업용 (우리 설정에 가장 가까움):**
- FRTPose-WAPR.v2 0.714
- FreeZeV2.2 0.617
- SAM6D 0.529
- MatchU 0.510
- FoundationPose (CNOS-SAM 검출) 0.495

리더보드의 XYZ-IBD AP는 FoundationPose 0.564, SAM6D 0.578이다. 반면 XYZ-IBD 논문은 0.547, 0.438이라 순위가 뒤집힌다. 제출물과 검출 결과가 달라서 같은 조건의 비교가 아니다.

- 출처:
  - https://bop.felk.cvut.cz/challenges/
  - https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-industrial/None/
  - BOP 2024 보고서 https://arxiv.org/html/2504.02812v4
  - 2025 수상 PDF https://drive.google.com/file/d/1lvOBAm_sGfMaFB2-gjKrLMMctM-h09Ys/view

### 2025 Bin-Picking Perception Challenge (BPC)
- **개요:** OpenCV가 주최하고 Intrinsic이 후원했다. IPD 데이터를 썼고 CVPR 2025에서 시상했다. 3단계는 실제 로봇 셀에서 돌렸다.
- **스타터 킷:** https://github.com/opencv/bpc (Apache-2.0, ROS 2 Jazzy)
- **지표:** MSSD 2~20 mm 임계값의 mAP

| 순위 | 팀 | 구조 | 코드 |
|---|---|---|---|
| 1 | GBP2025 (칭화대) | 물체 종류별 YOLOv12-X 검출 → SAM 2 마스크 → 학습된 SAM-6D 그대로 + 다시점 합치기 | 논문의 저장소 링크가 404. SAM-6D의 라이선스 문제도 이어받음 |
| 2, 4 | SEU (동남대) | FRTPose-WAPR | WAPR 저장소 |
| 3 | 칭화대 | 같은 검출기 → FoundationPose (해상도 낮춤) | 404. FoundationPose 때문에 비상업 |

IPD 결과 (논문 Table 2):

| 방법 | BOP AP | BPC 지표 | 이미지당 시간 |
|---|---|---|---|
| SAM6D-industrial | 0.886 | 0.568 | 11.5 s |
| FDP-industrial (FoundationPose) | 0.855 | 0.581 | 29.8 s |
| GDRN+ICP (대상 물체로 학습) | 0.719 | 0.309 | 6.2 s |

- 출처:
  - Huang et al., ICCVW 2025: https://openaccess.thecvf.com/content/ICCV2025W/R6D/papers/Huang_Lessons_and_Winning_Solutions_in_Industrial_Object_Detection_and_Pose_ICCVW_2025_paper.pdf
  - Intrinsic 블로그 (상위 팀 대부분이 다시점 사용): https://www.intrinsic.ai/blog/posts/accelerating-advances-in-ai-driven-perception-to-unlock-new-value-for-industry
- **미확인:** 3위 팀 이름과 최종 점수. 검색 요약으로만 봤다.

## 갈래별 후보

### A. 고전 (학습 없음)

| 방법 | 입력 | 라이선스 | 설치 | 근거 | 해 볼 만한가 |
|---|---|---|---|---|---|
| OpenCV PPF (`cv2.ppf_match_3d`) | 점군 + 법선 | Apache-2.0, **MVTec 특허** | `pip install opencv-contrib-python`. 5.0.0.93에서 들어 있음을 직접 확인 | 검출기 없는 PPF: ITODD AR 0.316 | 예, 1~2시간 |
| Open3D FPFH + RANSAC + ICP | 점군 한 쌍 | MIT | `pip install open3d` | 물체 하나만 다룸 | 예, 반나절 |
| OpenCV LINEMOD (`cv2.linemod`) | gray/RGB + depth, CAD로 템플릿 생성 | Apache-2.0 | 같은 pip 휠. 예제는 C++뿐, 2019년 이후 변경 없음 | 비슷한 방식(Hodan-15): T-LESS 63.18%, IC-BIN 90.50% (BOP18) | 아마도, 1~2시간 |
| SurfaceMan/surface_match (PPF) | 점군 + 법선 | BSD-2-Clause, PPF 특허 주의 | C++, 2024-01 | Ensenso 기어 빈 샘플 링크 | C++을 다룰 수 있으면 |
| PCL SHOT + Hough3D/GC | 점군 | BSD | C++, PCL 1.15.1 | 비슷한 방식(Buch-17-shot): T-LESS 3.83%, IC-BIN 38.50% (BOP18) | 낮음 |
| PCL VFH / CVFH / OUR-CVFH | 미리 분할된 덩어리 | BSD | C++ | 빈피킹 수치 없음. 부품끼리 붙어 있으면 분할이 깨질 것(추정) | 아니오 |
| Vidal-Sensors18 (개선 PPF) | depth | 코드 없음 | - | BOP19 ITODD 0.435, T-LESS 0.538 | 아니오 |

**전역 정합 (RANSAC 자리를 바꾸는 부품):**
- **TEASER++** (MIT): Python은 소스 빌드로 설치한다.
  - ITODD에서 MegaPose에 TEASER++ depth 정렬을 붙이면 0.553이었다. RGB만 쓰면 0.422였다. https://bop.felk.cvut.cz/sub_info/4871
- **KISS-Matcher** (MIT): `pip install kiss-matcher`로 설치하고, 2026-09까지 업데이트됐다. 물체 단위 수치는 없다.
- **FGR** (MIT): 저장소는 보관 상태다. Open3D에 `registration_fgr_based_on_feature_matching`으로 들어 있어 15분이면 비교할 수 있다.
- **OpenGR / Super4PCS:** Apache-2.0
- **Go-ICP:** GPL-3.0이라 피한다.

**학습한 정합 특징 (FPFH 자리를 바꾸는 부품):**
- **FCGF** (MIT): 2026-07에 WarpConvNet으로 옮겨 cu128 휠이 있다. sm_120 지원은 미확인이다.
- **GeoTransformer, Predator** (MIT): torch 1.7.1에 고정돼 있다.
- **BUFFER-X** (MIT, ICCV 2025): cu128 설치 안내가 없다.
- 모두 실내 장면이나 도로 데이터로 학습돼 물체 수치가 없다. 우선순위는 낮다.

**출처:**
- PCL 튜토리얼 https://pcl.readthedocs.io/projects/tutorials/en/latest/correspondence_grouping.html
- BOP18 https://arxiv.org/pdf/1808.08319
- Vidal https://bop.felk.cvut.cz/method_info/45/
- OpenCV PPF 특허 https://raw.githubusercontent.com/opencv/opencv_contrib/4.x/modules/surface_matching/PATENTS.txt
- Open3D 튜토리얼 https://www.open3d.org/docs/release/tutorial/pipelines/global_registration.html
- 저장소: https://github.com/MIT-SPARK/TEASER-plusplus, https://github.com/MIT-SPARK/KISS-Matcher, https://github.com/SurfaceMan/surface_match

### B. 하이브리드 (학습 분할 + 고전 pose)

**König & Drost 2020 (MVTec)**
- Mask R-CNN 또는 RetinaMask로 물체 영역을 찾은 뒤, 그 영역에서 HALCON PPF를 돌린다. ITODD에서 검출기 입력은 1채널(그레이)이다. https://arxiv.org/pdf/2011.05669

| | ITODD | T-LESS | 7개 데이터셋 평균 AR | 이미지당 시간 |
|---|---|---|---|---|
| 하이브리드 | 0.483 | 0.655 | 0.639 | 0.63 s |
| PPF만 | 0.316 | 0.444 | 0.487 | 7.70 s |

- 코드는 없다(HALCON은 상용). 구조만 따라 하면 된다. 분할은 F의 RF-DETR-Seg 등으로 하고, pose는 A의 OpenCV PPF나 Open3D로 구한다.

**다른 BOP 사례 (ITODD / T-LESS)**
- 출처: BOP23 Table 2 https://arxiv.org/html/2403.09799, 리더보드 https://bop.felk.cvut.cz/leaderboards/pose-estimation-bop19/itodd/

| 방법 | 구성 | ITODD | T-LESS |
|---|---|---|---|
| ZTE_PPF | DNN + PPF | 47.0 | 37.4 |
| Drost-CVPR10-Edges | HALCON, 검출기 없음 | 57.0 | 50.0 |
| ZebraPoseSAT+ICP | | 0.527 | 0.727 |
| Pix2Pose w/ICP | | 0.351 | 0.512 |

### C. 물체별 학습 (합성 데이터)

점수는 BOP 리더보드 기준이다. 과제는 seen 6D localization, 지표는 AR이고, 합성(PBR) 데이터로만 학습한 행이다. ITODD는 그레이 + depth 데이터셋이라, ITODD 점수가 있으면 그레이 입력에서 동작한다는 뜻이다.

| 방법 | 입력 | 라이선스 | 환경 | T-LESS / ITODD | 해 볼 만한가 |
|---|---|---|---|---|---|
| **GDRNPP** (BOP 2022 1위) | RGB, depth로 다듬기 선택 | Apache-2.0 | CUDA 11.x, detectron2, CUDA 확장 6개 | RGB-D 0.852 / 0.679, RGB 0.796 / 0.448 | 예. 환경 구성에 1~2일 |
| ZebraPose | RGB (+ICP) | MIT | CUDA 11.1, torch 1.10 | RGB 0.723 / 0.410 | 아니오. 12 GB에서 메모리 부족 보고(#44) |
| SurfEmb | RGB, depth 선택 | MIT | cudatoolkit 10.2 | RGB-D 0.828 / 0.538 | 아마도. 학습에 RTX 2080 기준 1~2일 |
| CosyPose (HappyPose 포크) | RGB (+ICP) | MIT, HappyPose는 BSD-2 | HappyPose: torch 2.5.1 이상 | 0.640 / 0.216 | 아마도 (pose 다듬기용) |
| EPOS | RGB | MIT | TF 1.12 | 0.467 / 0.186 | 아니오 |
| PVN3D / FFB6D | RGB-D | MIT | CUDA 9~10, 2022년 이후 멈춤 | 리더보드에 없음 | 아니오 |
| DOPE | RGB | **비상업** | torch 2.1 이상 | 리더보드에 없음 | 아니오 (라이선스) |
| CenterPose | RGB, 범주 단위 | **비상업** | torch 1.1 | Objectron만 | 아니오 |

- **GDRNPP 학습 비용:** RTX 3090 1장으로 40 epoch(데이터셋당 모델 1개) 또는 100 epoch(물체당 모델 1개)를 돌린다. 학습 시간은 적혀 있지 않다. https://github.com/shanice-l/gdrnpp_bop2022
- **DOPE 학습 비용:** 물체당 약 6만 장의 도메인 랜덤화 이미지와 6만 장의 사실적 이미지를 쓴다. 대칭 물체는 손으로 지정해야 한다(#381).
- **BPC 논문의 교훈:** 같은 물체로 학습한 GDRN+ICP가 새 물체용 방법보다 낮았다. 물체별 pose 학습에 시간을 쓰기보다 **검출기 학습에 쓰는 편이 낫다**는 신호다.

### D. 새 물체용 (CAD만, 추가 학습 없음)

| 방법 | 입력 | 코드와 라이선스 | 산업 데이터 수치 | 해 볼 만한가 |
|---|---|---|---|---|
| **WAPR / FRTPose-WAPR** | RGB-D + 마스크 또는 box + CAD | WangYuLin-SEU/WAPR, **LGPL-2.1**, 가중치 CC BY-ND 4.0 | 위 BOP 2025와 BPC 표. ITODD AR 0.798 | **예, 1순위** |
| FoundationPose | RGB-D + 첫 프레임 마스크 + CAD | 코드는 비상업. NGC 모델은 별도 라이선스(아래) | XYZ-IBD 논문 0.547, 산업용 리더보드 0.495 | 예비 |
| SAM-6D | RGB-D + CAD | LICENSE 없음 | XYZ-IBD 논문 0.438, 산업용 리더보드 0.529 | 아니오 (라이선스, sm_120) |
| MegaPose | RGB(+D) + box + CAD | Apache-2.0 | BOP Classic-Core 0.628 | 아니오 (torch 1.11) |
| HappyPose (MegaPose, CosyPose 후속) | RGB / RGB-D | **BSD-2**, 2026-11까지 업데이트 | - | 아마도. cu124 기준이라 cu128로 바꿔야 함(미확인) |
| GigaPose | RGB | MIT, 2025-01 이후 멈춤 | ITODD 17.5 (대략), GenFlow로 다듬으면 45.3 | 낮음 (xformers 0.0.18) |
| FoundPose | RGB | **CC BY-NC 4.0** | ITODD 20.4 ~ 40.7 | 아니오 (라이선스) |
| FreeZeV2 | RGB-D | **코드 없음** | ITODD AR 0.742 / 0.754 | 아니오 |
| Co-op, GenFlow, ZeroPose, MatchU | RGB 또는 RGB-D | 코드 없음 | Co-op RGB-D ITODD 0.629 | 아니오 |
| 3PT / IPT (Intrinsic) | RGB, 다시점 | 코드 없음 | 0.850 / 0.916 | 아니오 |

**WAPR** (ECCV 2026): https://github.com/WangYuLin-SEU/WAPR
- **동작:** 넓은 각도의 pose 가설 12개에서 시작해 render-and-compare로 다듬고, 점수 함수로 최종 pose를 고른다.
- **설치와 데모:**
  - `pip install wapr` 후 bootstrap이 GroundingDINO, SAM2, DINOv2를 받는다.
  - 예제가 17개이고, 내 RGB-D와 CAD로 돌리는 `06_custom_scene.py`가 있다.
- **GPU:** README에 RTX 5090에서 초당 약 88~90 인스턴스를 처리했다는 기록이 있다. 이미 설치된 torch를 그대로 쓴다.
- **주의할 점:**
  - 선택 렌더러 nvdiffrast는 NVIDIA 비상업 라이선스라 OpenGL 경로를 써야 한다.
  - 선택 기능인 Qwen2.5-VL-3B도 비상업이다.
  - 2026-10에 공개된 새 코드라 이슈가 2개뿐이다. 사용자가 적어 막혔을 때 참고할 자료가 적다.

**FoundationPose 추가 사항**
- Isaac ROS가 쓰는 NGC 모델(`nvidia/isaac/foundationpose`)은 NVIDIA Deep Learning Models License를 따른다.
  - §1.1은 설치, 사용, 그리고 "소프트웨어 애플리케이션에 object code로 포함한 배포"를 허락한다.
  - 조건은 NVIDIA GPU 시스템에서만 쓰는 것과, 단독 제품으로 배포하지 않는 것이다.
  - 모델 카드에는 "does not require additional training for commercial applications"라고 적혀 있다. **법무 확인이 필요하다.**
- Isaac ROS FoundationPose 5.0.0은 RTX PRO 3000 Blackwell 노트북 GPU(sm_120, 12 GB)에서 pose를 내지 않는다는 이슈가 열려 있다(#103, 2026-10-29). 우리 노트북과 같은 계열이다. https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_pose_estimation/issues/103
- 1차 조사 내용:
  - 같은 물체가 여러 개면 인스턴스마다 마스크를 따로 넣는다(#104).
  - 12 GB에서 segfault(#293)와 OOM(#267) 보고가 있다.
  - Blackwell 소스 빌드 성공 보고가 있다(#398. PyTorch 2.7.0+cu128, `TORCH_CUDA_ARCH_LIST="12.0"`).
  - 라이선스 원문: https://raw.githubusercontent.com/NVlabs/FoundationPose/main/LICENSE

**SAM-6D, MegaPose, CNOS (1차 조사)**
- **SAM-6D**
  - 환경: python 3.9.6, torch 2.0.0, xformers 0.0.18
  - ISM 임계값이 낮으면 검출 수가 폭증해 OOM이 난다(#77).
  - 의존성 FastSAM은 라이선스 표기가 서로 다르다(AGPL-3.0과 Apache-2.0).
- **MegaPose:** torch 1.11, CUDA 11.3. Blackwell 노트북에서 멈춘다는 보고가 있다(#88).
- **CNOS** (MIT): CAD를 렌더링한 템플릿에 SAM/FastSAM과 DINOv2를 쓰는 새 물체 분할이다.

### E. CAD 없이 (참고 이미지만)

우리는 CAD가 있으므로 참고로만 둔다.

| 방법 | 필요한 것 | 라이선스 | 비고 |
|---|---|---|---|
| Any6D (CVPR 2025) | RGB-D 앵커 이미지 1장 | 자체 비상업 라이선스 | RTX 5080에서 sm_120 실패(#19) |
| OnePose++ | 참고 이미지 여러 장 (SfM으로 점군 생성) | 상업 가능, 단 기관은 사전 등록 필요 | pytorch 1.8 |
| GS-Pose | pose를 아는 참고 이미지 | MIT | CUDA 11.7 |
| FoundationPose 모델 없는 모드 | 참고 시점 16장과 물체별 학습 | 비상업 | - |

### F. 분할 단계 (가장 약한 고리)

**학습해서 쓰는 분할**

| 방법 | 마스크 | 라이선스 | sm_120 | 그레이나 depth 입력 | 해 볼 만한가 |
|---|---|---|---|---|---|
| **RF-DETR-Seg** | 있음 | **Apache-2.0** (Seg 전 크기, README에 상업 사용 가능 명시) | 순수 PyTorch, torch 2.2 이상. 실행 기록은 없음 | 미확인 (그레이를 3채널로 복제) | **예** |
| Detectron2 Mask R-CNN | 있음 | Apache-2.0 | cu128 빌드 실패 보고(#5503) | 채널 수 변경 가능 (mean, std 설정) | 아마도 |
| Ultralytics YOLOv8 / 11 / 26 seg | 있음 | **AGPL-3.0** 또는 유료 Enterprise | RTX 5070 Ti 학습 성공(#21162) | `channels: 1` 문서화 (seg는 미확인) | 라이선스를 살 때만 |
| YOLOX | **없음** (box만) | Apache-2.0 | 기록 없음 | 미확인 | box 검출 + SAM으로만 |
| RT-DETRv2, D-FINE, DEIM | 없음 (box만) | Apache-2.0 | 기록 없음 | 미확인 | 아니오 |
| Mask2Former | 있음 | MIT, 저장소 보관됨 | CUDA 연산 필요 (HF 포트는 순수 PyTorch) | 미확인 | 낮음 |

- Ultralytics 라이선스 페이지는 "All Ultralytics YOLO trained models fall under the AGPL-3.0 License by default"라고 적고 있다. **우리가 학습한 모델도 AGPL이 된다는 뜻이다.** https://www.ultralytics.com/license
- RF-DETR README (https://github.com/roboflow/rf-detr):
  - COCO 마스크 AP50:95는 40.3(N)부터 49.9(2XL)까지다.
  - Roboflow 측정으로 YOLO26-X-Seg는 46.8이다.

**학습 없이 쓰는 분할 (프롬프트 방식)**
- **SAM 2.1:** 코드와 가중치 모두 Apache-2.0이고 torch 2.5.1 이상이 필요하다. box를 마스크로 바꾸는 단계와, 실사 50장 라벨링 보조에 쓰기 좋다. https://github.com/facebookresearch/sam2
- **SAM 3 / 3.1**
  - 짧은 문장이나 예시로 "같은 종류 전부"를 분할한다.
  - 라이선스는 자체 "SAM License"이고, 가중치를 받으려면 신청해야 한다.
  - 비상업 조항은 보이지 않았지만 군사와 ITAR 용도가 금지돼 있다. **법무 확인이 필요하다.**
  - 설치는 torch 2.10 cu128이다.
- **Grounding DINO / Grounded-SAM-2**
  - Apache-2.0이다. Grounded-SAM-2는 5090 지원 PR을 병합했다(#115).
  - 다만 비슷한 금속 부품 5종을 글로 구분하기는 어려울 것(추정)이다.
- **NIDS-Net** (MIT): 평균 AP 48.6으로 CNOS(40.4)보다 높다. 하지만 IC-BIN(32.8 vs 35.7)과 ITODD(31.5 vs 33.2)에서는 SAM-6D RGB-D보다 낮다. https://arxiv.org/html/2405.17859v3

**종류를 모르는 물체 분할 (class-agnostic)**
- **UOIS-Net-3D** (MIT, torch 1.5.1): 가정용 탁자 장면에서만 평가됐다.
- **UCN, UOAIS:** 비상업이다.
- **MSMFormer:** 코드는 MIT지만 UCN 가중치(비상업)가 필요하다.
- **SD Mask R-CNN** (MIT, Keras/TF, 2022년 이후 멈춤)
  - **depth만으로** 빈 속 더미를 분할하고, 합성 depth 이미지 5만 장으로 학습했다.
  - 점군 클러스터링보다 AP가 15%p, AR이 20%p 높았다. https://arxiv.org/abs/1809.05825
  - Isaac Sim depth로 분할기를 학습하는 방식의 가장 가까운 선례다. 논문만 읽고 코드는 건너뛴다.

### G. pose 없이 바로 잡기

| 방법 | 입력 | 그리퍼 | 라이선스 | 근거 |
|---|---|---|---|---|
| Contact-GraspNet | depth 점군 | 평행 | **NVIDIA 비상업** | 정돈된 더미에서 90% 넘는 성공률 |
| GraspNet-baseline | RGB-D | 평행 | **학술 비상업** | - |
| AnyGrasp SDK | RGB-D, 점군 | 평행 | **비상업**, 기기 한 대에 묶임 | 처음 보는 물체 300개 이상이 든 빈 비우기 93.3% (가정용 물체) |
| GPD | 점군 | 평행 | BSD-2 | 빽빽한 더미 93%. C++, Ubuntu 16.04 기준, 2022년 이후 멈춤 |
| Dex-Net 2.0 / 3.0 | depth | 평행 / 흡착 | **비상업** | TF1, Python 3.7 이하 |
| SuctionNet baseline | RGB-D | 흡착 | LICENSE 없음, 데이터는 비상업 | torch 1.4 |
| EconomicGrasp | RGB-D | 평행 | 코드 MIT, 가중치는 비상업 데이터로 학습 | GraspNet-1B AP 68.21 / 61.19 / 25.48 |
| GraspGen (2025) | 점군 | 평행 + 흡착 | **NVIDIA 비상업** | - |

- 반사 금속 부품에서 검증된 방법은 하나도 찾지 못했다.
- **pose 기반과 비교:** pose가 없으면 부품이 무엇인지, 어느 방향인지 알 수 없다. 그래서 정해진 방향으로 놓기(place)나 대칭 처리가 안 된다. CAD가 있다면 "pose + CAD에 미리 계산한 잡기 자세"가 더 많은 것을 준다.
- **GraspDataGen** (NVIDIA, **Apache-2.0**): 메시와 USD 그리퍼를 주면 Isaac Lab에서 물리 검증한 잡기 자세를 생성한다. 회사 일정의 "grasp 각도 선정"과 직접 이어진다. https://github.com/NVlabs/GraspDataGen

### H. 상용 소프트웨어 (산업계 참고)

방법 계열만 적는다.
- **MVTec HALCON**
  - surface-based matching: 점 쌍 기반(PPF) https://www.mvtec.com/doc/halcon/2511/en/create_surface_model.html
  - Deep 3D Matching: CAD로 만든 합성 데이터로 학습한 2D 딥러닝이고, 빈피킹이 응용 분야로 적혀 있다. https://www.mvtec.com/technologies/3d-vision/3d-vision-technology-3d-matching
- **Mech-Mind Mech-Vision:** 대략 매칭은 점 쌍 투표이고, 정밀 매칭은 반복 정합(기본 GMM)이다. https://docs.mech-mind.net/en/suite-software-manual/1.8.2/vision-steps/3d-coarse-matching.html
- **Photoneo Bin Picking Studio:** "CAD localization"과 "AI localization"이 있고, 알고리즘은 공개하지 않았다.
- **Pickit Teach:** 모델 점이 장면에서 얼마나 확인되는지로 점수를 매긴다. 알고리즘은 공개하지 않았다.

## Isaac Sim 합성 데이터 도구

- **Isaac Sim 5.1:** "Pose Estimation Synthetic Data Generation"과 "Training Pose Estimation Model" 튜토리얼이 **Deprecated** 목록에 있다.
  - 출력 형식은 DOPE(기본), CenterPose, YCBVideo다.
  - 방해 물체가 중력 없이 떠 있어서 물리적으로 떨어뜨리는 장면이 아니다.
- **Isaac Sim 6.0~6.2:** 위 두 페이지는 404다.
  - 대신 "Object Based SDG"가 있다. `PoseWriter`(dope, centerpose 형식)를 쓰고, 보이지 않는 벽 안에서 물리를 적용한다.
  - "SDG Workflows"의 "Physics-Based Object Settling"은 물체를 물리로 안착시킨다. 단 BasicWriter(RGB + 의미 분할)로만 저장한다.
- **물리 낙하 예시:**
  - "Physics-based Randomized Volume Filling" 스니펫(5.1과 최신)은 임시 벽 안에서 상자를 팔레트에 떨어뜨린다.
  - Grasping SDG 튜토리얼은 5.1, 6.0.1, 6.2.0에 모두 있다.
- **빠진 것:**
  - **부품을 빈에 떨어뜨리는 공식 예제는 없다.**
  - **BOP 형식 writer도 없다.** bop_toolkit(MIT)으로 직접 변환해야 한다.
- **하드웨어:** 5.1 요구 사항의 최소 사양은 RTX 4080 **16 GB**다. 노트북의 12 GB는 표의 최소 사양보다 작다.
- **Isaac ROS**
  - 코드는 Apache-2.0이다. 5.0은 Ubuntu 24.04, CUDA 13.2 이상을 대상으로 한다.
  - SyntheticaDETR는 정해진 물체만 검출하고, 재학습 경로를 NVIDIA가 제공하지 않는다(#59).
- **다른 생성기와 데이터셋**
  - **BlenderProc:** GPL-3.0이고, BOP와 COCO 형식으로 저장한다. 렌더 결과물에 GPL이 미치는지는 미확인이다.
  - **MetaGraspNet:** **Isaac Sim으로 만든** 빈피킹 데이터셋이다(물체를 tote에 떨어뜨림). 라이선스가 CC BY-NC-SA 3.0이라 비상업이다.
- **합성 → 실제 사례** (arXiv 2204.07049, ECCV 2022)
  - 조건: 반사 금속 데이터셋 ROBI에 Blender로 렌더링한 데이터를 썼다.
  - 정확도(ADD(-S)): 합성만 쓰면 47.41%였다. 라벨 없는 실제 장면 2,310개로 자기 학습을 하면 64.14%로 올랐고, 완전 지도 학습은 74.73%였다.
  - 로봇 잡기 성공률: 67.96%에서 87.50%로 올랐다.
  - 코드는 없다.
- **찾지 못한 것:** Isaac Sim, 금속 부품, 라벨된 실사 약 50장을 함께 쓴 논문.

## 데이터셋

목록: https://bop.felk.cvut.cz/datasets/

| 데이터셋 | 내용 | 라이선스 |
|---|---|---|
| XYZ-IBD | 무텍스처 금속 부품 15종, 대부분 대칭. RealSense D415, XYZ 구조광, Photoneo. https://arxiv.org/abs/2506.00599 | CC BY-NC-SA 4.0 |
| IPD | BPC 데이터, 다시점 | CC BY-SA 4.0 |
| ITODD | 28종, 그레이 + depth | CC BY-NC-SA 4.0 |
| T-LESS | 무텍스처 전기 부품 | CC BY 4.0 |
| IC-BIN | 빈 속 더미 | 미표기 |
| Siléane | http://rbregier.github.io/dataset2017 | CC BY-NC-SA 4.0 |
| Fraunhofer IPA | https://arxiv.org/abs/1912.12125 | 미확인 |
| ROBI | 반사 금속 빈피킹 | 미확인 |
| MetaGraspNet | Isaac Sim 합성 빈피킹 | CC BY-NC-SA 3.0 |

## 추천 (2차 조사 반영)

**이번 주: 멘토님께 보여 드릴 데모**

| 순서 | 무엇 | 왜 | 예상 시간 |
|---|---|---|---|
| 1 | Open3D FPFH + RANSAC + ICP 튜토리얼 | 고전 정합의 기본기. CPU, pip | 반나절 |
| 2 | 같은 데이터로 `cv2.ppf_match_3d` 샘플 | 산업계 표준인 PPF를 손으로 비교. CPU, pip | 1~2시간 |
| 3 | WAPR `06_custom_scene.py` | 산업용 상위권이면서 공개 코드, 상업 가능, Blackwell 기록. **하루로 제한**하고, 막히면 FoundationPose(#398 방식)로 넘어간다 | 하루 |
| 4 | 방법 지도(A~H), 발견, 질문 정리 | 멘토님 과제의 결과물 | 2~3시간 |

**11/23 주: 회사 일정 "Isaac Sim 데이터 → 학습 → 검증"과 연결**
1. Isaac Sim의 Object Based SDG나 Volume Filling을 고쳐서 부품 5종을 빈에 떨어뜨린다.
   - gray 또는 RGB, depth, 인스턴스 마스크, pose를 저장한다.
   - bop_toolkit으로 형식을 바꾼다.
2. RF-DETR-Seg(Apache)를 학습한다.
   - 마스크와 depth를 2번의 PPF/ICP 또는 3번의 WAPR에 넣는다. 이것이 B 하이브리드 구조다.
3. 실사 50장은 SAM 2.1로 라벨링을 돕는다. GraspDataGen으로 CAD별 잡기 자세를 미리 계산해 grasp 각도 선정에 쓴다.

## 멘토님께 확인할 질문 (다듬어서 쓸 것)
1. **라이선스:** 비상업 코드(FoundationPose)와 LICENSE가 없는 코드(SAM-6D)를 사내 PoC에 써도 되는지
2. **카메라:** 최종 카메라 모델과, RGB를 주는지 그레이만 주는지
3. **방법 ②:** CAD가 있는데도 방법 ②(추론 시 CAD 미사용)를 검토하는 이유와, 실데이터 약 50장의 라벨링 방식
4. **데이터셋:** 비상업(NC) 데이터셋(XYZ-IBD, ITODD, Siléane, MetaGraspNet)을 사내 평가에 써도 되는지
5. **성능 요구:** 사이클 타임, 허용 오차(mm, °), 대칭 부품 처리 기준
6. **반사 대책:** 반사 방지 스프레이, 다중 노출, **다시점 촬영**이 가능한지 (BPC 상위 팀 대부분이 다시점)
7. **실행 환경:**
   - 노트북에 Docker와 CUDA 12.8을 설치하거나 소스 빌드해도 되는지, 배포 대상 GPU는 무엇인지
   - Isaac Sim 최소 사양이 16 GB인데, 합성 데이터 생성용 데스크톱이 있는지
8. **특허:** PPF 기반 코드(MVTec 특허)를 써도 되는지, HALCON 같은 상용 라이선스가 이미 있는지
9. **NGC 모델:** Isaac ROS의 NGC FoundationPose 모델(Deep Learning Models License)을 쓰는 경로를 검토했는지
10. **그리퍼:** 평행 그리퍼인지 흡착인지 (잡기 자세 생성 방식이 달라짐)

## 조사하지 않은 것, 미확인
- BPC 1, 3위 코드(저장소 404). 3위 팀 이름과 최종 점수.
- WAPR 논문 본문, 선택 의존성 라이선스의 세부 감사
- HappyPose, GigaPose, FCGF(WarpConvNet)의 cu128과 sm_120 실행 여부
- RF-DETR-Seg와 SAM 2.1의 Blackwell 실행 기록
- Isaac Sim CocoWriter의 5.1과 6.x 상태. Isaac Sim으로 만든 데이터의 상업 사용 조건
- BlenderProc의 GPL이 렌더 결과물에 미치는지. SAM 3 라이선스 법무 검토
- 방법별 대칭 처리 방식. Dex-Net 3.0 수치. PCL 자체 PPF 클래스
- PRISM (ITODD 0.748, 2026-11-14 등록) 상세
- Isaac ROS의 Blackwell 지원 (#103 외)
