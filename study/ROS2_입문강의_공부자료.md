# ROS 2 입문 강의 공부자료

> - 강의: [R2R 입문 재생목록](https://www.youtube.com/playlist?list=PL0xYz_4oqpvhj4JaPSTeGI2k5GQEE36oi), 2-3 ~ 5-2와 P-1 ~ P-9 (영상 26개, 약 3시간 40분)
> - 2026-11-17 작성. 자동 생성 자막을 바탕으로 정리했다.
> - 명령과 코드는 이 노트북(Ubuntu 24.04, ROS 2 Jazzy)에서 직접 실행해 확인했다.
> - 화면 속 명령과 다를 수 있는 곳은 "화면 확인 필요" 또는 "자막으로는 불분명"으로 표시했다.
> - 개인 공부용 노트라 공개하지 않는다.

## 쓰는 법
1. 영상 한 편을 본다. 노트의 시간 링크를 누르면 그 장면으로 바로 간다.
2. "따라 하기"의 명령을 **직접 친다.** 복사해서 붙이지 않는다.
3. "먼저 직접 짜 보기"가 있으면 참고 코드를 펼치기 전에 먼저 짠다.
4. 확인 질문에 답해 본 뒤 "답"을 펼쳐 맞춰 본다. 틀린 질문은 그 영상의 시간 링크로 돌아간다.

VS Code에서 `Ctrl+Shift+V`로 미리보기를 열면 표와 접힌 답이 정리된 모양으로 보인다.

## 이 노트북에서 영상과 다른 점 (공통)
| 영상 | 이 노트북 |
|---|---|
| ROS 2 Humble, alias `humble` | ROS 2 **Jazzy**, alias **`jazzy`** (`source` + 메시지 + `ROS_DOMAIN_ID=13`) |
| Sublime Text (`subl`) | VS Code(`code`)와 Sublime 둘 다 됨 |
| Jupyter Notebook | Jupyter 없음. 코드를 `.py` 파일로 저장해 `python3 파일.py`로 실행 |
| 혼자 쓰는 네트워크 | 회사 네트워크. 같은 13번을 쓰는 다른 사람의 node가 섞일 수 있음 |

**모든 터미널에서 `jazzy`부터 친다.** 안 치면 도메인이 0번이라 다른 터미널의 node가 안 보인다.

**내가 띄우지 않은 node나 거북이가 보이면** 회사 네트워크의 다른 사람일 수 있다.
- 같은 이름의 `/turtlesim`이 둘이면 `ros2 node list`가 경고를 낸다.
- 이때 service 호출은 어느 쪽으로 갈지 정해져 있지 않다. 시험에서는 4번 중 3번이 한쪽으로 갔다.
- 내 노트북 안에서만 통신하려면 아래 두 줄을 친다.
  ```bash
  export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
  ros2 daemon stop
  ```

**참고 코드 파일:** `~/lite6_project/study/ROS2_입문강의_코드/`
- `4-5장/`: 4-1 ~ 5-2 코드, turtlesim과 실행 확인
- `P/`: P-1 ~ P-9 코드, 실행 확인

## 목차
| 부 | 영상 | 내용 |
|---|---|---|
| 1부 | 2-3 ~ 3-3 | `.bashrc`, alias, ROS_DOMAIN_ID, turtlesim, setup.bash, node |
| 2부 | 3-4 ~ 3-9 | service, topic, action (CLI) |
| 3부 | 4-1 ~ 5-2 | Python으로 topic 구독과 발행, service client |
| 4부 | P-1 ~ P-9 | numpy와 matplotlib, class, 상속, overriding, super |

---

# 1부. 환경 설정과 Node (2-3 ~ 3-3)

영상은 Humble 기준이고, 이 노트는 이 노트북(Ubuntu 24.04, ROS 2 Jazzy, VS Code) 기준으로 바꿔 적었다.

## 2-3. bashrc 설정 (8:02)
[영상](https://www.youtube.com/watch?v=HAjiq8-T0nY)

**한 줄 요약:** 터미널이 열릴 때 자동으로 실행되는 `~/.bashrc`에 ROS 2 source 명령을 넣어서, 터미널마다 직접 치는 수고를 없앤다.

**핵심 내용**
- [0:36](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=36s) 터미널 안에서는 shell이 돈다. Ubuntu 기본 shell은 bash. `echo` 명령으로 지금 쓰는 shell을 확인할 수 있다.
- [1:04](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=64s) `.bashrc`는 터미널을 열 때 가장 먼저 실행되는 설정을 담은 파일이다. 이름 앞에 점(.)이 붙고, 홈 폴더에 있다.
- [1:33](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=93s) 에디터로 연다. Sublime Text는 `subl ~/.bashrc`, VS Code는 `code ~/.bashrc`.
- [2:05](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=125s) 지난 영상에서는 터미널마다 `source /opt/ros/humble/setup.bash`를 쳤다. 귀찮으니 이 줄을 `.bashrc` 맨 끝에 넣어서 터미널이 열릴 때마다 실행되게 한다.
- [2:56](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=176s) `echo`는 print와 같다. "ROS2 humble is activated" 같은 메시지를 같이 넣어서, 무엇을 source 했는지 터미널에 보이게 한다 (강사 습관).
- [3:51](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=231s) `.bashrc`를 저장해도 이미 열린 터미널에는 바로 반영되지 않는다. `source ~/.bashrc`로 다시 읽거나 터미널을 껐다 켠다.
- [5:14](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=314s) 경로가 헷갈리면 터미널에서 Tab 자동완성으로 정확한 경로를 만든 뒤 복사해서 붙여 넣는다.
- [6:10](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=370s) 에디터 탭의 동그라미 표시는 "저장 안 됨"이다. 꼭 Ctrl+S. 저장 없이 source 하면 [7:06](https://www.youtube.com/watch?v=HAjiq8-T0nY&t=426s)처럼 ros2 명령을 못 찾는다.

**따라 하기 (Jazzy 기준)**
```bash
echo $SHELL                          # 지금 쓰는 shell 확인. 이 노트북: /bin/bash  # 화면 확인 필요
code ~/.bashrc                       # .bashrc 열기 (영상: subl ~/.bashrc)
# 영상에서 .bashrc 맨 끝에 넣는 두 줄 (이 노트북은 source 줄이 이미 있음)
source /opt/ros/jazzy/setup.bash
echo "ROS2 Jazzy is activated!"      # 화면 확인 필요 (영상은 Humble 문구)
# Ctrl+S로 저장한 뒤, 지금 터미널에 반영
source ~/.bashrc
ros2                                 # 이제 명령을 찾는다
```

**영상과 다른 점 (이 노트북)**
- `/opt/ros/humble`은 `/opt/ros/jazzy`로 바꾼다. 이 노트북에는 humble 폴더가 없다.
- 편집기는 `code ~/.bashrc`를 쓴다. 확인해 보니 `subl`(Sublime Text)도 snap으로 설치되어 있어서 영상처럼 `subl ~/.bashrc`도 된다.
- 이 노트북의 `.bashrc`에는 source 줄만 있고 echo 줄은 없다. 그래서 터미널을 열 때 "activated" 메시지가 안 뜨는 게 정상이다.
- 영상은 2-4에서 이 줄들을 지우고 alias로 옮긴다. 이 노트북은 source 줄을 남겨 둔 상태다 (2-4, 3-2 참고).

**자주 하는 실수**
- 명령과 경로 사이 공백 빠짐: `subl~/.bashrc`, `code~/.bashrc` (같은 실수: `mkdir -p~/...`). 올바른 형태는 `code ~/.bashrc`.
- `sources ~/.bashrc`는 없는 명령이다. `source`.
- 동그라미(저장 안 됨) 상태에서 source 하면 바뀐 내용이 안 들어간다.

**확인 질문**
1. `.bashrc`는 어디에 있고, 언제 실행되나?
2. `.bashrc`를 고치고 저장했는데, 지금 열린 터미널에서 ros2가 안 된다. 왜 그렇고, 어떻게 하나?
3. setup.bash 경로를 틀리지 않게 쓰는 영상의 팁은?
<details><summary>답</summary>

1. 홈 폴더(`~/.bashrc`). 터미널(bash)이 열릴 때 실행된다.
2. 실행 중인 터미널은 `.bashrc`를 다시 읽지 않는다. `source ~/.bashrc`를 치거나 터미널을 새로 연다.
3. 터미널에서 Tab 자동완성으로 경로를 끝까지 만들고, 그걸 복사해서 붙여 넣는다.
</details>

## 2-4. .bashrc에 alias 설정 (12:14)
[영상](https://www.youtube.com/watch?v=i7ocNBvJWIs)

**한 줄 요약:** `alias`로 긴 명령에 짧은 이름을 붙여서, ROS 환경 불러오기(`humble`)와 bashrc 다시 읽기(`sb`)를 한 단어로 만든다.

**핵심 내용**
- [0:12](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=12s) `alias 이름="내용"`으로 내가 원하는 명령을 새로 만든다.
- [0:47](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=47s) `=` 양쪽에 띄어쓰기를 하면 안 된다.
- [1:20](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=80s) alias 내용이 큰따옴표인데, 안에 echo의 큰따옴표가 또 들어가면 헷갈린다. 안쪽 큰따옴표 앞에 역슬래시 `\`를 붙여서 "문자로서의 따옴표"라고 알려 준다. 한글 자판에서 `\`는 Enter 위 `₩` 키다 ([7:40](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=460s)).
- [3:16](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=196s) `alias`만 치면 등록된 alias 목록이 나온다. `ls`도 사실 alias(`ls --color=auto`)였다.
- [3:46](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=226s) `humble` alias: setup.bash를 source 하고, 세미콜론(;)으로 이어서 echo 메시지까지 넣는다. 직접 source 대신 alias를 쓰는 이유: 한 PC를 ROS 공부, Python 공부 등 여러 용도로 쓰면 환경끼리 충돌할 수 있으니 필요할 때만 부르려고.
- [5:03](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=303s) 연습으로 넣었던 세 줄은 지우고 alias 한 줄만 남긴다. 긴 이름도 앞 몇 글자 + Tab이면 된다.
- [5:53](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=353s) `sb` alias: `source ~/.bashrc` 뒤에 "bashrc is reloaded!" 메시지. `.bashrc`를 고칠 때마다 쓴다.
- [10:58](https://www.youtube.com/watch?v=i7ocNBvJWIs&t=658s) `.bashrc`에서 `alias_test`를 지우고 source 해도 `alias_test`가 남아 있다. source는 이미 만든 alias를 지우지 않는다. 터미널을 껐다 켜야 사라진다.

**따라 하기 (Jazzy 기준)**
```bash
code ~/.bashrc                            # 맨 아래 alias 3줄 확인 (이미 있음)
# 연습 (영상 1:07): .bashrc 맨 아래에 잠깐 넣었다가 나중에 지운다
alias alias_test="echo \"alias test\""    # 화면 확인 필요
# Ctrl+S 저장 후
sb                                        # = source ~/.bashrc; echo "bashrc is reloaded!"
alias_test                                # 이름을 쳐야 실행된다 → alias test
alias                                     # 등록된 alias 전체 목록
jaz<Tab>                                  # → jazzy. "ja"만 치면 java 등과 겹친다
jazzy                                     # → ROS2 Jazzy is activated! / ROS_DOMAIN_ID=13
```

**영상과 다른 점 (이 노트북)**
- 영상의 `humble` alias는 이 노트북에서 `jazzy` alias다. 경로도 `/opt/ros/jazzy`.
- 영상은 `.bashrc`에 직접 쓴 source 줄을 지우고 alias만 남긴다. 이 노트북은 `source /opt/ros/jazzy/setup.bash` 줄이 그대로 있다. 그래서 새 터미널에서 `jazzy`를 안 쳐도 `ros2`는 된다. 하지만 ROS_DOMAIN_ID는 `jazzy`를 쳐야 13이 된다.
- `jazzy` alias 끝의 `ros_domain`은 다음 영상(2-5) 내용이다. `sb`는 영상과 같다.

**자주 하는 실수**
- `alias sb = "..."`처럼 `=` 양쪽에 공백.
- alias는 "이름을 붙여 둔 것"일 뿐이다. `.bashrc`에 `jazzy`가 있어도 그 터미널에서 `jazzy`를 직접 쳐야 실행된다.
- 안쪽 큰따옴표 앞 `\` 빠뜨림.

**확인 질문**
1. `alias sb = "source ~/.bashrc"`는 왜 안 되나?
2. `.bashrc`에서 `alias_test` 줄을 지우고 `sb`를 했는데 `alias_test`가 아직 실행된다. 왜?
3. 이 노트북에서 새 터미널을 열고 아무것도 안 쳤다. ros2 명령은 되나? ROS_DOMAIN_ID는 13인가?
<details><summary>답</summary>

1. `=` 양쪽에 공백이 있어서. `alias sb="source ~/.bashrc"`처럼 붙여 쓴다.
2. source는 파일을 다시 읽을 뿐, 이미 등록된 alias를 지우지 않는다. 새 터미널을 열면 사라진다. (영상엔 없지만 `unalias alias_test`로 바로 지울 수도 있다.)
3. ros2는 된다 (`.bashrc`의 source 줄). ROS_DOMAIN_ID는 비어 있다. `jazzy`를 쳐야 13이 된다.
</details>

## 2-5. ROS_DOMAIN_ID 설정 (2:54)
[영상](https://www.youtube.com/watch?v=fmyC7MenEBs)

**한 줄 요약:** 같은 네트워크의 남의 데이터와 섞이지 않도록, 내 장치끼리만 같은 ROS_DOMAIN_ID로 묶고 이를 alias로 자동 설정한다.

**핵심 내용**
- [0:13](https://www.youtube.com/watch?v=fmyC7MenEBs&t=13s) ROS 1과 ROS 2의 가장 큰 차이는 DDS 채택이다. ROS 1의 ROS master가 하던 일을 산업용으로 쓰이는 DDS가 맡는다.
- [0:38](https://www.youtube.com/watch?v=fmyC7MenEBs&t=38s) 그래서 같은 공유기(네트워크)에서 여럿이 실습하면, 내가 안 보낸 데이터가 보일 수 있다. 실제로 그렇다.
- [1:06](https://www.youtube.com/watch?v=fmyC7MenEBs&t=66s) ROS_DOMAIN_ID가 같은 장치끼리만 연결된다. 내 장치들만 같은 번호로 묶는다.
- [1:23](https://www.youtube.com/watch?v=fmyC7MenEBs&t=83s) `ros_domain` alias를 만들고, 그걸 `humble` alias 안에 넣는다.
- [1:47](https://www.youtube.com/watch?v=fmyC7MenEBs&t=107s) 내용은 `export ROS_DOMAIN_ID=13`. 변수 철자를 조심한다. echo 메시지는 오타를 막으려고 export 부분을 복사해서 쓴다 ([2:25](https://www.youtube.com/watch?v=fmyC7MenEBs&t=145s)).
- [2:38](https://www.youtube.com/watch?v=fmyC7MenEBs&t=158s) 저장 → `sb` → `humble` 하면 "ROS_DOMAIN_ID=13"과 "activated" 메시지가 같이 뜬다.

**따라 하기 (Jazzy 기준)**
```bash
# .bashrc 안 (이 노트북은 이미 똑같이 있음. 다시 넣지 않아도 된다)
alias ros_domain="export ROS_DOMAIN_ID=13; echo \"ROS_DOMAIN_ID=13\""
alias jazzy="source /opt/ros/jazzy/setup.bash; echo \"ROS2 Jazzy is activated!\"; ros_domain"
# 터미널에서
sb
jazzy                                         # ROS2 Jazzy is activated! / ROS_DOMAIN_ID=13
# (선택, 영상에 없음) 회사 네트워크에서 내 PC 안의 node만 보기
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
ros2 daemon stop                              # 이미 떠 있던 daemon은 예전 설정을 계속 쓴다
```

**영상과 다른 점 (이 노트북)**
- `ros_domain` alias는 영상과 같다. 영상은 이것을 `humble` alias에, 이 노트북은 `jazzy` alias에 넣었다.
- 13은 강사의 번호다. 강사는 3-1([3:43](https://www.youtube.com/watch?v=c22iaQBGl9M&t=223s))에서 "각자 다른 번호를 쓰라"고 한다. 이 노트북은 13을 쓴다. 회사에서 같은 강의를 따라 하는 사람이 있으면 번호가 겹칠 수 있다. (ROS 2 문서 권장 범위는 0~101.)
- 회사 네트워크: Jazzy에서 `ROS_AUTOMATIC_DISCOVERY_RANGE`가 비어 있으면 기본값은 SUBNET이다. 같은 subnet에서 domain 13을 쓰는 다른 사람의 node가 내 목록에 보일 수 있다.
- 내 PC 안으로만 좁히려면 `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`. Humble 자료에 자주 나오는 `ROS_LOCALHOST_ONLY=1`은 Jazzy에서 deprecated다 (켜면 "ROS_LOCALHOST_ONLY is deprecated but still honored..." 경고가 나온다. 이 노트북의 rcl에서 확인함). 쓸 거면 모든 터미널에 똑같이 설정해야 하고, 나중에 다른 PC와 통신할 때는 다시 풀어야 한다.

**자주 하는 실수**
- `ROS_DOMIAN_ID`처럼 철자가 틀리면 에러 없이 그냥 무시된다. domain은 기본값 0이 된다.
- 이 노트북은 ros2가 자동으로 되니까 `jazzy`를 깜빡하기 쉽다. 그러면 그 터미널만 domain 0이다.

**확인 질문**
1. ROS_DOMAIN_ID는 무슨 역할을 하나?
2. 터미널 A에서는 `jazzy`를 쳤고, 터미널 B에서는 안 쳤다. A에서 띄운 turtlesim이 B의 `ros2 node list`에 보이나?
3. 회사 네트워크에서 내 PC 안의 node만 보고 싶다. Jazzy에서는 어떤 변수를 쓰나?
<details><summary>답</summary>

1. 같은 번호를 쓰는 장치(node)끼리만 서로 발견하고 통신하게 묶는다.
2. 안 보인다. A는 13, B는 미설정(0)이다. B에서도 `jazzy`(또는 `ros_domain`)를 친다.
3. `export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`. `ROS_LOCALHOST_ONLY`는 Jazzy에서 deprecated.
</details>

## 3-1. Turtlesim 실행 (8:13)
[영상](https://www.youtube.com/watch?v=c22iaQBGl9M)

**한 줄 요약:** 실행 가능한 최소 단위인 node를 `ros2 run 패키지 노드`로 실행해 보고, 연습용 패키지 turtlesim을 띄운다.

**핵심 내용**
- [0:38](https://www.youtube.com/watch?v=c22iaQBGl9M&t=38s) ROS는 거북이를 좋아한다. 버전마다 거북이 그림이 있다. turtlesim은 ROS 기본 명령을 익히기 좋은 패키지다.
- [2:26](https://www.youtube.com/watch?v=c22iaQBGl9M&t=146s) 앞으로 turtlesim으로 기본 명령, 패키지 만들기, Python으로 다루기까지 길게 실습한다.
- [2:49](https://www.youtube.com/watch?v=c22iaQBGl9M&t=169s) desktop 버전을 설치했으면 이미 깔려 있다. 없으면 `sudo apt install ros-humble-turtlesim`.
- [3:43](https://www.youtube.com/watch?v=c22iaQBGl9M&t=223s) `humble` alias가 source와 ROS_DOMAIN_ID 설정을 한다. 13은 강사 번호이니 각자 다른 번호를 쓴다. 한 강의실에서 모두 13이면 설정 안 한 것과 같다.
- [4:05](https://www.youtube.com/watch?v=c22iaQBGl9M&t=245s) node는 ROS 세상에서 실행 가능한 최소 단위다.
- [4:24](https://www.youtube.com/watch?v=c22iaQBGl9M&t=264s) node 실행 명령은 `ros2 run 패키지이름 노드이름`. 설치 확인 때 쓴 `ros2 run demo_nodes_cpp talker`, `ros2 run demo_nodes_py listener`도 같은 형태다.
- [5:10](https://www.youtube.com/watch?v=c22iaQBGl9M&t=310s) `ros2 run turtlesim turtlesim_node`로 거북이 창이 뜬다. Ubuntu와 Qt 버전 관련 warning이 가끔 뜨는데 무시해도 된다.
- [6:23](https://www.youtube.com/watch?v=c22iaQBGl9M&t=383s) 새 터미널에서는 ros2를 못 찾으니 `humble`부터 친다. `alias | grep humble`로 alias 내용만 골라 본다 (`|`는 Shift + `₩`). [7:30](https://www.youtube.com/watch?v=c22iaQBGl9M&t=450s) `ros2 run turtlesim ` 뒤에서 Tab 두 번 치면 실행할 수 있는 목록이 나온다.

**따라 하기 (Jazzy 기준)**
```bash
sudo apt install ros-jazzy-turtlesim     # 이 노트북은 이미 설치됨 (1.8.4). 칠 필요 없음
# 터미널 1
jazzy                                    # source + ROS_DOMAIN_ID=13
ros2 run turtlesim turtlesim_node        # 거북이 창이 뜬다. 이 터미널은 계속 사용 중
# 터미널 2 (새로 열기)
jazzy
alias | grep jazzy                       # jazzy가 들어간 alias 줄만 보기
ros2 run turtlesim <Tab><Tab>            # draw_square  mimic  turtle_teleop_key  turtlesim_node
```

**영상과 다른 점 (이 노트북)**
- `ros-humble-turtlesim` → `ros-jazzy-turtlesim`, `alias | grep humble` → `alias | grep jazzy`.
- 영상([6:23](https://www.youtube.com/watch?v=c22iaQBGl9M&t=383s))은 새 터미널에서 ros2를 못 찾는다. 이 노트북은 `.bashrc`의 source 줄 때문에 바로 된다. 그래도 domain을 맞추려면 터미널마다 `jazzy`를 쳐야 한다.
- 강사는 13을 쓰지 말라고 하는데, 이 노트북은 13이다 (2-5 참고).

**자주 하는 실수**
- turtlesim_node를 실행한 터미널은 node가 도는 동안 계속 잡혀 있다. 다른 명령은 새 터미널에서 친다. 그 터미널에서 Ctrl+C를 누르면 node도 꺼진다.

**확인 질문**
1. `ros2 run` 뒤에 오는 두 단어는 각각 무엇인가?
2. alias 목록에서 jazzy가 들어간 줄만 보려면?
3. turtlesim 패키지로 실행할 수 있는 것들을 영상에서는 어떻게 확인했나?
<details><summary>답</summary>

1. 패키지 이름, 그 패키지의 노드(실행 파일) 이름. 예: `ros2 run turtlesim turtlesim_node`.
2. `alias | grep jazzy`.
3. `ros2 run turtlesim ` 다음에 Tab을 두 번 눌러 목록을 본다.
</details>

## 3-2. setup.bash 다시 강조 (2:43)
[영상](https://www.youtube.com/watch?v=BgFx3bjKOdQ)

**한 줄 요약:** apt로 설치한 ROS는 `/opt/ros/<배포판>`에 있고 setup.bash를 source 해야 쓸 수 있다. alias 없이 `.bashrc`에 바로 넣어도 되지만 다른 Python 환경과 충돌할 수 있다.

**핵심 내용**
- [0:10](https://www.youtube.com/watch?v=BgFx3bjKOdQ&t=10s) `sudo apt install`로 설치한 ROS 패키지는 `/opt/ros/humble`에 저장된다.
- [0:38](https://www.youtube.com/watch?v=BgFx3bjKOdQ&t=38s) 그 경로의 setup.bash를 source 해야 거기 설치된 ROS 명령을 쓸 수 있다. 우리는 이것을 alias로 잡아 두었다.
- [1:01](https://www.youtube.com/watch?v=BgFx3bjKOdQ&t=61s) 이 영상 내용은 따라 하지 않아도 된다. 참고용이다.
- [1:10](https://www.youtube.com/watch?v=BgFx3bjKOdQ&t=70s) alias가 귀찮으면, alias 없이 세 줄을 `.bashrc`에 그냥 써도 된다. 그러면 터미널을 켤 때마다 자동으로 source 된다.
- [1:27](https://www.youtube.com/watch?v=BgFx3bjKOdQ&t=87s) 주의: 모르는 충돌이 생길 수 있다. ROS 2만 쓰는 PC면 상관없다. conda나 Python venv로 딥러닝 환경을 따로 꾸미면, `.bashrc`에서 불러 둔 setup.bash가 영향을 줘서 모듈 버전 충돌이 날 수 있다 ([2:13](https://www.youtube.com/watch?v=BgFx3bjKOdQ&t=133s)).

**따라 하기 (Jazzy 기준)**
```bash
source /opt/ros/jazzy/setup.bash        # /opt/ros/jazzy에 설치된 ROS 2 명령을 이 터미널에서 쓰게 한다
# 영상의 "alias 없이 .bashrc에 바로 쓰는" 방식 (세 줄. 정확한 줄은 화면 확인 필요)
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=13                 # 화면 확인 필요
echo "ROS2 Jazzy is activated!"         # 화면 확인 필요
```

**영상과 다른 점 (이 노트북)**
- `/opt/ros/humble` → `/opt/ros/jazzy`.
- 이 노트북은 두 방식을 섞어 쓰고 있다. `.bashrc`에 source 줄이 있어서 ROS 2는 자동으로 불러오고, ROS_DOMAIN_ID는 `jazzy` alias를 쳐야 설정된다. 즉 "ros2는 되는데 domain은 0"인 터미널이 생길 수 있다.
- 이 노트북 `.bashrc`에는 conda(miniforge)도 설정되어 있다. base 자동 활성화는 꺼져 있다(`auto_activate: false`). conda base의 Python은 3.14이고 Jazzy는 3.12다. conda 환경을 켠 상태로 ROS 2 Python을 쓰면 영상이 말한 충돌이 날 수 있다.

**자주 하는 실수**
- 인터넷 자료의 `source /opt/ros/humble/setup.bash`를 그대로 복사하면 "No such file"이 난다. 이 노트북엔 jazzy만 있다.

**확인 질문**
1. `sudo apt install ros-jazzy-...`로 설치한 패키지는 어디에 들어가나?
2. alias 없이 `.bashrc`에 source를 직접 넣는 방식의 장점과 주의점은?
<details><summary>답</summary>

1. `/opt/ros/jazzy`.
2. 장점: 터미널을 열 때마다 자동으로 ROS 2가 준비된다. 주의: conda나 venv 같은 다른 Python 환경과 모듈 버전 충돌이 날 수 있다.
</details>

## 3-3. ROS2 Node (2:55)
[영상](https://www.youtube.com/watch?v=r_kXIoGeKw0)

**한 줄 요약:** turtlesim을 띄워 둔 채 다른 터미널에서 `ros2 node list`와 `ros2 node info`로 실행 중인 node와 그 node가 가진 것을 확인한다.

**핵심 내용**
- [0:21](https://www.youtube.com/watch?v=r_kXIoGeKw0&t=21s) 한 터미널에 turtlesim을 띄워 둔 상태에서 새 터미널을 열고, `humble`을 부른 뒤 `ros2 node list`.
- [0:30](https://www.youtube.com/watch?v=r_kXIoGeKw0&t=30s) node list는 "지금 실행 중인" node 목록이다. `/turtlesim`이 보인다. (0:39~0:58은 자막 없음)
- [0:58](https://www.youtube.com/watch?v=r_kXIoGeKw0&t=58s) node info로 이 node가 무엇을 제공하는지(subscriber, publisher, service server 등) 알 수 있다. 자세한 뜻은 아직 안 다룬다.
- [1:37](https://www.youtube.com/watch?v=r_kXIoGeKw0&t=97s) 같은 이름의 `/turtlesim`이 여러 개 보이면 ROS_DOMAIN_ID 문제다. 남과 같은 번호를 쓰거나, 변수 철자가 틀렸거나, 설정해 놓고 alias 안에서 안 부르고 있는 경우.
- [2:02](https://www.youtube.com/watch?v=r_kXIoGeKw0&t=122s) `echo $ROS_DOMAIN_ID`로 내가 정한 번호가 나오는지 확인한다.
- [2:20](https://www.youtube.com/watch?v=r_kXIoGeKw0&t=140s) `ros2 node info /turtlesim`: subscriber `/turtle1/cmd_vel`, publisher `/turtle1/color_sensor`, `/turtle1/pose`, 그리고 service가 많이 있다.

**따라 하기 (Jazzy 기준)**
```bash
# 터미널 1
jazzy
ros2 run turtlesim turtlesim_node
# 터미널 2 (새로 열기)
jazzy                           # 이 터미널에도 ROS_DOMAIN_ID=13
echo $ROS_DOMAIN_ID             # 13이 나와야 한다. 빈 줄이면 domain 0
ros2 node list                  # /turtlesim
ros2 node info /turtlesim       # 결과 일부 (Jazzy에서 확인):
#   Subscribers:     /turtle1/cmd_vel: geometry_msgs/msg/Twist
#   Publishers:      /turtle1/color_sensor: turtlesim/msg/Color
#                    /turtle1/pose: turtlesim/msg/Pose
#   Service Servers: /clear /kill /reset /spawn /turtle1/set_pen
#                    /turtle1/teleport_absolute /turtle1/teleport_relative ...
#   Action Servers:  /turtle1/rotate_absolute: turtlesim/action/RotateAbsolute
```

**영상과 다른 점 (이 노트북)**
- `humble` → `jazzy`.
- Jazzy에서는 같은 이름의 node가 여러 개면 `ros2 node list`가 `WARNING: Be aware that there are nodes in the graph that share an exact name, which can have unintended side effects.` 경고를 같이 띄운다 (확인함).
- 회사 네트워크(기본 SUBNET)라서, domain 13을 쓰는 다른 사람의 `/turtlesim`도 보일 수 있다. 2-5의 LOCALHOST 설명 참고.
- Jazzy의 node info에는 `/turtlesim/get_type_description` 같은 service도 보인다. 영상 화면과 목록이 조금 다를 수 있다.

**자주 하는 실수**
- `ros2 node list`가 비어 있음. 확인 순서: (1) 다른 터미널에서 turtlesim_node가 아직 실행 중인가 (Ctrl+C로 끄지 않았나). (2) 두 터미널 모두 `jazzy`를 쳤나. `echo $ROS_DOMAIN_ID`가 양쪽 다 13이어야 한다.

**확인 질문**
1. `ros2 run turtlesim turtlesim_node`로 실행했다. `ros2 node list`에 나오는 이름은?
2. `ros2 node list`가 비어 있다. 무엇을 확인하나?
3. turtlesim은 `/turtle1/cmd_vel`을 subscribe 하나, publish 하나? publish 하는 topic은?
<details><summary>답</summary>

1. `/turtlesim`. 실행 파일 이름(turtlesim_node)과 node 이름은 다를 수 있다.
2. turtlesim이 다른 터미널에서 실행 중인지, 그리고 두 터미널의 ROS_DOMAIN_ID가 같은지(`echo $ROS_DOMAIN_ID`).
3. subscribe 한다. publish 하는 것은 `/turtle1/pose`, `/turtle1/color_sensor`.
</details>

## 이 묶음 정리

| 명령 | 하는 일 |
|---|---|
| `echo $SHELL` | 지금 쓰는 shell 확인 (/bin/bash) |
| `code ~/.bashrc` | `.bashrc`를 VS Code로 열기 (영상: `subl ~/.bashrc`) |
| `source /opt/ros/jazzy/setup.bash` | 이 터미널에 ROS 2 Jazzy 환경 불러오기 |
| `source ~/.bashrc` | 고친 `.bashrc`를 지금 터미널에 다시 읽기 |
| `echo "..."` | 글자 출력 (print) |
| `alias 이름="명령"` | 긴 명령에 짧은 이름 붙이기 (`=` 양쪽 공백 금지) |
| `alias` | 등록된 alias 목록 보기 |
| `alias \| grep jazzy` | 출력 중 jazzy가 들어간 줄만 보기 |
| `sb` | `source ~/.bashrc` + "bashrc is reloaded!" |
| `ros_domain` | `export ROS_DOMAIN_ID=13` + 메시지 |
| `jazzy` | Jazzy source + 메시지 + `ros_domain` (영상: `humble`) |
| `echo $ROS_DOMAIN_ID` | 지금 터미널의 domain 번호 확인 |
| `sudo apt install ros-jazzy-turtlesim` | turtlesim 설치 (이 노트북은 이미 됨) |
| `ros2 run 패키지 노드` | node 실행. 예: `ros2 run turtlesim turtlesim_node` |
| `ros2 node list` | 지금 실행 중인 node 목록 |
| `ros2 node info /turtlesim` | node가 가진 subscriber, publisher, service, action |

**이 묶음에서 꼭 기억할 것**
- `.bashrc`는 터미널이 열릴 때 읽힌다. 고친 뒤에는 저장(Ctrl+S)하고 `sb` 또는 새 터미널.
- alias는 이름을 쳐야 실행된다. 이 노트북은 ROS 2는 자동이지만, ROS_DOMAIN_ID는 터미널마다 `jazzy`를 쳐야 13이 된다.
- node끼리 보이려면 모든 터미널의 ROS_DOMAIN_ID가 같아야 한다. 이상하면 `echo $ROS_DOMAIN_ID`부터.
- `ros2 run 패키지 노드`로 띄우고 `ros2 node list` / `ros2 node info`로 확인한다. 실행 파일 이름(turtlesim_node)과 node 이름(/turtlesim)은 다를 수 있다.

---

# 2부. Service, Topic, Action (3-4 ~ 3-9)

- 기준 환경: Ubuntu 24.04, ROS 2 **Jazzy**. 영상은 **Humble** 기준이다.
- 영상에서 "험블 부르고"라고 하는 부분은 강사의 alias `humble`이다. 이 노트북에서는 `jazzy`로 바꿔 친다.
- 출력 예시는 이 노트북에서 turtlesim을 화면 없이 띄워 직접 받은 것이다.

---

## 3-4. ROS2 Service 기초 (14:00)
[영상](https://www.youtube.com/watch?v=5WGv-F9HyEk)

**한 줄 요약:** 서비스는 client가 request를 보내면 server가 처리하고 response를 주는 방식이다. 쓰려면 먼저 서비스 타입(request와 response의 데이터형)을 알아야 한다.

**핵심 내용**
- [0:07](https://www.youtube.com/watch?v=5WGv-F9HyEk&t=7s) 서비스 개념: 한 노드의 service server에 다른 노드의 client가 request를 보낸다. server는 요청대로 행동하고 response를 준다. response는 있을 수도 없을 수도 있다.
- [1:23](https://www.youtube.com/watch?v=5WGv-F9HyEk&t=83s) turtlesim을 켠 상태에서 `ros2 service list`를 하면 서비스 목록이 나온다. `ros2 node info /turtlesim`의 Service Servers 목록과 같은 것이다.
- [2:17](https://www.youtube.com/watch?v=5WGv-F9HyEk&t=137s) 서비스를 쓰려면 서비스 타입을 알아야 한다. 타입은 int, float, string 같은 "데이터형"이다. `ros2 service type /turtle1/teleport_absolute` 결과는 `turtlesim/srv/TeleportAbsolute`.
- [3:20](https://www.youtube.com/watch?v=5WGv-F9HyEk&t=200s) 함수 비유: 함수의 입력과 리턴처럼 서비스도 데이터형이 정해져 있어야 한다. 다만 request 타입과 response 타입이 같다는 보장이 없어서 두 개가 있다.
- [5:38](https://www.youtube.com/watch?v=5WGv-F9HyEk&t=338s) turtlesim 원본 소스의 `srv` 폴더에 `TeleportAbsolute.srv` 파일이 있다. `---` 구분자 위는 request, 아래는 response. TeleportAbsolute는 위에 float32 x, y, theta가 있고 아래는 비어 있다(돌려줄 값 없음).
- [8:44](https://www.youtube.com/watch?v=5WGv-F9HyEk&t=524s) 소스를 뒤질 필요 없이 `ros2 interface show turtlesim/srv/TeleportAbsolute`로 확인한다. 데이터 정의(srv, msg)는 나중에 직접 만들어 본다고 예고.
- [9:22](https://www.youtube.com/watch?v=5WGv-F9HyEk&t=562s) 모바일 로봇(TurtleBot 등)은 바퀴 2개와 ball caster 구조다. 평면에서 위치 x, y와 바라보는 방향 theta로 자세를 나타낸다. TeleportAbsolute는 "절대 좌표 (x, y)로 보내고 theta 방향을 보게 하라"는 뜻.
- [11:21](https://www.youtube.com/watch?v=5WGv-F9HyEk&t=681s) ROS는 MKS 단위(m, kg, s)를 쓰고 각도는 radian을 선호한다. 한 바퀴는 360도 = 2π(약 6.28) rad.

**따라 하기 (Jazzy 기준)**
```bash
# 터미널 1
jazzy
ros2 run turtlesim turtlesim_node
# 터미널 2
jazzy
ros2 service list
ros2 node info /turtlesim
ros2 service type /turtle1/teleport_absolute
ros2 interface show turtlesim/srv/TeleportAbsolute
# (덤) 영상에서 GitHub로 본 원본 srv 파일은 이 노트북에도 있다
cat /opt/ros/jazzy/share/turtlesim/srv/TeleportAbsolute.srv
```

**실제 출력 예시**
```text
$ ros2 service list
/clear
/kill
/reset
/spawn
/turtle1/set_pen
/turtle1/teleport_absolute
/turtle1/teleport_relative
/turtlesim/describe_parameters
/turtlesim/get_parameter_types
/turtlesim/get_parameters
/turtlesim/get_type_description
/turtlesim/list_parameters
/turtlesim/set_parameters
/turtlesim/set_parameters_atomically

$ ros2 service type /turtle1/teleport_absolute
turtlesim/srv/TeleportAbsolute

$ ros2 interface show turtlesim/srv/TeleportAbsolute
float32 x
float32 y
float32 theta
---
```

**영상과 다른 점 (이 노트북)**
- Jazzy의 서비스 목록에는 `/turtlesim/get_type_description`이 하나 더 있다. Humble 이후 버전에서 생긴 타입 정보 조회용 서비스라서 영상 화면에는 없다. 이 강의 범위에서는 무시해도 된다.
- 13:00 부근에서 `ros2 service list` 뒤에 뭔가 붙인 명령이 나오는데 자막으로는 불분명("세리비아"). `ros2 service list -t`(타입까지 표시)로 추정한다. 이 명령은 Jazzy에서 동작 확인함.

**자주 하는 실수**
- 새 터미널에서 `jazzy`를 빼먹음. 이 노트북의 `.bashrc`는 ROS를 이미 source하므로 `ros2` 명령은 그냥 실행된다. 대신 ROS_DOMAIN_ID가 비어서 domain 0이 되고, turtlesim(domain 13)이 안 보인다. 목록이 비어 있으면 `echo $ROS_DOMAIN_ID`로 13인지 확인.
- 회사망(SUBNET discovery)에서는 domain 13을 쓰는 다른 사람의 노드가 보일 수 있다. `ros2 node list`에 `/turtlesim`이 두 개 나오면 아래 경고가 뜬다. 이때 service call이 어느 turtlesim으로 갈지 정해져 있지 않다. 실측: 같은 도메인에 turtlesim 두 개를 띄우고 `/spawn`을 4번 불렀더니 3번은 A, 1번은 B가 받았다.
  ```text
  WARNING: Be aware that there are nodes in the graph that share an exact name, which can have unintended side effects.
  /turtlesim
  /turtlesim
  ```
  혼자 연습하고 싶으면 모든 터미널에서 `jazzy` 다음에 `export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`를 치면 내 PC 안에서만 찾는다(Jazzy 방식. Humble은 `ROS_LOCALHOST_ONLY=1`).

**확인 질문**
1. 서비스에서 요청을 보내는 쪽과 받아서 처리하는 쪽을 각각 뭐라고 부르나?
2. `.srv` 파일에서 `---` 위와 아래는 각각 무엇인가? TeleportAbsolute는 왜 아래가 비어 있나?
3. theta = 1.57은 대략 몇 도인가?
<details><summary>답</summary>

1. 요청하는 쪽은 client, 처리하고 응답하는 쪽은 server.
2. 위는 request 데이터형, 아래는 response 데이터형. TeleportAbsolute는 거북이를 옮기기만 하고 돌려줄 값이 없어서 response가 비어 있다.
3. 약 90도. π(3.14) rad가 180도이므로 그 절반이다.
</details>

---

## 3-5. ROS2 Service Call 1 (5:40)
[영상](https://www.youtube.com/watch?v=qrzA0nOhELA)

**한 줄 요약:** `ros2 service call <서비스 이름> <서비스 타입> "<YAML 값>"`으로 터미널에서 client 역할을 한다. teleport_absolute로 거북이를 옮기고 reset으로 되돌린다.

**핵심 내용**
- [0:08](https://www.youtube.com/watch?v=qrzA0nOhELA&t=8s) 다른 터미널에서 `ros2 service call`을 쓰면 그 터미널이 client가 되어 turtlesim(server)에 요청한다.
- [1:06](https://www.youtube.com/watch?v=qrzA0nOhELA&t=66s) TeleportAbsolute의 request는 x, y, theta이므로 이 값을 준다. 값은 쌍따옴표로 감싸고 중괄호로 묶는다. `x:`처럼 콜론은 붙이고 한 칸 띄운 뒤 값을 쓴다. Tab 자동완성을 적극 쓰라고 함.
- [1:45](https://www.youtube.com/watch?v=qrzA0nOhELA&t=105s) 거북이 처음 위치는 약 (5.54, 5.54), theta 0(오른쪽을 봄). (2, 2)로 순간 이동하고 1.57 rad(약 90도)라서 위를 보고 도착한다.
- [2:25](https://www.youtube.com/watch?v=qrzA0nOhELA&t=145s) reset 서비스는 거북이를 원래 자리로 돌린다. 타입은 Empty. 줄 것도 받을 것도 없어서 빈 중괄호만 주면 된다.
- [3:14](https://www.youtube.com/watch?v=qrzA0nOhELA&t=194s) 실습: 서비스 이름 다음에 타입을 쓰는데, 길게 칠 필요 없이 `t` 치고 Tab. x 2, y 2, theta 1.57로 호출하면 거북이가 이동한다.
- [4:29](https://www.youtube.com/watch?v=qrzA0nOhELA&t=269s) `ros2 service list`에서 reset을 찾고 `ros2 service type /reset`으로 `std_srvs/srv/Empty`를 확인. `ros2 interface show std_srvs/srv/Empty`는 `---`만 나온다.
- [5:10](https://www.youtube.com/watch?v=qrzA0nOhELA&t=310s) `ros2 service call /reset std_srvs/srv/Empty`로 호출하면 거북이가 제자리로 돌아온다. 타입은 꼭 적어야 한다.

**따라 하기 (Jazzy 기준)**
```bash
# 터미널 1
jazzy
ros2 run turtlesim turtlesim_node
# 터미널 2
jazzy
ros2 service call /turtle1/teleport_absolute turtlesim/srv/TeleportAbsolute "{x: 2, y: 2, theta: 1.57}"
ros2 service list
ros2 service type /reset
ros2 interface show std_srvs/srv/Empty
ros2 service call /reset std_srvs/srv/Empty "{}"
# "{}" 없이 ros2 service call /reset std_srvs/srv/Empty 만 쳐도 된다 (둘 다 확인)
```

**실제 출력 예시**
```text
$ ros2 service call /turtle1/teleport_absolute turtlesim/srv/TeleportAbsolute "{x: 2, y: 2, theta: 1.57}"
waiting for service to become available...
requester: making request: turtlesim.srv.TeleportAbsolute_Request(x=2.0, y=2.0, theta=1.57)

response:
turtlesim.srv.TeleportAbsolute_Response()

$ ros2 service call /reset std_srvs/srv/Empty
waiting for service to become available...
requester: making request: std_srvs.srv.Empty_Request()

response:
std_srvs.srv.Empty_Response()
```
- response가 `TeleportAbsolute_Response()`처럼 비어 있다. srv 파일의 `---` 아래가 비어 있었기 때문이다.
- 정수 2를 줘도 `x=2.0`처럼 float로 바뀌어 들어간다.

**자주 하는 실수**
- 콜론 뒤 공백 없음: `"{x:2, y:2, theta:1.57}"`은 `x:2`를 필드 이름으로 읽어서 실패한다.
  ```text
  Failed to populate field: 'TeleportAbsolute_Request' object has no attribute 'x:2'
  ```
- 쌍따옴표 빠뜨림: `{x: 2, y: 2, theta: 1.57}`을 따옴표 없이 쓰면 셸이 공백에서 잘라서 `ros2: error: unrecognized arguments: 2, y: 2, theta: 1.57}`이 나온다.
- 서비스 타입 생략: `ros2 service call /reset`만 치면 안 된다. 이름 다음에 타입을 꼭 쓴다.

**확인 질문**
1. `ros2 service call` 뒤에 오는 세 가지를 순서대로 말해 보자.
2. `"{x:2, y:2, theta:1.57}"`은 왜 실패하나?
3. `/reset`의 타입은 무엇이고, request에 무엇을 넣어야 하나?
<details><summary>답</summary>

1. 서비스 이름(`/turtle1/teleport_absolute`), 서비스 타입(`turtlesim/srv/TeleportAbsolute`), 요청 값(YAML, 쌍따옴표로 감쌈).
2. YAML은 콜론 뒤에 공백이 있어야 key와 value로 나눈다. 공백이 없으면 `x:2` 전체를 이름으로 본다.
3. `std_srvs/srv/Empty`. 넣을 것이 없다. `"{}"`를 주거나 아예 생략한다.
</details>

---

## 3-6. ROS2 Service Call 2 (6:28)
[영상](https://www.youtube.com/watch?v=ajAOQ97_Kmk)

**한 줄 요약:** spawn 서비스로 거북이를 하나 더 만들고, `/turtle1/...`과 `/turtle2/...`처럼 namespace로 같은 이름의 서비스를 거북이별로 따로 쓴다.

**핵심 내용**
- [0:17](https://www.youtube.com/watch?v=ajAOQ97_Kmk&t=17s) `ros2 service list`를 다시 보면 이름만 있는 것(`/spawn`, `/reset` 등), 앞에 `turtle1`이 붙은 것, `turtlesim`이 붙은 것이 섞여 있다. 이 차이를 알아보자.
- [0:58](https://www.youtube.com/watch?v=ajAOQ97_Kmk&t=58s) spawn 서비스의 타입은 `turtlesim/srv/Spawn`. request는 x, y, theta(float32)와 name(string, Optional), response는 name.
- [1:32](https://www.youtube.com/watch?v=ajAOQ97_Kmk&t=92s) name을 비워서 spawn을 호출하면 response로 `turtle2`라는 이름이 돌아오고 거북이가 한 마리 더 생긴다.
- [2:08](https://www.youtube.com/watch?v=ajAOQ97_Kmk&t=128s) 서비스 목록에 `/turtle2/...`가 생겼다. 거북이가 둘이면 그냥 teleport_absolute로는 누구를 보낼지 모른다. 그래서 namespace(`turtle1`, `turtle2`)로 거북이별 서비스를 나눈다.
- [2:59](https://www.youtube.com/watch?v=ajAOQ97_Kmk&t=179s) 터미널을 다 끄면 노드도 다 꺼진다. 다시 켤 때 이름이 기억 안 나면 Tab을 두 번 눌러 후보를 본다.
- [3:41](https://www.youtube.com/watch?v=ajAOQ97_Kmk&t=221s) 실습 순서: `ros2 service type /spawn`, `ros2 interface show turtlesim/srv/Spawn`, 그리고 `ros2 service call /spawn ...`로 x 1, y 2, theta 0, name 비움.
- [5:13](https://www.youtube.com/watch?v=ajAOQ97_Kmk&t=313s) `/turtle2/teleport_absolute`로는 turtle2만, `/turtle1/teleport_absolute`로는 turtle1만 움직인다. 같은 서비스 이름이라도 namespace가 다르니 따로 쓸 수 있다. 코드를 한 번 짜고 namespace만 바꿔 재사용할 수 있다는 뜻.

**따라 하기 (Jazzy 기준)**
```bash
# 터미널 1
jazzy
ros2 run turtlesim turtlesim_node
# 터미널 2
jazzy
ros2 service list
ros2 service type /spawn
ros2 interface show turtlesim/srv/Spawn
ros2 service call /spawn turtlesim/srv/Spawn "{x: 1, y: 2, theta: 0, name: ''}"
ros2 service list
ros2 service call /turtle2/teleport_absolute turtlesim/srv/TeleportAbsolute "{x: 9, y: 9, theta: 0}"
ros2 service call /turtle1/teleport_absolute turtlesim/srv/TeleportAbsolute "{x: 5, y: 5, theta: 0}"
```
- 영상에서 turtle2에 준 x 값은 자막으로는 불분명("99만큼"). 위의 9는 예시 값이다. turtle1에 준 값도 자막으로는 불분명.

**실제 출력 예시**
```text
$ ros2 interface show turtlesim/srv/Spawn
float32 x
float32 y
float32 theta
string name # Optional.  A unique name will be created and returned if this is empty
---
string name

$ ros2 service call /spawn turtlesim/srv/Spawn "{x: 1, y: 2, theta: 0, name: ''}"
waiting for service to become available...
requester: making request: turtlesim.srv.Spawn_Request(x=1.0, y=2.0, theta=0.0, name='')

response:
turtlesim.srv.Spawn_Response(name='turtle2')

$ ros2 service list | grep turtle
/turtle1/set_pen
/turtle1/teleport_absolute
/turtle1/teleport_relative
/turtle2/set_pen
/turtle2/teleport_absolute
/turtle2/teleport_relative
/turtlesim/...   (파라미터 관련 서비스들)
```
- 정말 x 99를 주면 turtlesim 터미널에 `[WARN] ... Oh no! I hit the wall! (Clamping from [x=99.000000, ...])`가 뜨고 거북이는 벽(약 11.09)에 붙는다.

**자주 하는 실수**
- `/reset`을 부르면 turtle2도 사라진다. turtlesim 로그에 `Resetting turtlesim.` 후 turtle1만 다시 생긴다(실측). 연습 중에 reset을 하면 spawn부터 다시.
- `/turtle2/teleport_absolute` 대신 `/turtle1/...`을 써 놓고 turtle2가 왜 안 움직이냐고 헤맨다. namespace를 확인하자.
- name을 비울 때는 `name: ''`처럼 빈 따옴표를 쓴다. 바깥은 쌍따옴표, 안쪽은 홑따옴표.

**확인 질문**
1. spawn에서 name을 비워서 보내면 어떻게 되나?
2. `/turtle1/teleport_absolute`와 `/turtle2/teleport_absolute`는 타입이 같다. 무엇으로 구분하나?
3. turtle2를 만든 뒤 `/reset`을 호출하면 turtle2는 어떻게 되나?
<details><summary>답</summary>

1. turtlesim이 겹치지 않는 이름(`turtle2`)을 만들어서 response의 name으로 돌려준다.
2. namespace. 서비스 이름 앞의 `/turtle1`, `/turtle2`가 어느 거북이의 서비스인지 나타낸다.
3. 사라진다. reset은 모든 거북이를 지우고 turtle1만 처음 자리에 다시 만든다.
</details>

---

## 3-7. ROS2 Topic 1 (10:34)
[영상](https://www.youtube.com/watch?v=oogoUzsyPGE)

**한 줄 요약:** 토픽은 publisher가 계속 발행하고, 이름과 메시지 타입만 알면 누구나 구독할 수 있다. 터미널에서는 `ros2 topic list/type/info/echo`로 살펴본다.

**핵심 내용**
- [0:45](https://www.youtube.com/watch?v=oogoUzsyPGE&t=45s) 토픽 개념: 어떤 노드가 누가 듣든 말든 토픽을 발행한다. 듣고 싶은 노드는 토픽 이름과 메시지 타입만 알면 구독할 수 있다. 예: 주행 로봇에 초음파, 카메라에 온도 센서까지 붙여도 데이터 주고받는 방법은 ROS가 해결해 준다.
- [2:26](https://www.youtube.com/watch?v=oogoUzsyPGE&t=146s) 서비스와 비교: 서비스는 요청해야만 받고, 주고받은 데이터는 그 두 노드만 안다. 토픽은 누구나 열람할 수 있어서 디버그와 확장에 유리하다.
- [3:16](https://www.youtube.com/watch?v=oogoUzsyPGE&t=196s) `ros2 topic list`: `/turtle1/cmd_vel`, `/turtle1/color_sensor`, `/turtle1/pose`가 보인다. `ros2 topic type /turtle1/pose`는 `turtlesim/msg/Pose`. 토픽 타입은 토픽이 쓰는 메시지의 데이터형이다. `ros2 topic list -t`면 이름 옆에 타입까지 나온다.
- [4:11](https://www.youtube.com/watch?v=oogoUzsyPGE&t=251s) `ros2 topic info /turtle1/pose`: 발행자 1, 구독자 0("슬프게도 아무도 안 듣는다"). `ros2 topic list -v`는 Published와 Subscribed로 나눠서 보여 준다. `/turtle1/cmd_vel`은 turtle1이 들을 준비가 된(구독 중인) 토픽.
- [4:52](https://www.youtube.com/watch?v=oogoUzsyPGE&t=292s) `ros2 interface show turtlesim/msg/Pose`: x, y, theta, linear_velocity, angular_velocity 5개 값. 좌표, 방향, 속도 성분이다.
- [5:19](https://www.youtube.com/watch?v=oogoUzsyPGE&t=319s) 터미널에서 구독은 `ros2 topic echo /turtle1/pose`. 거북이가 안 움직이니 같은 값이 계속 스크롤된다. 파이썬 코드 구독은 나중에.
- [8:53](https://www.youtube.com/watch?v=oogoUzsyPGE&t=533s) `rqt_graph`: 처음엔 `/turtlesim`이 `/turtle1/pose`를 보내는 것만 보이고 받는 쪽이 없다. rqt_graph가 터미널 echo 노드를 debug용으로 보고 숨기기 때문이다. 이 숨김을 끄면 이름이 이상한 터미널 노드가 pose를 받는 게 보인다.
- [9:37](https://www.youtube.com/watch?v=oogoUzsyPGE&t=577s) echo를 켜 둔 채로 teleport_absolute(x 3, y 4, theta 2)를 호출하면 echo에 찍히는 x, y, theta가 바뀐다.

**따라 하기 (Jazzy 기준)**
```bash
# 터미널 1
jazzy
ros2 run turtlesim turtlesim_node
# 터미널 2
jazzy
ros2 topic list
ros2 topic type /turtle1/pose
ros2 topic list -t
ros2 topic info /turtle1/pose
ros2 topic list -v
ros2 interface show turtlesim/msg/Pose
ros2 topic echo /turtle1/pose        # 계속 출력된다. Ctrl+C로 종료
# 터미널 3
jazzy
rqt_graph                            # 화면 확인 필요: Hide 옵션의 Debug 체크를 해제
# 터미널 4 (터미널 2의 echo는 켜 둔 채로)
jazzy
ros2 service call /turtle1/teleport_absolute turtlesim/srv/TeleportAbsolute "{x: 3, y: 4, theta: 2}"
```
- rqt_graph에서 무엇을 클릭했는지는 자막으로는 불분명("걸 살짝 해주면"). Hide의 Debug 체크박스로 추정.

**실제 출력 예시**
```text
$ ros2 topic list -t
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
/turtle1/cmd_vel [geometry_msgs/msg/Twist]
/turtle1/color_sensor [turtlesim/msg/Color]
/turtle1/pose [turtlesim/msg/Pose]

$ ros2 topic list -v
Published topics:
 * /parameter_events [rcl_interfaces/msg/ParameterEvent] 2 publishers
 * /rosout [rcl_interfaces/msg/Log] 2 publishers
 * /turtle1/color_sensor [turtlesim/msg/Color] 1 publisher
 * /turtle1/pose [turtlesim/msg/Pose] 1 publisher

Subscribed topics:
 * /parameter_events [rcl_interfaces/msg/ParameterEvent] 2 subscribers
 * /turtle1/cmd_vel [geometry_msgs/msg/Twist] 1 subscriber

$ ros2 topic info /turtle1/pose
Type: turtlesim/msg/Pose
Publisher count: 1
Subscription count: 0

$ ros2 interface show turtlesim/msg/Pose
float32 x
float32 y
float32 theta

float32 linear_velocity
float32 angular_velocity

$ ros2 topic echo --once /turtle1/pose
x: 5.544444561004639
y: 5.544444561004639
theta: 0.0
linear_velocity: 0.0
angular_velocity: 0.0
---
```
- `--once`는 한 번만 받고 끝낸다. 영상처럼 계속 보려면 `--once` 없이 쓴다.
- `/parameter_events`가 2 publishers인 것은 ros2 CLI가 띄운 숨은 노드까지 세기 때문이다. 터미널의 pub, echo 노드는 숨은 노드라 `ros2 node list`에도 안 나온다(실측).

**영상과 다른 점 (이 노트북)**
- `ros2 topic info -v /turtle1/pose`(영상에는 없음)를 Jazzy에서 하면 `Topic type hash: RIHS01_...` 줄이 추가로 나온다. Humble에는 없는 항목이다.

**자주 하는 실수**
- turtlesim을 막 켠 직후 `ros2 topic list`나 `ros2 service list`가 비어 있거나 일부만 나올 수 있다(실측: 첫 호출에서 `/parameter_events`, `/rosout`만 나옴). 1~2초 뒤 다시 친다. 계속 비면 `jazzy`를 했는지 확인.
- `ros2 topic echo pose`처럼 이름을 줄여 쓰면 다른 토픽이 된다. `/turtle1/pose` 전체 이름을 쓴다(Tab 활용).

**확인 질문**
1. 토픽을 구독하려면 어떤 두 가지를 알아야 하나?
2. `ros2 topic list -t`와 `ros2 topic list -v`는 각각 무엇을 더 보여 주나?
3. rqt_graph에서 echo 중인 터미널이 처음에 안 보이는 이유는?
<details><summary>답</summary>

1. 토픽 이름과 메시지 타입.
2. `-t`는 토픽 이름 옆에 메시지 타입을 붙여 준다. `-v`는 발행 중인 토픽과 구독 중인 토픽을 나눠서 타입과 개수까지 보여 준다.
3. rqt_graph가 터미널 echo 노드를 debug 노드로 보고 기본으로 숨긴다. 숨김 옵션(Debug)을 끄면 보인다.
</details>

---

## 3-8. ROS2 Topic 2 (8:44)
[영상](https://www.youtube.com/watch?v=itVFjF-G1E0)

**한 줄 요약:** turtlesim은 `/turtle1/cmd_vel`(geometry_msgs/msg/Twist)을 구독한다. `ros2 topic pub`으로 직접 속도 명령을 발행해 거북이를 움직인다.

**핵심 내용**
- [0:09](https://www.youtube.com/watch?v=itVFjF-G1E0&t=9s) turtlesim이 구독하는 토픽 중 cmd_vel은 command velocity의 약자. ROS에서 주행 쪽은 대부분 cmd_vel을 쓴다. 타입은 `geometry_msgs/msg/Twist`로 turtlesim 전용이 아니라 ROS가 제공하는 공용 메시지다.
- [0:42](https://www.youtube.com/watch?v=itVFjF-G1E0&t=42s) `ros2 interface show geometry_msgs/msg/Twist`: 3차원 벡터(Vector3) 두 개. 첫째 linear(x, y, z), 둘째 angular(x, y, z).
- [1:26](https://www.youtube.com/watch?v=itVFjF-G1E0&t=86s) linear는 x, y, z 각 축 방향의 속도. angular는 각 축을 중심으로 한 회전 속도. x축 회전은 roll, y축은 pitch, z축은 yaw.
- [2:43](https://www.youtube.com/watch?v=itVFjF-G1E0&t=163s) 터미널에서 구독은 `ros2 topic echo`, 발행은 `ros2 topic pub`. `--once`는 한 번만 발행. 토픽 이름, 타입, 값 순서. linear.x 2만 주면 거북이가 앞으로 간다. 한 번만 받아도 움직이는 건 turtlesim 코드가 그렇게 짜여 있어서다(구독하는 쪽 코드에 따라 다름).
- [3:41](https://www.youtube.com/watch?v=itVFjF-G1E0&t=221s) 회전은 angular.z(단위 rad/s). angular.z 1.8과 linear.x 2를 같이 주면 회전하면서 가서 호를 그린다.
- [4:02](https://www.youtube.com/watch?v=itVFjF-G1E0&t=242s) 계속 움직이게 하려면 `--rate` 옵션을 쓴다. (4:04~4:29 자막 없음)
- [6:42](https://www.youtube.com/watch?v=itVFjF-G1E0&t=402s) 실습: linear.x를 0으로 하면 제자리에서 돈다. `--rate 1`로 1 Hz마다 보내면 계속 돈다. Ctrl+C로 멈춘다. linear.x 2에 `--rate 1`이면 원을 계속 그린다.
- [7:31](https://www.youtube.com/watch?v=itVFjF-G1E0&t=451s) 다른 터미널을 열어 같은 명령을 Ctrl+Shift+V로 붙여넣고 angular.z만 3.6으로 바꿔 동시에 발행한다. 두 명령이 섞여서 움직임이 겹쳐 나타난다. rqt_graph에서 두 터미널이 `/turtle1/cmd_vel`을 동시에 쏘는 게 보인다.

**따라 하기 (Jazzy 기준)**
```bash
# 터미널 1
jazzy
ros2 run turtlesim turtlesim_node
# 터미널 2
jazzy
ros2 topic list -t
ros2 interface show geometry_msgs/msg/Twist
# 앞으로 (한 번만 발행)
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"
# 돌면서 앞으로 (호)
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"
# 제자리 회전을 1 Hz로 계속. Ctrl+C로 멈춤
ros2 topic pub --rate 1 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"
# 원을 계속 그림
ros2 topic pub --rate 1 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"
# 터미널 3 (터미널 2의 --rate 명령은 켜 둔 채로)
jazzy
ros2 topic pub --rate 1 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 3.6}}"
# 터미널 4
jazzy
ros2 topic info /turtle1/cmd_vel
rqt_graph                            # 화면 확인 필요
```

**실제 출력 예시**
```text
$ ros2 interface show geometry_msgs/msg/Twist
# This expresses velocity in free space broken into its linear and angular parts.

Vector3  linear
	float64 x
	float64 y
	float64 z
Vector3  angular
	float64 x
	float64 y
	float64 z

$ ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"
Waiting for at least 1 matching subscription(s)...
publisher: beginning loop
publishing #1: geometry_msgs.msg.Twist(linear=geometry_msgs.msg.Vector3(x=2.0, y=0.0, z=0.0), angular=geometry_msgs.msg.Vector3(x=0.0, y=0.0, z=0.0))

# 두 터미널에서 --rate 1로 동시에 발행할 때
$ ros2 topic info /turtle1/cmd_vel
Type: geometry_msgs/msg/Twist
Publisher count: 2
Subscription count: 1
```
- `--once`로 linear.x 2.0을 한 번 보낸 뒤 pose의 x가 5.54에서 7.56으로 약 2 늘었다. turtlesim은 받은 속도로 약 1초 동안 움직인다.

**영상과 다른 점 (이 노트북)**
- Jazzy에서는 `--once`일 때 구독자를 1개 찾을 때까지 기다리는 게 기본값이다(`ros2 topic pub -h`의 `-w` 설명). 그래서 `Waiting for at least 1 matching subscription(s)...` 줄이 먼저 찍힌다. 영상 화면과 출력이 조금 다를 수 있다. turtlesim이 꺼져 있으면 이 줄에서 계속 기다린다.

**자주 하는 실수**
- 중괄호 짝: `"{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"`. 안쪽 중괄호 두 개와 바깥 중괄호 하나가 필요하고, linear와 angular 사이에 콤마가 있다. 영상에서도 "타이핑이 길어지니 조심"이라고 함.
- 여기서도 콜론 뒤 한 칸 띄우기, 전체를 쌍따옴표로 감싸기.
- `--rate`로 켜 둔 터미널을 잊으면 거북이가 계속 돈다. 그 터미널에서 Ctrl+C.
- turtlesim은 평면이라 linear.z, angular.x, angular.y는 넣어도 의미가 없다. 직진은 linear.x, 회전은 angular.z.

**확인 질문**
1. cmd_vel의 메시지 타입과 그 안의 두 벡터 이름은?
2. 거북이를 제자리에서 계속 돌게 하려면 어떤 값과 옵션을 줘야 하나?
3. 두 터미널이 같은 cmd_vel에 동시에 발행하면 어떻게 되고, 이를 어떻게 확인하나?
<details><summary>답</summary>

1. `geometry_msgs/msg/Twist`. linear(x, y, z)와 angular(x, y, z).
2. linear.x는 0, angular.z에 회전 속도(예: 1.8 rad/s)를 주고 `--rate 1`처럼 계속 발행한다.
3. turtlesim이 두 명령을 번갈아 받아 움직임이 겹쳐 나타난다. `ros2 topic info /turtle1/cmd_vel`의 Publisher count가 2가 되고, rqt_graph에서 두 터미널 노드가 보인다.
</details>

---

## 3-9. ROS2 Action (9:56)
[영상](https://www.youtube.com/watch?v=1jFswxDooGM)

**한 줄 요약:** action은 goal을 보내면 중간 과정을 feedback으로 받고 끝나면 result를 받는 방식으로, service와 topic을 섞은 것이다. turtlesim의 `/turtle1/rotate_absolute`로 실습한다.

**핵심 내용**
- [0:23](https://www.youtube.com/watch?v=1jFswxDooGM&t=23s) ROS에서 "실시간스럽게" 데이터를 주고받는 방식은 service, topic, action 세 가지. 산업용 실시간 의미는 아니다. parameter 같은 것은 비실시간.
- [1:01](https://www.youtube.com/watch?v=1jFswxDooGM&t=61s) action 구조: client가 server에 목표(goal)를 보내고, 다 하면 결과(result)를 받는다. 중간 과정은 feedback으로 받는다. 예: (0, 0)에 있는 로봇에게 (10, 10)으로 가라고 하고, 가는 동안 지금 어디쯤인지 알려 준다.
- [2:12](https://www.youtube.com/watch?v=1jFswxDooGM&t=132s) goal과 result는 service로, feedback과 상태(status)는 topic으로 되어 있다. 그래서 action은 service와 topic이 섞인 것.
- [2:49](https://www.youtube.com/watch?v=1jFswxDooGM&t=169s) turtlesim에도 action server가 있다. `turtle_teleop_key`를 켜면 화살표 키는 cmd_vel 토픽으로 움직이고, F 주변의 G, B, V, C, D, E, R, T 키는 절대 각도로 회전시킨다. rqt_graph에 action, feedback 같은 글자가 보이는데 이것이 RotateAbsolute(절대 각도 회전) action이다.
- [4:15](https://www.youtube.com/watch?v=1jFswxDooGM&t=255s) `ros2 action list`에 rotate_absolute가 뜬다. `-t`를 주면 타입 `turtlesim/action/RotateAbsolute`까지. `ros2 interface show`로 보면 구분자 `---`가 두 개라서 goal, result, feedback 세 부분으로 나뉜다.
- [5:14](https://www.youtube.com/watch?v=1jFswxDooGM&t=314s) 터미널에서 보내려면 `ros2 action send_goal <action 이름> <타입> "{theta: 값}"`. goal이 theta 하나뿐이다. 보내면 제자리에서 돌고, 터미널에 goal, result, 성공 여부가 나온다.
- [6:48](https://www.youtube.com/watch?v=1jFswxDooGM&t=408s) 실습: teleop 터미널을 클릭해 활성화해야 키가 먹는다. G를 누르면 0도로 돌고 turtlesim 터미널에 "Rotation goal completed"가 뜬다. 도는 중에 다른 키를 누르면 메시지가 달라지고, F를 누르면 멈춘다.
- [7:35](https://www.youtube.com/watch?v=1jFswxDooGM&t=455s) teleop을 Ctrl+C로 끄고 `ros2 action list`, `ros2 interface show turtlesim/action/RotateAbsolute`, `ros2 action send_goal`로 theta 3.14, 0.0을 보낸다. rqt_graph는 새로고침해야 보이고, teleop을 켜면 cmd_vel이 추가되는 등 실행한 것에 따라 그래프가 바뀐다.

**따라 하기 (Jazzy 기준)**
```bash
# 터미널 1
jazzy
ros2 run turtlesim turtlesim_node
# 터미널 2
jazzy
ros2 run turtlesim turtle_teleop_key
# 이 터미널을 클릭해 둔 상태에서: 화살표 = 이동, G/B/V/C/D/E/R/T = 절대 각도 회전, F = 회전 취소, Q = 종료
# 터미널 3
jazzy
rqt_graph                            # 화면 확인 필요: 그래프가 안 바뀌면 새로고침
# 터미널 4
jazzy
ros2 action list
ros2 action list -t
ros2 interface show turtlesim/action/RotateAbsolute
ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 3.14}"
ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 0.0}"
# (영상에는 없음) feedback까지 터미널에서 보기
ros2 action send_goal --feedback /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 1.57}"
```

**실제 출력 예시**
```text
$ ros2 run turtlesim turtle_teleop_key
Reading from keyboard
---------------------------
Use arrow keys to move the turtle.
Use g|b|v|c|d|e|r|t keys to rotate to absolute orientations. 'f' to cancel a rotation.
'q' to quit.

$ ros2 action list -t
/turtle1/rotate_absolute [turtlesim/action/RotateAbsolute]

$ ros2 interface show turtlesim/action/RotateAbsolute
# The desired heading in radians
float32 theta
---
# The angular displacement in radians to the starting position
float32 delta
---
# The remaining rotation in radians
float32 remaining

$ ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 3.14}"
Waiting for an action server to become available...
Sending goal:
     theta: 3.14

Goal accepted with ID: 37e9f042739b40978f801ab7ee75095d

Result:
    delta: -3.135999917984009

Goal finished with status: SUCCEEDED

$ ros2 action send_goal --feedback /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 1.57}"
...
Feedback:
    remaining: 1.5380001068115234
...
Feedback:
    remaining: 0.018000006675720215

Result:
    delta: -1.5360000133514404

Goal finished with status: SUCCEEDED
```
- 회전 중에 새 goal을 보내면 이전 goal은 `Goal finished with status: ABORTED`로 끝나고, turtlesim 터미널에 `Rotation goal received before a previous goal finished. Aborting previous goal`이 뜬다(실측). 영상 7:09의 "도는 중에 딴 거 누르면 메시지가 달라진다"가 이것이다.

**영상과 다른 점 (이 노트북)**
- 영상은 "G가 0, B가 45도"라고 말한다. 실측하면 B는 -45도(오른쪽 아래, 약 -0.785 rad)이고 R은 90도(위)다. 키보드에서 F를 둘러싼 키 배치 방향 그대로라고 보면 된다. G 오른쪽(0), T 오른쪽 위, R 위, E 왼쪽 위, D 왼쪽, C 왼쪽 아래, V 아래, B 오른쪽 아래. (R, B만 실측, 나머지는 같은 규칙)
- 9:33의 "EXIT로 끄고"는 자막으로는 불분명. teleop은 Q, 나머지는 Ctrl+C나 창 닫기로 끈다.

**자주 하는 실수**
- teleop 키를 눌러도 안 움직임: 키 입력은 teleop을 실행한 터미널이 활성화되어 있어야 받는다. turtlesim 창이 아니라 그 터미널을 클릭.
- `send_goal`에 action 이름만 쓰고 타입을 빠뜨림. 이름 다음에 `turtlesim/action/RotateAbsolute`를 꼭 쓴다(Tab 활용).
- theta를 도(degree)로 넣음: 90을 넣으면 90 rad가 된다. 90도는 1.57.

**확인 질문**
1. `ros2 interface show turtlesim/action/RotateAbsolute`의 세 부분은 각각 무엇인가?
2. action은 service와 topic의 어떤 부분을 합친 것인가?
3. 거북이가 돌고 있는 중에 새 goal을 보내면 어떻게 되나?
<details><summary>답</summary>

1. 첫째 goal(theta, 목표 방향), 둘째 result(delta, 시작 자세 대비 회전량), 셋째 feedback(remaining, 남은 회전량).
2. goal을 보내고 result를 받는 부분은 service, 진행 중 feedback과 상태(status)를 알려 주는 부분은 topic.
3. 이전 goal은 ABORTED로 끝나고 새 goal대로 돈다.
</details>

---

## 이 묶음 정리

**Topic, Service, Action 비교**

| 구분 | 통신 방향 | 응답 | 피드백 | 언제 쓰나 | turtlesim 예 |
|---|---|---|---|---|---|
| Topic | publisher에서 subscriber로 한 방향. 여러 명이 발행하고 여러 명이 구독 가능 | 없음 | 없음 | 센서값, 속도 명령처럼 계속 흐르는 데이터 | `/turtle1/pose`(발행), `/turtle1/cmd_vel`(구독) |
| Service | client가 request, server가 response (1회 왕복) | 있음 (비어 있을 수도 있음) | 없음 | 한 번 요청하고 바로 끝나는 일 | `/turtle1/teleport_absolute`, `/spawn`, `/reset`, `/kill` |
| Action | client가 goal을 보내고, server가 feedback과 result를 돌려줌 | 있음 (result) | 있음 (진행 중 계속) | 오래 걸리고 중간 상황이 궁금한 일, 취소가 필요할 수 있는 일 | `/turtle1/rotate_absolute` (teleop의 G, B, V, C, D, E, R, T 키) |

**이번 묶음 명령어**

| 명령 | 하는 일 |
|---|---|
| `jazzy` | ROS 2 Jazzy source, ROS_DOMAIN_ID=13 설정. 새 터미널마다 |
| `echo $ROS_DOMAIN_ID` | 지금 터미널의 domain 확인 (13이어야 함) |
| `ros2 run turtlesim turtlesim_node` | turtlesim 실행 |
| `ros2 run turtlesim turtle_teleop_key` | 키보드 조종 (화살표 = cmd_vel, G/B/V/C/D/E/R/T = rotate action, F 취소, Q 종료) |
| `ros2 node list` | 노드 목록. 같은 이름 노드가 두 개면 경고 |
| `ros2 node info /turtlesim` | 노드의 publisher, subscriber, service, action 목록 |
| `ros2 service list` | 서비스 목록 (`-t`로 타입까지) |
| `ros2 service type <서비스>` | 서비스 타입 확인 |
| `ros2 service call <서비스> <타입> "<YAML>"` | 서비스 요청 보내기 (client 역할) |
| `ros2 interface show <타입>` | srv, msg, action 정의 보기 (`---`로 구역 구분) |
| `ros2 topic list` | 토픽 목록 (`-t` 타입 표시, `-v` 발행/구독 구분) |
| `ros2 topic type <토픽>` | 토픽 메시지 타입 확인 |
| `ros2 topic info <토픽>` | 타입과 publisher, subscriber 수 (`-v`로 상세) |
| `ros2 topic echo <토픽>` | 터미널에서 구독 (`--once`로 한 번만) |
| `ros2 topic pub --once <토픽> <타입> "<YAML>"` | 한 번만 발행 |
| `ros2 topic pub --rate 1 <토픽> <타입> "<YAML>"` | 1 Hz로 계속 발행 (Ctrl+C로 중지) |
| `rqt_graph` | 노드와 토픽 연결을 그림으로 보기 |
| `ros2 action list` | action 목록 (`-t`로 타입까지) |
| `ros2 action send_goal <action> <타입> "<YAML>"` | goal 보내기 (`--feedback`으로 진행 상황까지) |

**이 묶음에서 꼭 기억할 것**
- 처음 보는 통신은 `list`로 이름 찾기, `type`(또는 `-t`)으로 타입 찾기, `ros2 interface show`로 구조 보기 순서로 접근한다.
- Service는 한 번 묻고 답 받기, Topic은 계속 흘려보내기, Action은 목표를 주고 중간 보고와 최종 결과 받기.
- 터미널에서 값을 줄 때는 전체를 쌍따옴표로 감싸고, 콜론 뒤에 한 칸 띄운다. 각도는 radian.
- 새 터미널마다 `jazzy`. 회사망에서는 남의 노드가 섞일 수 있으니 이상하면 `ros2 node list`부터 본다.

---

# 3부. Python으로 Topic 구독과 발행, Service Client (4-1 ~ 5-2)

이 노트북에서 실습하는 방법 (모든 영상 공통)
- 터미널 1: `jazzy` → `ros2 run turtlesim turtlesim_node`
- 터미널 2: `jazzy` → `python3 파일이름.py`
- 영상은 Humble + Jupyter Notebook을 쓴다. 이 노트북은 Jazzy이고 Jupyter가 없다. 그래서 아래 참고 코드는 모두 `.py` 파일로 바꿨고, Jazzy에서 turtlesim과 실제로 돌려 봤다.

---

## 4-1. Python으로 Topic 구독하기 (13:05)
[영상](https://www.youtube.com/watch?v=usR-PxTxPgQ)

**한 줄 요약:** rclpy로 노드를 만들고 `create_subscription`으로 `/turtle1/pose`를 받아 콜백에서 출력한다. `spin_once`는 한 번, `spin`은 계속 받는다.

**핵심 내용**
- [0:15](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=15s) Jupyter를 켜기 전에 그 터미널에서 `humble`(ROS 환경)을 먼저 부른다. turtlesim은 다른 터미널에서 켜 둔다.
- [1:12](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=72s) 구독하려면 두 가지를 알아야 한다. 토픽 이름(`/turtle1/pose`)과 데이터 타입(`turtlesim/msg/Pose`). 그래서 `import rclpy as rp`, `from turtlesim.msg import Pose`. rclpy는 ROS Client Library for Python.
- [2:05](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=125s) `rp.init()`으로 시작하고 `rp.create_node('sub_test')`로 노드를 만든다. 이 한 줄만으로 `ros2 node list`에 `/sub_test`가 보인다.
- [3:02](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=182s) 콜백 함수를 준비한다. 토픽이 들어올 때마다 실행된다. 메시지 전체와 x, y, theta를 따로 출력한다.
- [3:35](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=215s) `create_subscription(Pose, '/turtle1/pose', callback, 10)`. rqt_graph를 열면 turtlesim → `/turtle1/pose` → sub_test 연결이 보인다.
- [4:17](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=257s) `rp.spin_once(node)`는 한 번만 받고, `rp.spin(node)`은 계속 받는다. 멈추려면 Jupyter의 Interrupt(터미널의 Ctrl+C와 같음)를 누른다. KeyboardInterrupt 에러가 뜨는 건 정상. Jupyter는 이렇게 계속 들어오는 데이터를 보는 데는 안 어울린다 ([12:18](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=738s)).
- [6:15](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=375s) Jupyter 주의: `rp.init()`을 두 번 실행하면 에러. 커널을 Restart 해야 한다. 콜백을 고쳐도 이미 등록된 옛 함수가 남아 있어서 반영이 안 된다. 이때도 커널 재시작 ([10:53](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=653s)).
- [8:42](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=522s) 마지막 인자 10은 "데이터가 쌓여도 10개까지 쌓아 둬라"라는 뜻(QoS depth). spin_once 결과는 `x 5.54, y 5.54, theta 0`처럼 나온다 ([10:03](https://www.youtube.com/watch?v=usR-PxTxPgQ&t=603s)).

**먼저 직접 짜 보기**
- `sub_test` 노드를 만들어 `/turtle1/pose`(turtlesim/msg/Pose)를 구독한다.
- 콜백에서 메시지 전체를 출력하고, x, y, theta도 한 줄씩 따로 출력한다.
- 먼저 `spin_once`로 한 번 받고, 그다음 `spin`으로 계속 받는다. Ctrl+C로 멈춘다.
- 예상 출력: `/turtle1/pose : turtlesim.msg.Pose(x=5.544444561004639, y=5.544444561004639, theta=0.0, ...)`, `X : 5.544...` 같은 줄이 계속 반복된다. 실행 중에 다른 터미널(`jazzy` 후)에서 `ros2 node list` 하면 `/sub_test`가 보인다.

<details><summary>참고 코드 (Jazzy에서 실행 확인)</summary>

```python
import rclpy as rp
from turtlesim.msg import Pose

rp.init()                               # rclpy 시작 (한 프로그램에서 한 번만)
test_node = rp.create_node('sub_test')  # 'sub_test'라는 노드를 만든다


def callback(data):                     # 토픽이 들어올 때마다 실행되는 함수
    print('--->')
    print('/turtle1/pose :', data)      # 메시지 통째로
    print('X :', data.x)                # 필드 하나씩
    print('Y :', data.y)
    print('Theta :', data.theta)


# (데이터 타입, 토픽 이름, 콜백, QoS depth=10)
test_node.create_subscription(Pose, '/turtle1/pose', callback, 10)

rp.spin_once(test_node)   # 메시지 한 번만 처리하고 돌아온다

try:
    rp.spin(test_node)    # 계속 처리한다. Ctrl+C로 멈춤
except KeyboardInterrupt:
    pass

test_node.destroy_node()
rp.try_shutdown()         # Ctrl+C 뒤에도 에러 없이 종료
```
실행: `python3 sub_pose.py` (터미널에서 jazzy 먼저)
</details>

**코드 한 줄씩**

| 코드 | 하는 일 |
|---|---|
| `import rclpy as rp` | rclpy를 `rp`라는 짧은 이름으로 쓴다 |
| `from turtlesim.msg import Pose` | 받을 메시지 타입을 가져온다 |
| `rp.init()` | rclpy 시작. 한 프로세스에서 한 번만 |
| `rp.create_node('sub_test')` | 노드를 만든다. `rclpy.node.Node` 객체를 돌려준다 |
| `def callback(data)` | 메시지가 오면 spin이 이 함수를 불러 준다. `data`가 Pose 메시지 |
| `create_subscription(Pose, '/turtle1/pose', callback, 10)` | 타입, 토픽 이름, 콜백, QoS depth. 10은 아직 처리 못 한 메시지를 최대 10개까지 보관한다는 뜻 |
| `rp.spin_once(test_node)` | 들어온 일 하나를 처리하고 돌아온다 |
| `rp.spin(test_node)` | 멈출 때까지 계속 처리한다 |
| `destroy_node()`, `rp.try_shutdown()` | 노드 정리, rclpy 종료 (`.py`에서 추가한 부분) |

**영상과 다른 점 (이 노트북)**
- `humble` 대신 `jazzy`. 둘 다 ROS_DOMAIN_ID=13을 쓴다.
- Jupyter 셀 대신 `.py` 파일. 영상의 셀을 위에서부터 순서대로 이어 붙이면 된다.
- Jupyter에서만 생기는 문제는 `.py`에서는 없다. `rp.init()` 두 번 에러(Jazzy 메시지: `RuntimeError: Context.init() must only be called once`)와 콜백 수정 미반영이 그렇다. `.py`는 실행할 때마다 새 프로세스라서 커널 재시작과 같은 효과다.
- Interrupt 대신 Ctrl+C. Jazzy에서는 Ctrl+C 뒤에 `rp.shutdown()`을 부르면 `RCLError: failed to shutdown: rcl_shutdown already called` 에러가 난다(직접 확인). 그래서 `rp.try_shutdown()`을 썼다.
- (선택) 영상처럼 Jupyter로 하고 싶으면 sudo 없이 이렇게 한다. 한 번만:
  ```bash
  python3 -m venv --system-site-packages ~/ros2_study/.venv
  source ~/ros2_study/.venv/bin/activate
  pip install notebook ipykernel
  ```
  쓸 때마다: 새 터미널에서 `jazzy` → `source ~/ros2_study/.venv/bin/activate` → `jupyter notebook`. `jazzy`를 한 터미널에서 켜야 rclpy가 import 된다. venv 안의 pip는 PEP 668에 막히지 않는다. `--system-site-packages` 덕분에 시스템 numpy, matplotlib도 그대로 보인다. (venv에서 rclpy, numpy, matplotlib import 되는 것까지 확인했다. `pip install` 단계는 실제로 해 보지 않았다.)

**확인 질문**
1. 토픽 구독 코드를 짜기 전에 꼭 알아야 하는 두 가지는? 어떻게 확인하나?
2. `spin_once`와 `spin`은 어떻게 다른가?
3. `create_subscription`의 마지막 인자 `10`은 무슨 뜻인가?
<details><summary>답</summary>

1. 토픽 이름(`/turtle1/pose`)과 데이터 타입(`turtlesim/msg/Pose`). `ros2 topic list -t`로 둘 다 보이고, 필드는 `ros2 interface show turtlesim/msg/Pose`로 본다 (x, y, theta, linear_velocity, angular_velocity).
2. `spin_once`는 콜백 하나를 처리하고 바로 돌아온다. `spin`은 Ctrl+C(또는 예외)로 멈출 때까지 계속 콜백을 처리한다.
3. QoS depth. 처리 못 한 메시지가 쌓여도 최대 10개까지 보관한다.
</details>

---

## 4-2. 받는 Topic 수 제한하기 (3:32)
[영상](https://www.youtube.com/watch?v=z0aJ_yTxv2o)

**한 줄 요약:** 함수 밖 카운터 변수를 콜백에서 `global`로 늘리다가, 정한 수가 되면 예외를 일으켜 `spin`을 스스로 멈추게 한다.

**핵심 내용**
- [0:09](https://www.youtube.com/watch?v=z0aJ_yTxv2o&t=9s) Jupyter에서 `spin`을 걸면 그 셀이 계속 멈춰 있어서 다른 코드를 못 돌린다. 그렇다고 한 번만 받으면, 로봇이 아직 안 움직였을 때의 첫 데이터라 쓸모가 적다.
- [0:47](https://www.youtube.com/watch?v=z0aJ_yTxv2o&t=47s) 받는 횟수를 제한하는 쉬운 방법은 카운터. 함수 안 변수는 함수가 끝나면 없어지니까, 함수 밖에 변수를 두고 `global`로 가져온다.
- [1:00](https://www.youtube.com/watch?v=z0aJ_yTxv2o&t=60s) 카운터가 일정 수를 넘으면 예외(exception)를 일으킨다. 그러면 `spin`이 알아서 멈춘다.
- [1:36](https://www.youtube.com/watch?v=z0aJ_yTxv2o&t=96s) `cnt = 0`을 밖에 두고, 콜백 안에서 `global cnt`, 실행될 때마다 1씩 증가.
- [2:01](https://www.youtube.com/watch?v=z0aJ_yTxv2o&t=121s) 군더더기를 빼고 x, y만 보기 좋게 출력한다. 어떤 출력 문법을 썼는지는 자막으로는 불분명 (아래 코드는 f-string).
- [2:31](https://www.youtube.com/watch?v=z0aJ_yTxv2o&t=151s) 카운트가 3 이상이면 `raise Exception('Subscription Stop')`.
- [2:53](https://www.youtube.com/watch?v=z0aJ_yTxv2o&t=173s) 커널을 재시작하고, 이번엔 `spin_once` 없이 `spin`만 건다. 몇 번 받고 예외로 잘 멈춘다 ([3:10](https://www.youtube.com/watch?v=z0aJ_yTxv2o&t=190s)).

**먼저 직접 짜 보기**
- 4-1 코드에서 콜백만 바꾼다. 함수 밖에 `cnt = 0`을 두고 콜백이 불릴 때마다 1씩 늘린다.
- 콜백은 `cnt`, x, y를 한 줄로 출력한다 (소수 둘째 자리까지).
- 3번 받으면 예외를 일으켜 `spin`을 빠져나오고, 예외 메시지를 출력한 뒤 정리하고 끝낸다.
- 예상 출력: `> cnt: 1  X: 5.54  Y: 5.54` 가 cnt 3까지 세 줄, 그다음 `멈춤: Subscription Stop`. Ctrl+C 없이 스스로 끝난다.

<details><summary>참고 코드 (Jazzy에서 실행 확인)</summary>

```python
import rclpy as rp
from turtlesim.msg import Pose

rp.init()
test_node = rp.create_node('sub_test')

cnt = 0   # 함수 밖에 둔 변수. 콜백이 끝나도 값이 남는다


def callback(data):
    global cnt              # 밖의 cnt를 함수 안에서 바꾸려면 global
    cnt += 1
    print(f'> cnt: {cnt}  X: {data.x:.2f}  Y: {data.y:.2f}')
    if cnt >= 3:            # 3번 받았으면
        raise Exception('Subscription Stop')  # 예외를 일으켜 spin을 빠져나간다


test_node.create_subscription(Pose, '/turtle1/pose', callback, 10)

try:
    rp.spin(test_node)      # spin_once 대신 spin. 3번 받고 스스로 멈춘다
except Exception as e:
    print('멈춤:', e)

test_node.destroy_node()
rp.shutdown()
```
실행: `python3 sub_count.py` (터미널에서 jazzy 먼저)
</details>

**코드 한 줄씩**

| 코드 | 하는 일 |
|---|---|
| `cnt = 0` (함수 밖) | 콜백이 끝나도 값이 남는 카운터 |
| `global cnt` | 함수 안에서 밖의 `cnt`를 바꾸겠다는 선언 |
| `cnt += 1` | 메시지 하나 받을 때마다 1 증가 |
| `f'{data.x:.2f}'` | 소수 둘째 자리까지 출력 |
| `raise Exception('Subscription Stop')` | 예외가 콜백 밖, `spin` 밖으로 나가면서 `spin`이 멈춘다 |
| `rp.spin(test_node)` | 이번엔 `spin_once` 없이 `spin`만 |
| `try: ... except Exception` | 멈춘 뒤 프로그램이 에러로 죽지 않게 받아 준다 (`.py`에서 추가) |

**영상과 다른 점 (이 노트북)**
- Jupyter에서는 예외가 셀에 빨간 에러로 뜨고 끝난다. `.py`에서는 그대로 두면 traceback을 내며 종료되므로 `try/except`로 받아서 `멈춤: Subscription Stop`만 출력하고 정리했다.
- 영상은 `cnt`를 0으로 되돌리려고 커널을 재시작한다. `.py`는 다시 실행하면 자동으로 0부터.

**확인 질문**
1. 콜백 안에서 `global cnt` 없이 `cnt += 1`을 하면 어떻게 되나?
2. 콜백 안에서 일으킨 예외로 왜 `spin`이 멈추나?
3. 이 영상에서 `spin_once` 대신 카운터 + `spin`을 쓴 이유는?
<details><summary>답</summary>

1. `UnboundLocalError`. 함수 안에서 대입하면 파이썬은 그 이름을 지역 변수로 본다. 아직 값이 없는 지역 변수에 1을 더하려니 에러가 난다.
2. 콜백은 `spin`이 부른 함수다. 콜백에서 난 예외가 `spin` 밖까지 전달되면서 `spin`이 끝난다.
3. `spin_once`는 한 번만 받아서, 로봇이 움직이기 전 첫 데이터만 볼 수 있다. `spin`만 걸면 Jupyter 셀이 영원히 멈춘다. 카운터를 쓰면 원하는 만큼만 받고 스스로 멈춘다.
</details>

---

## 4-3. ROS2 Topic 발행하기 (10:16)
[영상](https://www.youtube.com/watch?v=2-xduBIROA4)

**한 줄 요약:** `Twist` 메시지를 만들어 값을 넣고 `create_publisher`로 `/turtle1/cmd_vel`에 발행한다. 여러 번 보낼 때는 `create_timer`로 일정 간격마다 발행한다.

**핵심 내용**
- [0:28](https://www.youtube.com/watch?v=2-xduBIROA4&t=28s) 거북이를 움직이려고 `cmd_vel` 토픽을 발행한다. 타입은 `geometry_msgs/msg/Twist`. `from geometry_msgs.msg import Twist`, 노드 이름은 `pub_test`.
- [0:45](https://www.youtube.com/watch?v=2-xduBIROA4&t=45s) `msg = Twist()`로 인스턴스를 만든다(인스턴스화). `print(msg)` 하면 기본값이 보인다. linear, angular 둘 다 Vector3(3차 벡터)이고 x, y, z가 모두 0.0.
- [1:58](https://www.youtube.com/watch?v=2-xduBIROA4&t=118s) `msg.linear.x = 2.0`처럼 필드를 바꾸고 다시 print 하면 그 값만 바뀌어 있다.
- [2:11](https://www.youtube.com/watch?v=2-xduBIROA4&t=131s) 노드에서 `create_publisher(Twist, '/turtle1/cmd_vel', ...)`로 퍼블리셔를 만들고 `publish(msg)` 하면 한 번 간다. 거북이가 한 번 움직인다.
- [2:31](https://www.youtube.com/watch?v=2-xduBIROA4&t=151s) 여러 번 보내려면 보통 타이머를 쓴다. 토픽은 일정 시간 간격으로 보내는 경우가 많다. 타이머도 콜백 함수(timer callback)가 필요하다. 카운터로 몇 번 보내고 멈추게 한다.
- [3:20](https://www.youtube.com/watch?v=2-xduBIROA4&t=200s) `create_timer(0.1, timer_callback)`. 0.1은 100ms마다 실행이라는 뜻. 또 중요한 것: `destroy_node()`는 노드를 없애는 종료 함수 ([3:33](https://www.youtube.com/watch?v=2-xduBIROA4&t=213s)).
- [5:39](https://www.youtube.com/watch?v=2-xduBIROA4&t=339s) Jupyter 팁: 셀 마지막 줄에 변수만 쓰면 print 없이 내용이 보인다. 함수 괄호 안에서 Shift+Tab을 누르면 사용법이 뜬다 ([6:47](https://www.youtube.com/watch?v=2-xduBIROA4&t=407s)).
- [9:42](https://www.youtube.com/watch?v=2-xduBIROA4&t=582s) 주기를 1.0으로 바꿔도, 이미 만든 타이머 때문에 반영이 안 될 때가 있다. 그때는 커널 재시작. 파이썬 파일로 실행하면 매번 새로 시작하니 이런 일이 없다.

**먼저 직접 짜 보기**
- `pub_test` 노드를 만들고 `Twist` 메시지를 만든다. 기본값을 print 하고, `linear.x = 2.0`, `angular.z = 2.0`으로 바꾼 뒤 다시 print 한다.
- `/turtle1/cmd_vel`에 한 번 발행한다. 거북이가 원호를 그리며 잠깐 움직여야 한다.
- 그다음 1초 주기 타이머로 4번 더 발행하고, 매번 카운트를 출력한 뒤 예외로 멈춘다.
- 예상 출력: Twist 두 줄(전부 0.0, 그다음 x=2.0과 z=2.0), `1` `2` `3` `4`, `멈춤: Publisher Stop`. 거북이는 약 5초 동안 빙글빙글 움직인다.
- 힌트: `.py`에서는 퍼블리셔를 만들자마자 보내면 메시지가 사라진다. 아래 "영상과 다른 점" 참고.

<details><summary>참고 코드 (Jazzy에서 실행 확인)</summary>

```python
import time
import rclpy as rp
from geometry_msgs.msg import Twist

rp.init()
test_node = rp.create_node('pub_test')

msg = Twist()            # Twist 인스턴스. 처음엔 모든 값이 0.0
print(msg)
msg.linear.x = 2.0       # 앞으로 2.0
msg.angular.z = 2.0      # 반시계로 2.0 rad/s 회전
print(msg)

# (데이터 타입, 토픽 이름, QoS depth=10)
pub = test_node.create_publisher(Twist, '/turtle1/cmd_vel', 10)

# .py에서만 필요: turtlesim과 연결되기 전에 보내면 메시지가 사라진다
while pub.get_subscription_count() == 0:
    time.sleep(0.1)

pub.publish(msg)         # 한 번 발행 → 거북이가 1초 정도 움직임

cnt = 0


def timer_callback():    # 타이머 주기마다 실행되는 함수
    global cnt
    cnt += 1
    print(cnt)
    pub.publish(msg)
    if cnt > 3:          # 4번 발행하고 멈춤
        raise Exception('Publisher Stop')


timer_period = 1.0       # 초 단위. 영상은 처음 0.1(100ms), 나중에 1.0
timer = test_node.create_timer(timer_period, timer_callback)

try:
    rp.spin(test_node)
except Exception as e:
    print('멈춤:', e)

test_node.destroy_node() # 노드 정리
rp.shutdown()
```
실행: `python3 pub_cmd_vel.py` (터미널에서 jazzy 먼저)
</details>

**코드 한 줄씩**

| 코드 | 하는 일 |
|---|---|
| `from geometry_msgs.msg import Twist` | cmd_vel의 메시지 타입 |
| `msg = Twist()` | 메시지 인스턴스. 모든 필드 0.0 |
| `msg.linear.x = 2.0`, `msg.angular.z = 2.0` | 필드에 값 넣기. float 필드이므로 `2.0`처럼 쓴다 |
| `create_publisher(Twist, '/turtle1/cmd_vel', 10)` | 타입, 토픽 이름, QoS depth로 퍼블리셔를 만든다 |
| `pub.get_subscription_count()` | 지금 연결된 구독자 수. 0이 아닐 때까지 기다린다 (`.py`에서 추가) |
| `pub.publish(msg)` | 메시지 한 번 보내기 |
| `def timer_callback()` | 타이머 주기마다 spin이 불러 주는 함수 |
| `create_timer(timer_period, timer_callback)` | `timer_period`초마다 콜백 실행 |
| `raise Exception('Publisher Stop')` | 4번 보내고 `spin`을 멈춘다 |
| `destroy_node()` | 노드를 없앤다 (종료 함수) |
| `rp.shutdown()` | rclpy 종료 (`.py`에서 추가) |

**영상과 다른 점 (이 노트북)**
- Jupyter에서는 셀을 사람이 하나씩 실행하니까 그 사이에 turtlesim과 연결(discovery)이 끝난다. `.py`는 바로 다음 줄에서 보내기 때문에 첫 메시지가 사라진다. 직접 확인: 기다리는 코드 없이, 또 `time.sleep(1.0)` 후에 보내도 거북이가 안 움직였다. `get_subscription_count()`로 기다리니 4번 모두 움직였다 (연결까지 0.1~2.4초 걸림).
- 영상은 이전 영상의 노드가 남아 있어서 Jupyter에서 그 노트북을 Shutdown 한다. `.py`라면 이전 스크립트를 Ctrl+C 하면 된다.
- Jupyter의 "마지막 줄 자동 표시"는 `.py`에 없다. `print()`를 쓴다.
- Shift+Tab 대신 터미널에서 `python3 -m pydoc rclpy.node.Node.create_publisher` 하면 인자 목록이 나온다 (jazzy 먼저).
- 타이머 주기를 바꿀 때 커널 재시작 대신 스크립트를 다시 실행하면 된다.

**확인 질문**
1. `Twist()`를 만들고 바로 print 하면 무엇이 보이나?
2. `create_timer(0.1, timer_callback)`의 0.1은 무슨 뜻인가?
3. `.py`에서 `create_publisher` 바로 다음 줄의 `publish`가 거북이를 못 움직이는 이유와 해결법은?
<details><summary>답</summary>

1. `linear`, `angular` 두 개의 Vector3. 각각 x, y, z가 모두 0.0.
2. 0.1초(100ms)마다 `timer_callback`을 실행한다. 단, `spin`이 돌고 있어야 실행된다.
3. 아직 turtlesim의 구독자와 연결(discovery)이 안 끝나서 메시지가 사라진다. `while pub.get_subscription_count() == 0: time.sleep(0.1)`로 연결을 기다린 뒤 보낸다.
</details>

---

## 5-1. ROS2 Service Client 다루기 1 (10:07)
[영상](https://www.youtube.com/watch?v=IQy2kyraAR4)

**한 줄 요약:** `create_client`로 `/turtle1/teleport_absolute` 서비스 클라이언트를 만들고, Request에 x, y, theta를 넣어 `call_async`로 보낸다. 사용법은 공식 문서에서 찾는다.

**핵심 내용**
- [0:15](https://www.youtube.com/watch?v=IQy2kyraAR4&t=15s) 이번엔 service client만 다룬다. 이미 있는 서비스 서버를 이용하는 쪽이다. service server 만들기는 나중에 패키지 만들 때.
- [1:00](https://www.youtube.com/watch?v=IQy2kyraAR4&t=60s) 쓸 서비스는 터미널에서 써 봤던 `teleport_absolute`. 타입은 `turtlesim/srv/TeleportAbsolute`. 노드 이름은 `client_test`.
- [2:23](https://www.youtube.com/watch?v=IQy2kyraAR4&t=143s) `create_publisher` 같은 함수가 무엇이 있고 어떻게 쓰는지는 공식 문서가 가장 정확하다. 블로그, 유튜브는 시간이 지나면 옛날 내용이 된다.
- [2:40](https://www.youtube.com/watch?v=IQy2kyraAR4&t=160s) 문서를 보면 `rclpy.create_node`는 `Node`를 리턴한다. 그러니 `test_node`는 `Node` 클래스. `Node` 문서에 `create_client`, `create_publisher`, `create_subscription`, `create_timer` 등이 다 있다. 다 해석하라는 게 아니라 "이런 함수가 있구나" 정도로 읽어 보라는 것.
- [7:01](https://www.youtube.com/watch?v=IQy2kyraAR4&t=421s) 서비스 이름이 길어서 변수에 넣고, `test_node.create_client(TeleportAbsolute, 서비스이름)`을 `cli`로 받는다.
- [7:31](https://www.youtube.com/watch?v=IQy2kyraAR4&t=451s) 서비스 정의: `---` 위가 request(x, y, theta), 아래가 response(비어 있음). `TeleportAbsolute.Request()`를 `req`로 받아 `req.x`, `req.y`, `req.theta`(예: 3.14)를 바꾼다.
- [8:22](https://www.youtube.com/watch?v=IQy2kyraAR4&t=502s) `cli.call_async(req)`로 보내고 `spin_once` 하면 거북이가 지정한 좌표로 순간이동한다.
- [8:59](https://www.youtube.com/watch?v=IQy2kyraAR4&t=539s) `cli.wait_for_service()`: 서비스 서버가 아직 안 떠 있으면 뜰 때까지 기다린다. `call_async`가 돌려준 future는 응답이 오면 `done()`이 True가 된다. 응답을 기다리는 것이지 액션처럼 동작하는 건 아니다. 출력은 PC 성능에 따라 영상과 조금 다를 수 있다.

**먼저 직접 짜 보기**
- `client_test` 노드에서 `/turtle1/teleport_absolute` 클라이언트를 만든다.
- Request에 x=1.0, y=1.0, theta=3.14를 넣고 print 한다.
- 서버를 기다린 뒤 `call_async`로 보내고, `future.done()`이 True가 될 때까지 `spin_once`를 반복한다. 매번 `future.done()`과 `future.result()`를 출력한다.
- 예상 출력: `turtlesim.srv.TeleportAbsolute_Request(x=1.0, y=1.0, theta=3.14)`, 그다음 `True turtlesim.srv.TeleportAbsolute_Response()` (그 전에 `False None`이 몇 줄 나올 수도 있다). 거북이는 왼쪽 아래 (1, 1)에서 왼쪽을 보고 있다.

<details><summary>참고 코드 (Jazzy에서 실행 확인)</summary>

```python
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
```
실행: `python3 client_teleport.py` (터미널에서 jazzy 먼저)
</details>

**코드 한 줄씩**

| 코드 | 하는 일 |
|---|---|
| `from turtlesim.srv import TeleportAbsolute` | 서비스 타입 (`.msg`가 아니라 `.srv`) |
| `rp.create_node('client_test')` | `rclpy.node.Node`를 돌려준다. 그래서 `create_client`를 쓸 수 있다 |
| `create_client(TeleportAbsolute, service_name)` | 서비스 타입과 이름으로 클라이언트를 만든다 |
| `TeleportAbsolute.Request()` | 요청 메시지. 필드는 x, y, theta (float) |
| `cli.wait_for_service()` | 서버가 보일 때까지 기다린다 |
| `future = cli.call_async(req)` | 요청을 보내고 기다리지 않고 바로 돌아온다. 결과는 나중에 future에 들어온다 |
| `future.done()` | 응답이 왔으면 True |
| `rp.spin_once(test_node)` | 들어온 응답을 처리한다. spin이 없으면 future가 끝나지 않는다 |
| `future.result()` | 응답 메시지. 이 서비스는 response가 비어 있어서 `TeleportAbsolute_Response()` |
| `destroy_node()`, `rp.shutdown()` | 정리 (`.py`에서 추가) |

**영상과 다른 점 (이 노트북)**
- 영상 앞부분은 `create_client` 다음 셀에서 바로 `call_async` + `spin_once`를 한다. Jupyter는 셀 사이에 시간이 있어서 된다. `.py`에서 그렇게 하면 요청이 사라진다. 직접 확인: `wait_for_service()` 없이 보내니 3초 기다려도 `future.done()`이 False였고 거북이도 안 움직였다. 그래서 영상 끝에서 설명하는 `wait_for_service()`와 `future.done()` 반복을 처음부터 넣었다.
- 영상은 Humble용 공식 문서를 본다. 이 노트북은 Jazzy이니 docs.ros.org에서 rclpy 문서를 볼 때 Jazzy 버전을 고른다. 오프라인으로는 `python3 -m pydoc rclpy.node.Node` (jazzy 먼저)로 같은 설명을 볼 수 있다 (확인함).
- Jupyter의 자동 완성(점 찍고 Tab) 대신, VS Code나 위의 pydoc을 쓴다.

**확인 질문**
1. `rp.create_node()`가 돌려주는 것은 무엇이고, 그걸 알면 무엇이 좋은가?
2. `ros2 interface show turtlesim/srv/TeleportAbsolute`에서 `---`의 위와 아래는 각각 무엇인가?
3. `call_async`를 부른 직후 거북이가 바로 움직이나? 무엇이 더 필요한가?
<details><summary>답</summary>

1. `rclpy.node.Node` 객체. Node 문서(또는 pydoc)를 보면 `create_client`, `create_publisher`, `create_subscription`, `create_timer` 같은 쓸 수 있는 함수와 인자를 알 수 있다.
2. 위는 request(`float32 x`, `float32 y`, `float32 theta`), 아래는 response. 이 서비스는 response가 비어 있다.
3. 아니다. `call_async`는 보내기만 하고 돌아온다. 서버가 보이는지 `wait_for_service()`로 확인하고, `spin_once`(또는 spin)를 돌려야 응답이 처리되고 `future.done()`이 True가 된다.
</details>

---

## 5-2. ROS2 Service Client 다루기 2 (10:29)
[영상](https://www.youtube.com/watch?v=zFP1CWR6aFY)

**한 줄 요약:** 5-1을 직접 실습한다. `ros2 service list -t`로 이름과 타입을 확인하고, `wait_for_service(timeout_sec=1.0)` 반복으로 서버가 늦게 떠도 기다렸다가 요청한다.

**핵심 내용**
- [0:11](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=11s) 수업의 `humble` alias = ROS_DOMAIN_ID를 13으로 + `/opt/ros/humble/setup.bash` source. turtlesim 터미널, Jupyter 터미널 모두 해야 한다. 그래야 Python에서 ROS를 쓸 수 있다 ([1:54](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=114s)).
- [3:23](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=203s) `ros2 service list -t`로 `/turtle1/teleport_absolute`와 타입 `turtlesim/srv/TeleportAbsolute`를 확인한다. 이걸 보고 `from turtlesim.srv import TeleportAbsolute`.
- [4:52](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=292s) 서비스 이름이 길어서 변수에 넣고, `test_node.create_client(TeleportAbsolute, service_name)`으로 클라이언트를 만든다.
- [5:56](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=356s) `TeleportAbsolute.Request()`로 요청을 만든다. `ros2 interface show turtlesim/srv/TeleportAbsolute`의 `---` 위가 request(값 3개), 아래가 response(비어 있음).
- [7:01](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=421s) `req.x = 3.0`만 바꾸고 `call_async` → `spin_once`. y가 0이라 거북이가 화면 맨 아래로 간다.
- [8:10](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=490s) 좌표를 9로 바꿀 때 float로 맞춘다. `9.0`, `float(9)`, `9.` 모두 된다 (이 부분 말은 자막으로는 일부 불분명).
- [8:35](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=515s) `while not cli.wait_for_service(timeout_sec=1.0): print('Waiting for service')`. 1초씩 기다리며 서버가 없으면 알려 준다. 루프를 빠져나오면 서버 준비 완료이니 `call_async`.
- [9:21](https://www.youtube.com/watch?v=zFP1CWR6aFY&t=561s) 테스트: turtlesim을 끄고 실행하면 계속 기다린다. turtlesim을 켜자마자 넘어간다. 실제 로봇은 서버가 늦게 뜰 수 있으니 이런 코드를 넣어 두면 좋다.

**먼저 직접 짜 보기**
- `client_test` 노드에서 `/turtle1/teleport_absolute` 클라이언트를 만들고, Request의 x만 9.0으로 바꾼다 (y, theta는 0.0).
- 서버가 없으면 1초마다 `Waiting for service`를 출력하며 기다린다.
- 서버가 보이면 요청을 보내고, 응답이 오면 `done: True ...`를 출력한다.
- 테스트: turtlesim을 끈 상태로 실행하고, 몇 초 뒤 터미널 1에서 turtlesim을 켠다.
- 예상 출력: `Waiting for service` 여러 줄 → `done: True turtlesim.srv.TeleportAbsolute_Response()`. 새로 뜬 거북이가 바로 (9, 0) 오른쪽 아래로 순간이동한다.

<details><summary>참고 코드 (Jazzy에서 실행 확인)</summary>

```python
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
```
실행: `python3 client_wait.py` (터미널에서 jazzy 먼저)
</details>

**코드 한 줄씩**

| 코드 | 하는 일 |
|---|---|
| `req.x = 9.0` | float 필드라 반드시 float로 넣는다 |
| `cli.wait_for_service(timeout_sec=1.0)` | 최대 1초 기다린다. 서버가 보이면 True, 아니면 False |
| `while not ...: print('Waiting for service')` | 서버가 뜰 때까지 1초마다 알리며 반복 |
| `future = cli.call_async(req)` | 서버 준비가 끝난 뒤 요청을 보낸다 |
| `while not future.done(): rp.spin_once(test_node)` | 응답이 올 때까지 spin |
| `destroy_node()`, `rp.shutdown()` | 정리 (`.py`에서 추가) |

**영상과 다른 점 (이 노트북)**
- 영상의 `humble` alias는 이 노트북의 `jazzy` alias와 구조가 같다: `source /opt/ros/jazzy/setup.bash` + `ROS_DOMAIN_ID=13`. 영상 말처럼 터미널마다 해야 한다.
- 영상은 `req.x = 3.0`으로 한 번 보낸 다음(5-1 코드와 같은 흐름), 9.0과 기다리기 코드를 실습한다. 참고 코드는 뒤쪽만 담았다.
- Jazzy에서 `req.x = 9`(int)로 넣으면 대입할 때는 에러가 안 난다. 그런데 보내는 순간 프로세스가 `Assertion 'PyFloat_Check(field)' failed`로 죽었다 (직접 확인). `ROS_PYTHON_CHECK_FIELDS=1`을 켜면 대입할 때 바로 `AssertionError: The 'x' field must be of type 'float'`가 난다. 영상 말대로 항상 `9.0`처럼 쓴다.
- 서버가 이미 떠 있어도 연결 확인에 1초가 넘게 걸리면 `Waiting for service`가 한두 번 찍힐 수 있다 (직접 확인). 정상이다.
- turtlesim 끄기는 터미널 1에서 Ctrl+C, 다시 켜기는 `ros2 run turtlesim turtlesim_node`.

**확인 질문**
1. 코드를 짜기 전에 서비스 이름과 타입을 한 번에 확인하는 명령은?
2. `cli.wait_for_service(timeout_sec=1.0)`는 무엇을 돌려주고, 위 while 문은 어떻게 동작하나?
3. Jazzy에서 `req.x = 9`라고 쓰면 어떻게 되나?
<details><summary>답</summary>

1. `ros2 service list -t`. request/response 필드는 `ros2 interface show turtlesim/srv/TeleportAbsolute`로 본다.
2. 1초 안에 서버가 보이면 True, 아니면 False. False면 `Waiting for service`를 출력하고 다시 1초 기다린다. True가 되면 루프를 빠져나와 요청을 보낸다.
3. 대입은 통과하지만 `call_async`로 보낼 때 프로세스가 죽는다. float 필드에는 `9.0`, `float(9)`, `9.`처럼 float를 넣는다.
</details>

---

## 이 묶음 정리

**publisher / subscriber / service client 코드의 공통 뼈대**

| 단계 | publisher (4-3) | subscriber (4-1, 4-2) | service client (5-1, 5-2) |
|---|---|---|---|
| 타입 import | `from geometry_msgs.msg import Twist` | `from turtlesim.msg import Pose` | `from turtlesim.srv import TeleportAbsolute` |
| 시작 | `rp.init()` | `rp.init()` | `rp.init()` |
| 노드 | `rp.create_node('pub_test')` | `rp.create_node('sub_test')` | `rp.create_node('client_test')` |
| 통신 객체 | `create_publisher(Twist, '/turtle1/cmd_vel', 10)` | `create_subscription(Pose, '/turtle1/pose', callback, 10)` | `create_client(TeleportAbsolute, '/turtle1/teleport_absolute')` |
| 데이터 | `msg = Twist()`, `msg.linear.x = 2.0` | 콜백 인자 `data.x`, `data.y` | `req = TeleportAbsolute.Request()`, `req.x = 1.0` |
| 연결 기다리기 (.py) | `get_subscription_count()` | 필요 없음 (오면 받음) | `wait_for_service()` |
| 보내기/받기 | `pub.publish(msg)` (타이머 콜백에서 반복) | spin이 `callback(data)`를 불러 줌 | `future = cli.call_async(req)` |
| 돌리기 | `rp.spin(node)` (타이머 실행) | `rp.spin_once(node)` / `rp.spin(node)` | `while not future.done(): rp.spin_once(node)` |
| 멈추기 | 카운터 + `raise Exception` | Ctrl+C 또는 카운터 + `raise Exception` | future가 끝나면 루프 종료 |
| 정리 | `destroy_node()`, `rp.shutdown()` | 같음 (Ctrl+C 뒤엔 `rp.try_shutdown()`) | 같음 |

**이 묶음에서 꼭 기억할 것**
- 순서는 항상 같다: `init` → `create_node` → `create_publisher/subscription/client` → `spin` → `destroy_node` → `shutdown`.
- 콜백(구독, 타이머)과 서비스 응답은 `spin`이 돌아야 처리된다. spin이 없으면 아무것도 안 들어온다.
- 이름과 타입은 `ros2 topic list -t`, `ros2 service list -t`로, 필드는 `ros2 interface show`로 확인한다. float 필드에는 `2.0`처럼 float를 넣는다.
- `.py`에서는 연결될 때까지 기다린다 (`get_subscription_count()`, `wait_for_service()`). Jupyter에서는 셀 사이의 시간이 이걸 가려 준다.

---

# 4부. ROS 유저를 위한 Python (P-1 ~ P-9)

**이 컴퓨터에서 실행하는 법 (Jupyter 없음)**
- 강사는 Jupyter에서 한 줄씩 실행한다. 우리는 코드를 `.py` 파일로 저장하고 `python3 파일이름.py`로 실행한다.
- Jupyter는 셀 마지막 줄의 값을 자동으로 보여 준다. `.py`에서는 `print()`를 써야 보인다. 예: `tmp.__dict__` 대신 `print(tmp.__dict__)`.
- `plt.show()`를 만나면 그림 창이 뜬다. 창을 닫아야 다음 줄이 실행된다.
- 창 없이 확인하려면 `plt.show()` 자리에 `plt.savefig("a.png")`를 쓴다. 또는 `MPLBACKEND=Agg python3 파일이름.py`로 돌린다. 이때 뜨는 "non-GUI backend" UserWarning은 정상이다.
- `figsize=(12, 6)`이 화면보다 크면 숫자를 줄인다. 강사도 자기 PC에 맞추라고 한다.
- 참고 코드는 모두 `~/lite6_project/study/ROS2_입문강의_코드/P/` 폴더에 있다. 전부 `MPLBACKEND=Agg python3 -I 파일.py`로 실행해서 아래 출력을 확인했다.
- 변수 이름(`amp`, `freq`, `bias`, `end_time`, `ts`)과 class 이름은 자막에서 추정했다. 화면 속 코드와 조금 다를 수 있다.

---

## P-1. ROS 유저를 위한 Python (4:14)
[영상](https://www.youtube.com/watch?v=25r5obNWjwY)

**한 줄 요약:** ROS가 처음이면 Python으로 시작하자. 그리고 ROS 예제와 공식 문서를 읽으려면 class 문법은 꼭 알아야 한다.

**핵심 내용**
- [0:51](https://www.youtube.com/watch?v=25r5obNWjwY&t=51s) ROS를 할 때 C++와 Python 중 뭘 써야 하냐는 질문이 많다.
- [1:17](https://www.youtube.com/watch?v=25r5obNWjwY&t=77s) 강사의 조언: ROS가 처음이면 Python으로 접근하는 게 좋다.
- [1:25](https://www.youtube.com/watch?v=25r5obNWjwY&t=85s) 이유: ROS에서 배울 기능이 많고, 하드웨어 공부도 시작해야 한다. 그때 언어 장벽에 막히면 안 된다.
- [1:44](https://www.youtube.com/watch?v=25r5obNWjwY&t=104s) ROS 기본 기능을 붙여 보고 작은 toy project를 할 때 Python은 편하고 유용하다.
- [1:59](https://www.youtube.com/watch?v=25r5obNWjwY&t=119s) "ROS는 C++로 해야 한다"는 말을 들었어도 Python으로 먼저 하고, 그다음 C++로 한 번 더 해 보길 권한다. 둘 다 처음이면 더더욱 Python.
- [3:00](https://www.youtube.com/watch?v=25r5obNWjwY&t=180s) 강사는 기본 문법 강의를 좋아하지 않는다. 그래도 class만큼은 Python에 집중해서 다룬다.
- [3:27](https://www.youtube.com/watch?v=25r5obNWjwY&t=207s) 인터넷에서 찾는 ROS 예제 코드는 class로 된 경우가 아주 많다.
- [3:40](https://www.youtube.com/watch?v=25r5obNWjwY&t=220s) class 기본 용어와 문법을 알아야 ROS 공식 문서를 볼 때 부담이 덜하다.

**먼저 직접 짜 보기**
- 이 영상에는 코드가 없다. 다음 영상을 위해 환경만 확인한다.
- `p1_check_env.py`를 만들고 Python, numpy, matplotlib 버전을 `print`한다.
- 예상 출력: `python 3.12.x`, `numpy 1.26.x`, `matplotlib 3.6.x`.
- 강의 코드는 numpy와 matplotlib만 있으면 돈다 (P-3에서 강사가 말함). 따로 설치할 것은 없다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
import sys
import numpy as np
import matplotlib

print("python", sys.version.split()[0])
print("numpy", np.__version__)
print("matplotlib", matplotlib.__version__)
```
출력:
```
python 3.12.3
numpy 1.26.4
matplotlib 3.6.3
```
</details>

**ROS 2와 연결:** rclpy 예제 node는 대부분 `class MinimalPublisher(Node):` 모양이다. P-4 ~ P-9는 이 한 줄과 그 안의 `__init__`, `self`, `super()`를 읽기 위한 준비다.

**확인 질문**
1. 강사가 ROS 입문자에게 Python을 먼저 권하는 이유는?
2. 기본 문법 강의를 싫어하는 강사가 class만큼은 따로 다루는 이유는?
<details><summary>답</summary>

1. ROS 기능과 하드웨어만으로도 배울 게 많다. 언어 장벽까지 겹치면 막힌다. Python으로 먼저 익히고 C++로 다시 해 보면 된다.
2. 인터넷의 ROS 예제 코드가 class로 된 경우가 많다. 공식 문서를 읽을 때도 class 용어를 알아야 한다.
</details>

---

## P-2. 삼각함수 그리기 (8:06)
[영상](https://www.youtube.com/watch?v=u0plbq2QUnE)

**한 줄 요약:** `y = A * sin(2*pi*f*t) + b`에서 A, f, b의 뜻을 알고, numpy로 for 문 없이 값 600개를 한 번에 계산해 그린다.

**핵심 내용**
- [0:07](https://www.youtube.com/watch?v=u0plbq2QUnE&t=7s) 그릴 식은 `y = A * sin(2*pi*f*t) + b`. 처음에는 b를 0으로 둔다.
- [1:49](https://www.youtube.com/watch?v=u0plbq2QUnE&t=109s) f가 1이면 1초에 한 번 출렁인다. f는 frequency이고 단위는 Hz다. f가 2면 1초에 두 번.
- [2:38](https://www.youtube.com/watch?v=u0plbq2QUnE&t=158s) A는 amplitude. 중심에서 최고점까지의 거리다. sin의 최고값은 원래 1이다.
- [2:51](https://www.youtube.com/watch?v=u0plbq2QUnE&t=171s) b는 bias. 그래프 전체를 위로 올리거나 아래로 내린다.
- [3:10](https://www.youtube.com/watch?v=u0plbq2QUnE&t=190s) matplotlib와 numpy를 import한다. `np.arange(0, 6, 0.01)`은 0부터 6까지 0.01 간격이다. 6은 포함하지 않는다. 그래서 0 ~ 5.99, 600개. [4:35](https://www.youtube.com/watch?v=u0plbq2QUnE&t=275s) `t.shape`로 보면 `(600,)`.
- [4:47](https://www.youtube.com/watch?v=u0plbq2QUnE&t=287s) `y = np.sin(np.pi * t)`. t 600개에 상수를 곱해 sin에 넣으면 y 600개가 바로 나온다. for 문을 안 돌려도 된다.
- [5:22](https://www.youtube.com/watch?v=u0plbq2QUnE&t=322s) 해석: `np.pi * t`를 `2*pi*f*t`와 맞춰 보면 f = 0.5. 초당 0.5번, 즉 2초에 한 번 출렁인다.
- [6:07](https://www.youtube.com/watch?v=u0plbq2QUnE&t=367s) f 같은 설정을 바꾸려면 t1, y1을 다시 계산해야 한다 (슬라이드에 쓴 f 값은 자막으로는 불분명). [6:48](https://www.youtube.com/watch?v=u0plbq2QUnE&t=408s) 이게 귀찮으니 A, f, b, t를 받는 `draw_sin` 함수로 만든다.

**먼저 직접 짜 보기**
- `t = np.arange(0, 6, 0.01)`을 만들고 `t.shape`, 처음 3개 값, 마지막 값을 출력한다.
- `y = np.sin(np.pi * t)`를 만들고 `y.shape`를 출력한다.
- 예상: `(600,)`, `[0. 0.01 0.02]`, `5.99`, `(600,)`.
- 그림을 그려서 6초 동안 3번(2초에 한 번) 출렁이는지 본다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0, 6, 0.01)   # 0부터 6 전까지 0.01 간격 (6은 포함 안 함)
print(t.shape)
print(t[:3], round(t[-1], 2))

y = np.sin(np.pi * t)       # for 문 없이 600개를 한 번에 계산
print(y.shape)
print(t[50], y[50])         # pi*t = 2*pi*0.5*t 이니까 f = 0.5 -> t=0.5초에 최댓값 1

plt.figure(figsize=(12, 6))
plt.plot(t, y)
plt.show()                  # 창 없이 확인하려면 plt.savefig("p2_sin.png")
```
출력:
```
(600,)
[0.   0.01 0.02] 5.99
(600,)
0.5 1.0
```
그림: 창 1개. 0 ~ 6초 동안 sin이 3번 출렁인다.
</details>

**확인 질문**
1. `y = 2 * np.sin(2 * np.pi * 3 * t) + 1`에서 A, f, b는? 1초에 몇 번 출렁이고, 최댓값과 최솟값은?
2. `np.arange(0, 6, 0.01)`은 몇 개이고 마지막 값은?
3. `np.sin(np.pi * t)`의 frequency는?
<details><summary>답</summary>

1. A = 2, f = 3, b = 1. 1초에 3번. 최대 3, 최소 -1.
2. 600개. 마지막 값은 5.99. 끝값 6은 포함하지 않는다.
3. `2*pi*f*t = pi*t`이므로 f = 0.5 Hz. 2초에 한 번.
</details>

---

## P-3. 삼각함수 그리기 실습 (7:37)
[영상](https://www.youtube.com/watch?v=FORblGmoeys)

**한 줄 요약:** P-2를 직접 쳐 보고, 매번 다시 계산하는 대신 `draw_sin(t, A, f, b)` 함수를 만들어 값만 바꿔 그린다.

**핵심 내용**
- [0:11](https://www.youtube.com/watch?v=FORblGmoeys&t=11s) 환경은 상관없다. Ubuntu venv, Windows Anaconda, Mac miniconda, Colab 다 된다. numpy와 matplotlib만 있으면 된다. 강사는 Jupyter를 쓰지만 우리는 `.py` 파일로 한다.
- [0:56](https://www.youtube.com/watch?v=FORblGmoeys&t=56s) `import matplotlib.pyplot as plt`, `import numpy as np`.
- [1:13](https://www.youtube.com/watch?v=FORblGmoeys&t=73s) `t = np.arange(0, 6, 0.01)`은 5.99까지 600개. [2:34](https://www.youtube.com/watch?v=FORblGmoeys&t=154s) `y = np.sin(np.pi * t)`도 600개.
- [2:59](https://www.youtube.com/watch?v=FORblGmoeys&t=179s) `plt.figure(figsize=(12, 6))`, `plt.plot(t, y)`로 그린다. [3:24](https://www.youtube.com/watch?v=FORblGmoeys&t=204s) `plt.grid()`로 격자를 더한다.
- [3:30](https://www.youtube.com/watch?v=FORblGmoeys&t=210s) 설정 바꾸기: t1은 0 ~ 3초, y1은 1초에 세 번 출렁이는 f = 3. 자막에는 "* 5 *"처럼 들려서 정확한 식은 자막으로는 불분명. 강사 설명(1초에 세 번)대로 `2 * np.pi * 3 * t1`로 적었다.
- [4:38](https://www.youtube.com/watch?v=FORblGmoeys&t=278s) 바꿀 때마다 다시 쓰는 건 귀찮다. 재사용성을 위해 함수 `draw_sin`을 만든다. 안에서 `y = A * np.sin(2 * np.pi * f * t) + b`를 계산하고 figure, plot, grid, show까지 한다. 인자 순서 `(t, A, f, b)`는 자막으로는 불분명.
- [5:58](https://www.youtube.com/watch?v=FORblGmoeys&t=358s) 이제 t만 만들고 `draw_sin`을 부르면 된다. [6:31](https://www.youtube.com/watch?v=FORblGmoeys&t=391s) 끝 시간을 4초로 바꿔도 함수는 그대로 쓴다.
- [6:40](https://www.youtube.com/watch?v=FORblGmoeys&t=400s) bias를 2로 하면 2를 중심으로 위아래 1씩 움직인다. [7:14](https://www.youtube.com/watch?v=FORblGmoeys&t=434s) f를 10으로 하면 1초에 10번으로 촘촘해진다.

**먼저 직접 짜 보기**
- `draw_sin(t, A, f, b)` 함수를 직접 만든다. y 계산부터 figure, plot, grid, show까지.
- `t = np.arange(0, 4, 0.01)`을 만들고 세 번 부른다: `(t, 1, 1, 0)`, `(t, 1, 1, 2)`, `(t, 1, 10, 0)`.
- 예상: 첫 그림은 4초 동안 4번 출렁임. 두 번째는 1 ~ 3 사이. 세 번째는 1초에 10번.
- 창을 닫아야 다음 그림이 뜬다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
import numpy as np
import matplotlib.pyplot as plt

# 설정을 바꿀 때마다 직접 다시 계산하는 방법 (f = 3, 3초까지)
t1 = np.arange(0, 3, 0.01)
y1 = np.sin(2 * np.pi * 3 * t1)
plt.figure(figsize=(12, 6))
plt.plot(t1, y1)
plt.grid()
plt.show()


# 함수로 만들어 두면 값만 바꿔서 부르면 된다
def draw_sin(t, A, f, b):
    y = A * np.sin(2 * np.pi * f * t) + b
    plt.figure(figsize=(12, 6))
    plt.plot(t, y)
    plt.grid()
    plt.show()


t = np.arange(0, 4, 0.01)
draw_sin(t, 1, 1, 0)    # 기본: 1초에 한 번
draw_sin(t, 1, 1, 2)    # bias 2: 2를 중심으로 1~3
draw_sin(t, 1, 10, 0)   # f 10: 1초에 10번
```
출력:
```
(터미널 출력 없음)
```
그림: 창 4개가 차례로 뜬다. (1) 3초 동안 9번 (2) 4초 동안 4번 (3) 1 ~ 3 사이 (4) 1초에 10번.
</details>

**확인 질문**
1. `draw_sin(t, 1, 1, 2)`의 그래프는 어느 범위에서 움직이나?
2. 함수로 만들면 뭐가 좋아지나?
3. 강사가 Jupyter에서 `t`만 쳐서 값을 보던 것을 `.py` 파일에서 하려면?
<details><summary>답</summary>

1. bias 2가 중심이고 amplitude가 1이라 1 ~ 3.
2. 계산과 그리기 코드를 한 번만 쓴다. 다음부터는 값만 바꿔서 부르면 된다.
3. `print(t)`처럼 print를 쓴다. `.py`는 마지막 줄 값을 자동으로 보여 주지 않는다.
</details>

---

## P-4. 클래스 만들기 (9:42)
[영상](https://www.youtube.com/watch?v=82F0XvhogJo)

**한 줄 요약:** sin 그리기를 class `DrawSin`으로 바꾸면서 `__init__`, `self`, instantiation을 배운다.

**핵심 내용**
- [0:10](https://www.youtube.com/watch?v=82F0XvhogJo&t=10s) 앞의 sin 그리기를 class로 다시 만든다. 꼭 class여야 해서가 아니라 class를 이해하려고 한다. 함수보다 재사용성을 더 높인다.
- [1:02](https://www.youtube.com/watch?v=82F0XvhogJo&t=62s) 이름 규칙: 변수와 함수는 소문자, 띄어쓰기 대신 언더바 (`draw_sin`). class는 첫 글자를 대문자로 (`DrawSin`).
- [1:53](https://www.youtube.com/watch?v=82F0XvhogJo&t=113s) 함수는 괄호가 꼭 있어야 한다. class는 괄호가 있을 때도 없을 때도 있다. 지금은 없다: `class DrawSin:`.
- [2:16](https://www.youtube.com/watch?v=82F0XvhogJo&t=136s) class 안 첫 함수는 `__init__`. 앞뒤로 언더바 두 개다. "던더 이닛(dunder init)"이라 읽는다. 예약된 이름이고 class에서 아주 중요하다.
- [3:05](https://www.youtube.com/watch?v=82F0XvhogJo&t=185s) amp, freq, bias, end_time 4개를 받는데 괄호 안에는 5개다. 맨 앞이 `self`. 받은 값은 `self.amp = amp`처럼 같은 이름으로 `self.`에 붙여 둔다.
- [4:18](https://www.youtube.com/watch?v=82F0XvhogJo&t=258s) `tmp = DrawSin(1, 1, 0, 3)`. class를 쓰려고 객체를 만드는 것을 instantiation(객체화)이라 한다. 값은 self를 빼고 4개만 준다.
- [5:29](https://www.youtube.com/watch?v=82F0XvhogJo&t=329s) `self`는 앞으로 객체가 될 그 이름이다. tmp로 만들면 `self.freq`는 곧 `tmp.freq`. `ttt = DrawSin(...)`으로 또 만들면 그때 self는 ttt. class는 한 번 만들고 여러 번 쓴다.
- [7:15](https://www.youtube.com/watch?v=82F0XvhogJo&t=435s) 값 바꾸기: `tmp.end_time = 5.` (`5.`는 5.0과 같다. 어느 속성을 바꿨는지는 자막으로는 불분명). [7:30](https://www.youtube.com/watch?v=82F0XvhogJo&t=450s) 이어서 `calc_sin`, `draw_sin` method를 추가하고 `ds.draw_sin()`으로 그린다. 이 부분 코드는 P-5에 있다.

**먼저 직접 짜 보기**
- `__init__(self, amp, freq, bias, end_time)`만 있는 `class DrawSin`을 만든다. 값 4개를 `self.`에 저장한다.
- `tmp = DrawSin(1, 1, 0, 3)`을 만들고 `print(tmp.__dict__)`.
- 예상: `{'amp': 1, 'freq': 1, 'bias': 0, 'end_time': 3}`.
- 객체를 하나 더(`ttt`) 만든다. `tmp.end_time = 5.`로 바꾼 뒤 둘 다 다시 출력한다. ttt는 안 바뀌어야 한다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
class DrawSin:
    def __init__(self, amp, freq, bias, end_time):
        self.amp = amp
        self.freq = freq
        self.bias = bias
        self.end_time = end_time


tmp = DrawSin(1, 1, 0, 3)    # instantiation (객체화). 이때 self 는 tmp
print(tmp.__dict__)
print(tmp.freq)

ttt = DrawSin(2, 5, 1, 10)   # 같은 class 로 하나 더. 이때 self 는 ttt
print(ttt.__dict__)

tmp.end_time = 5.            # 5. 은 5.0
print(tmp.__dict__)
print(ttt.__dict__)          # ttt 는 그대로
```
출력:
```
{'amp': 1, 'freq': 1, 'bias': 0, 'end_time': 3}
1
{'amp': 2, 'freq': 5, 'bias': 1, 'end_time': 10}
{'amp': 1, 'freq': 1, 'bias': 0, 'end_time': 5.0}
{'amp': 2, 'freq': 5, 'bias': 1, 'end_time': 10}
```
</details>

**ROS 2와 연결:** rclpy node도 `__init__`에서 `self.publisher_ = self.create_publisher(...)`, `self.count = 0`처럼 `self.` 속성을 만든다. 그래야 다른 method(callback)에서 꺼내 쓸 수 있다.

**확인 질문**
1. `tmp = DrawSin(1, 1, 0, 3)`을 실행하면 `__init__` 안의 `self`는 무엇인가?
2. `__init__`은 인자가 5개인데 왜 4개만 넣나?
3. `tmp.end_time = 5.`을 한 뒤 `ttt.end_time`은?
<details><summary>답</summary>

1. tmp. 그래서 `self.freq = freq`는 `tmp.freq = 1`과 같다.
2. 첫 번째 `self`에는 Python이 지금 만드는 객체를 자동으로 넣는다. 우리는 나머지 4개만 준다.
3. 그대로 10. 객체마다 자기 값을 따로 가진다.
</details>

---

## P-5. 클래스 만들기 실습 (6:59)
[영상](https://www.youtube.com/watch?v=8RXE95m5c20)

**한 줄 요약:** `DrawSin` class를 직접 쳐 보고, `__dict__`로 속성을 확인하고, `calc_sin`, `draw_sin` method로 그래프를 그린다.

**핵심 내용**
- [0:12](https://www.youtube.com/watch?v=8RXE95m5c20&t=12s) `class DrawSin:` 괄호 없이 콜론. `__init__(self, amp, freq, bias, end_time)` 안에 `self.amp = amp` 같은 줄 4개.
- [1:21](https://www.youtube.com/watch?v=8RXE95m5c20&t=81s) `tmp = DrawSin(`까지 치면 도움말이 뜬다. 넣을 값은 4개. self를 넣으라는 말은 없다.
- [1:39](https://www.youtube.com/watch?v=8RXE95m5c20&t=99s) 4개를 안 넣으면 에러가 난다. "4개 빠졌다"는 뜻이다.
- [2:00](https://www.youtube.com/watch?v=8RXE95m5c20&t=120s) `tmp`만 실행하면 내용이 안 보인다. [2:08](https://www.youtube.com/watch?v=8RXE95m5c20&t=128s) `tmp.__dict__`를 쓰면 self 변수들을 dict 형태로 보여 준다.
- [3:38](https://www.youtube.com/watch?v=8RXE95m5c20&t=218s) `calc_sin(self)`: self는 꼭 넣는다. `self.t = np.arange(0, self.end_time, 0.01)`을 만들고 `self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias`를 return한다.
- [4:43](https://www.youtube.com/watch?v=8RXE95m5c20&t=283s) `draw_sin(self)`: `y = self.calc_sin()`으로 같은 객체의 method를 부른다. 그다음 figure(12, 6), `plt.plot(self.t, y)`, grid, show.
- [5:40](https://www.youtube.com/watch?v=8RXE95m5c20&t=340s) `ds = DrawSin(1, 1, 0, 3)`, `ds.draw_sin()`으로 그린다.
- [6:04](https://www.youtube.com/watch?v=8RXE95m5c20&t=364s) 그린 뒤 `ds.__dict__`를 보면 `t`가 새로 있다. calc_sin에서 `self.t`를 만들었기 때문이다. [6:22](https://www.youtube.com/watch?v=8RXE95m5c20&t=382s) `ds.freq = 10`으로 바꾸고 다시 `ds.draw_sin()`.

**먼저 직접 짜 보기**
- P-4의 class에 `calc_sin(self)`와 `draw_sin(self)`를 추가한다.
- `DrawSin()`을 인자 없이 불러서 어떤 에러가 나는지 본다.
- `ds = DrawSin(1, 1, 0, 3)`, `ds.draw_sin()` → 3초 동안 3번 출렁이는 그래프.
- 그린 뒤 `print(list(ds.__dict__))`에 `'t'`가 생겼는지 본다. `ds.freq = 10` 후 다시 그리면 촘촘해진다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
import numpy as np
import matplotlib.pyplot as plt


class DrawSin:
    def __init__(self, amp, freq, bias, end_time):
        self.amp = amp
        self.freq = freq
        self.bias = bias
        self.end_time = end_time

    def calc_sin(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias

    def draw_sin(self):
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


try:
    DrawSin()                # 값 4개를 안 넣으면?
except TypeError as e:
    print(e)

ds = DrawSin(1, 1, 0, 3)
print(ds.__dict__)
ds.draw_sin()
print(list(ds.__dict__))     # calc_sin 이 self.t 를 만들어서 t 가 생김

ds.freq = 10
ds.draw_sin()
```
출력:
```
DrawSin.__init__() missing 4 required positional arguments: 'amp', 'freq', 'bias', and 'end_time'
{'amp': 1, 'freq': 1, 'bias': 0, 'end_time': 3}
['amp', 'freq', 'bias', 'end_time', 't']
```
그림: 창 2개. (1) f = 1, 3초 동안 3번 (2) f = 10, 3초 동안 30번.
</details>

**ROS 2와 연결:** rclpy의 callback도 class 안의 method다. `self.create_timer(0.5, self.timer_callback)`처럼 `self.`로 같은 객체의 method를 넘긴다 (괄호 없이 넘긴다. 부르는 게 아니라 전달). `draw_sin`이 `self.calc_sin()`을 쓰는 것과 같은 구조다.

**확인 질문**
1. `DrawSin()`처럼 값을 하나도 안 넣으면?
2. `ds.draw_sin()`을 한 번 부른 뒤 `ds.__dict__`에 새로 생기는 key와 그 이유는?
3. `draw_sin` 안에서 그냥 `calc_sin()`이 아니라 `self.calc_sin()`으로 쓰는 이유는?
<details><summary>답</summary>

1. `TypeError: DrawSin.__init__() missing 4 required positional arguments: ...`. self는 자동이라 빠진 것은 4개로 나온다.
2. `t`. draw_sin이 `self.calc_sin()`을 부르고, 거기서 `self.t = ...`를 만든다.
3. calc_sin은 class 안의 method라서 객체를 통해 불러야 한다. 지금 그 객체가 self다. 그냥 `calc_sin()`이라 쓰면 NameError가 난다.
</details>

---

## P-6. 클래스의 상속 (4:51)
[영상](https://www.youtube.com/watch?v=KiDE2_Iwj0Y)

**한 줄 요약:** `class DrawSinusoidal(DrawSin):`처럼 괄호 안에 다른 class를 넣으면 그 class의 변수와 method를 전부 물려받는다. 이것이 상속.

**핵심 내용**
- [0:16](https://www.youtube.com/watch?v=KiDE2_Iwj0Y&t=16s) 복습: class 선언, `__init__`, self는 instantiation할 때의 변수 이름.
- [1:05](https://www.youtube.com/watch?v=KiDE2_Iwj0Y&t=65s) 이번에는 cos도 그리고 싶다. 새 class `DrawSinusoidal`을 만든다.
- [1:58](https://www.youtube.com/watch?v=KiDE2_Iwj0Y&t=118s) 특이한 점 1: 괄호가 있다. 그 안에 함수 입력이 아니라 앞에서 만든 `DrawSin` class가 들어간다.
- [2:26](https://www.youtube.com/watch?v=KiDE2_Iwj0Y&t=146s) 특이한 점 2: `__init__`이 없다. 그런데 `self.amp`, `self.freq`를 그냥 쓴다.
- [2:48](https://www.youtube.com/watch?v=KiDE2_Iwj0Y&t=168s) 이것이 상속이다. 괄호 안 class가 가진 변수, 함수(member function)가 전부 들어온다. 대략 class 맨 위에 다 들어와 있다고 생각하면 된다.
- [3:32](https://www.youtube.com/watch?v=KiDE2_Iwj0Y&t=212s) `DrawSinusoidal(1, 1, 0, 3)`을 만들고 `__dict__`를 보면 amp, freq, bias, end_time이 다 있다. 부모의 `__init__`이 동작한 것이다.
- [4:08](https://www.youtube.com/watch?v=KiDE2_Iwj0Y&t=248s) `__dir__()`을 쓰면 변수부터 함수까지 다 나온다. 직접 안 쓴 `calc_sin`, `draw_sin`도 있다.
- [4:30](https://www.youtube.com/watch?v=KiDE2_Iwj0Y&t=270s) `draw_cos()`도 되고, 상속받았으니 `draw_sin()`도 살아 있다.

**먼저 직접 짜 보기**
- P-5의 `DrawSin`은 그대로 두고 밑에 `class DrawSinusoidal(DrawSin):`을 만든다. `__init__`은 쓰지 않는다.
- `calc_cos`, `draw_cos`만 추가한다. sin 코드를 복사해서 `np.cos`로 바꾸면 된다.
- `dc = DrawSinusoidal(1, 1, 0, 3)` 후 `print(dc.__dict__)` → `{'amp': 1, 'freq': 1, 'bias': 0, 'end_time': 3}` 예상.
- `dc.__dir__()`에서 `__`로 시작하지 않는 이름만 골라 출력한다. calc_cos, draw_cos, calc_sin, draw_sin이 다 보여야 한다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
import numpy as np
import matplotlib.pyplot as plt


class DrawSin:
    def __init__(self, amp, freq, bias, end_time):
        self.amp = amp
        self.freq = freq
        self.bias = bias
        self.end_time = end_time

    def calc_sin(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias

    def draw_sin(self):
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


class DrawSinusoidal(DrawSin):       # 괄호 안에 부모 class -> 상속
    def calc_cos(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.cos(2 * np.pi * self.freq * self.t) + self.bias

    def draw_cos(self):
        y = self.calc_cos()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


dc = DrawSinusoidal(1, 1, 0, 3)      # __init__ 을 안 썼는데 4개를 받는다
print(dc.__dict__)
print([n for n in dc.__dir__() if not n.startswith("__")])
```
출력:
```
{'amp': 1, 'freq': 1, 'bias': 0, 'end_time': 3}
['amp', 'freq', 'bias', 'end_time', 'calc_cos', 'draw_cos', 'calc_sin', 'draw_sin']
```
</details>

**ROS 2와 연결:** `class MyNode(Node):`가 바로 상속이다. MyNode에 직접 쓰지 않은 `self.get_logger()`, `self.create_publisher()`를 쓸 수 있는 건 Node에게서 물려받았기 때문이다.

**확인 질문**
1. `class DrawSinusoidal(DrawSin):`에서 괄호 안 `DrawSin`의 의미는?
2. DrawSinusoidal에는 `__init__`이 없는데 왜 `DrawSinusoidal(1, 1, 0, 3)`이 되나?
3. `dc.draw_sin()`도 동작할까?
<details><summary>답</summary>

1. 부모 class. DrawSinusoidal이 DrawSin의 변수와 method를 상속받는다. 함수의 입력값과는 다른 뜻이다.
2. 부모 DrawSin의 `__init__`을 물려받아서 그게 실행된다.
3. 동작한다. draw_sin도 상속받았다.
</details>

---

## P-7. 클래스의 상속 실습 (7:20)
[영상](https://www.youtube.com/watch?v=ry9AruCb-x0)

**한 줄 요약:** DrawSin을 다시 정리해 쓰고, 이를 상속한 DrawSinusoidal에 cos 기능만 더해서 sin과 cos를 둘 다 그린다.

**핵심 내용**
- [0:08](https://www.youtube.com/watch?v=ry9AruCb-x0&t=8s) 정리: `class DrawSin:`(괄호 없음). `__init__`에서 amp, freq, bias, end_time을 self에 저장한다.
- [1:09](https://www.youtube.com/watch?v=ry9AruCb-x0&t=69s) `calc_sin`은 `self.t`를 만들고 sin 값을 return. `draw_sin`은 `self.calc_sin()` 결과를 figure(12, 6), plot, grid, show로 그린다.
- [2:55](https://www.youtube.com/watch?v=ry9AruCb-x0&t=175s) numpy, matplotlib import도 정리한다. [3:19](https://www.youtube.com/watch?v=ry9AruCb-x0&t=199s) `ds = DrawSin(1, 1, 0, 3)`, `ds.draw_sin()`으로 확인.
- [3:45](https://www.youtube.com/watch?v=ry9AruCb-x0&t=225s) 새 class: `class DrawSinusoidal(DrawSin):`. 괄호를 열고 부모 이름을 쓴다. DrawSin이 가진 걸 다 가져온다.
- [4:22](https://www.youtube.com/watch?v=ry9AruCb-x0&t=262s) 그래서 추가하고 싶은 것만 쓰면 된다. calc_cos, draw_cos. sin 코드를 복사해서 cos로 바꾼다.
- [5:40](https://www.youtube.com/watch?v=ry9AruCb-x0&t=340s) `dc = DrawSinusoidal(1, 1, 0, 3)`. `dc.__dict__`에 amp, freq, bias, end_time이 잘 들어와 있다. 여기서는 `__init__`을 안 썼는데도.
- [6:19](https://www.youtube.com/watch?v=ry9AruCb-x0&t=379s) `__dir__`로 보면 직접 넣은 draw_cos, calc_cos와 DrawSin에 있던 것까지 다 있다.
- [6:53](https://www.youtube.com/watch?v=ry9AruCb-x0&t=413s) `dc.draw_cos()`, `dc.draw_sin()` 둘 다 그려진다. sin과 cos의 차이도 볼 수 있다.

**먼저 직접 짜 보기**
- 빈 파일에서 import부터 DrawSin, DrawSinusoidal까지 앞 코드를 안 보고 다시 써 본다.
- `dc = DrawSinusoidal(1, 1, 0, 3)` 후 `dc.draw_cos()`, `dc.draw_sin()`을 부른다.
- 예상: cos는 t = 0에서 1로 시작, sin은 0에서 시작. 둘 다 3초 동안 3번 출렁인다.
- 마지막에 `dc.calc_sin()[0]`, `dc.calc_cos()[0]`을 출력해서 0과 1이 나오는지 숫자로도 본다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
import numpy as np
import matplotlib.pyplot as plt


class DrawSin:
    def __init__(self, amp, freq, bias, end_time):
        self.amp = amp
        self.freq = freq
        self.bias = bias
        self.end_time = end_time

    def calc_sin(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias

    def draw_sin(self):
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


class DrawSinusoidal(DrawSin):
    def calc_cos(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.cos(2 * np.pi * self.freq * self.t) + self.bias

    def draw_cos(self):
        y = self.calc_cos()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


dc = DrawSinusoidal(1, 1, 0, 3)
print(dc.__dict__)
dc.draw_cos()     # 내가 추가한 method
dc.draw_sin()     # DrawSin 에서 물려받은 method
print(round(dc.calc_sin()[0], 3), round(dc.calc_cos()[0], 3))   # t=0 에서 sin 은 0, cos 는 1
```
출력:
```
{'amp': 1, 'freq': 1, 'bias': 0, 'end_time': 3}
0.0 1.0
```
그림: 창 2개. (1) cos, 1에서 시작 (2) sin, 0에서 시작.
</details>

**ROS 2와 연결:** P-6과 같다. 내 node 객체 안에는 내가 쓴 callback method와 Node에게서 받은 method(`create_publisher`, `get_logger` 등)가 함께 들어 있다.

**확인 질문**
1. `dc.__dir__()` 목록에서 DrawSinusoidal에 직접 쓴 것과 물려받은 것을 나누면?
2. 상속을 쓰면 DrawSinusoidal을 만들 때 무엇을 안 써도 되나?
<details><summary>답</summary>

1. 직접 쓴 것: calc_cos, draw_cos. 물려받은 것: calc_sin, draw_sin, 그리고 물려받은 `__init__`이 만든 amp, freq, bias, end_time.
2. `__init__`, calc_sin, draw_sin. 새로 필요한 cos 부분만 쓰면 된다.
</details>

---

## P-8. Method Overriding (4:17)
[영상](https://www.youtube.com/watch?v=6mcqY0pb82A)

**한 줄 요약:** 물려받은 method와 같은 이름으로 다시 정의하면 내 것으로 덮어쓴다. 이것이 overriding.

**핵심 내용**
- [0:14](https://www.youtube.com/watch?v=6mcqY0pb82A&t=14s) 복습: DrawSin을 만들었고, DrawSinusoidal은 그걸 상속받아서 `__init__`을 신경 쓰지 않았다.
- [0:39](https://www.youtube.com/watch?v=6mcqY0pb82A&t=39s) 새 class DrawSinusoidal2는 DrawSinusoidal을 상속한다. 결국 DrawSin 것과 DrawSinusoidal 것을 다 받는다.
- [1:13](https://www.youtube.com/watch?v=6mcqY0pb82A&t=73s) 그런데 이미 있는 draw_sin을 다시 만들었다. 왜? 내용이 바뀌었다. 그래프 꾸미기가 들어갔다.
- [1:38](https://www.youtube.com/watch?v=6mcqY0pb82A&t=98s) 남의 class가 마음에 들어서 가져다 쓰는데, 함수 이름은 그대로 두고 내용만 바꾸고 싶을 때가 있다. 그럼 같은 이름으로 써서 내용을 바꿔치기한다.
- [1:56](https://www.youtube.com/watch?v=6mcqY0pb82A&t=116s) 이것이 overriding(덮어쓰기)이다.
- [2:44](https://www.youtube.com/watch?v=6mcqY0pb82A&t=164s) 코드: `class DrawSinusoidal2(DrawSinusoidal):` 안에 `def draw_sin(self):`를 다시 쓴다. 상속받은 draw_sin 대신 이걸 쓰겠다는 뜻이다.
- [3:17](https://www.youtube.com/watch?v=6mcqY0pb82A&t=197s) 추가된 것: `plt.title`, `plt.ylabel`, `plt.xlabel`. 각각 sin 그래프, sin, time 정도의 글자다 (정확한 문자열은 자막으로는 불분명).
- [3:45](https://www.youtube.com/watch?v=6mcqY0pb82A&t=225s) `dc2 = DrawSinusoidal2(1, 1, 0, 3)`, `dc2.draw_sin()` → 제목과 축 이름까지 나온다.

**먼저 직접 짜 보기**
- `class DrawSinusoidal2(DrawSinusoidal):`를 만들고 `draw_sin(self)`만 다시 쓴다.
- 원래 내용에 `plt.title`, `plt.ylabel`, `plt.xlabel` 세 줄을 추가한다.
- `dc2.draw_sin()` → 제목 "sin graph"와 축 이름이 있는 그래프가 나와야 한다.
- 덮어쓴 게 맞는지 `DrawSinusoidal2.draw_sin is DrawSin.draw_sin`을 출력해 본다. `False`여야 한다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
import numpy as np
import matplotlib.pyplot as plt


class DrawSin:
    def __init__(self, amp, freq, bias, end_time):
        self.amp = amp
        self.freq = freq
        self.bias = bias
        self.end_time = end_time

    def calc_sin(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias

    def draw_sin(self):
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


class DrawSinusoidal(DrawSin):
    def calc_cos(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.cos(2 * np.pi * self.freq * self.t) + self.bias

    def draw_cos(self):
        y = self.calc_cos()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


class DrawSinusoidal2(DrawSinusoidal):
    def draw_sin(self):              # 부모에 있는 이름 그대로 -> overriding
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.title("sin graph")       # 여기부터 3줄이 추가된 꾸미기
        plt.ylabel("sin")
        plt.xlabel("time")
        plt.grid()
        plt.show()


print(DrawSinusoidal.draw_sin is DrawSin.draw_sin)    # True: 물려받은 그대로
print(DrawSinusoidal2.draw_sin is DrawSin.draw_sin)   # False: 덮어썼다

dc2 = DrawSinusoidal2(1, 1, 0, 3)
dc2.draw_sin()
```
출력:
```
True
False
```
그림: 창 1개. 제목 "sin graph", y축 "sin", x축 "time".
</details>

**ROS 2와 연결:** rclpy node에서 `def __init__(self):`를 쓰는 것 자체가 Node의 `__init__`을 overriding하는 것이다. 그래서 Node 쪽 초기화도 하려면 다음 영상의 `super()`가 필요하다.

**확인 질문**
1. overriding이란?
2. `dc2.draw_sin()`은 어느 draw_sin을 실행하나? DrawSin으로 만든 객체의 draw_sin도 바뀌나?
3. `dc2.draw_cos()`는 어떻게 되나?
<details><summary>답</summary>

1. 부모 class에 있는 method와 같은 이름의 method를 자식 class에 다시 정의하는 것. 자식 객체에서는 새 내용이 실행된다.
2. DrawSinusoidal2의 것이 실행된다. DrawSin 객체는 원래 draw_sin 그대로다 (제목 없음). 덮어쓰기는 자식 class에만 적용된다.
3. DrawSinusoidal에서 물려받은 그대로 동작한다. 제목은 없다.
</details>

---

## P-9. super 사용하기 (6:15)
[영상](https://www.youtube.com/watch?v=ikZ8gXmkF54)

**한 줄 요약:** 자식 class에서 `__init__`을 새로 쓰면 부모의 `__init__`이 덮여서 사라진다. `super().__init__(...)`으로 부모 것을 먼저 실행하고 내 것을 덧붙인다.

**핵심 내용**
- [0:08](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=8s) ROS 유저가 class에서 가장 많이 만나는 것 중 하나다.
- [0:16](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=16s) DrawSinusoidal3은 DrawSinusoidal2를 상속한다. 그래서 DrawSin, DrawSinusoidal, DrawSinusoidal2 것을 다 받는다.
- [0:51](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=51s) 지금까지 `np.arange` 간격은 0.01로 고정이었다. 이걸 sampling time `ts`로 받고 싶다. 그래서 `__init__`에 ts 하나만 추가하려 했다.
- [1:17](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=77s) `__init__`에 ts만 넣어서 만들어 보니 `__dict__`에 ts 하나만 덜렁 나왔다.
- [1:36](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=96s) 의도하지 않게 `__init__`을 overriding한 것이다. 그래서 새 `__init__`만 살아남았다. 원래 의도는 부모 `__init__` 밑에 한 줄 끼워 넣기였다.
- [2:06](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=126s) 해결: `super`. 새 `__init__` 안에서 `super().__init__(...)`으로 상속받은 class의 `__init__`을 가져온다. 새로 선언하는 게 아니라 가져오는 것이다. 그 자리에 부모의 `__init__`이 있다고 생각하면 된다.
- [3:32](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=212s) 실습: `__init__(self, amp, freq, bias, end_time, ts)`, 그 안에 `super().__init__(amp, freq, bias, end_time)`, 그다음 `self.ts = ts`. [4:31](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=271s) `(1, 1, 0, 3, 0.01)`로 만들면 `__dict__` 맨 끝에 ts가 보인다.
- [5:13](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=313s) calc_sin을 가져와서 0.01을 `self.ts`로 바꾼다. [5:38](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=338s) ts를 0.1로 하면 점이 성겨서 꺾인 선이 보인다. [5:51](https://www.youtube.com/watch?v=ikZ8gXmkF54&t=351s) class 전부는 아니지만 ROS 공부에 방해 안 될 만큼은 배웠다.

**먼저 직접 짜 보기**
- 실수 버전부터: `__init__(self, amp, freq, bias, end_time, ts)` 안에 `self.ts = ts`만 쓴다. `__dict__`를 출력하고 `draw_sin()`도 불러 본다.
- 예상: `{'ts': 0.01}`, 그리고 `end_time`이 없다는 AttributeError.
- 고친 버전: 첫 줄에 `super().__init__(amp, freq, bias, end_time)`을 넣는다. calc_sin도 다시 써서 0.01을 `self.ts`로 바꾼다.
- 예상: `__dict__` 끝에 `'ts': 0.01`. ts가 0.01이면 t가 300개, 0.1이면 30개이고 그래프가 꺾여 보인다.

<details><summary>참고 코드 (실행 확인)</summary>

```python
import numpy as np
import matplotlib.pyplot as plt


class DrawSin:
    def __init__(self, amp, freq, bias, end_time):
        self.amp = amp
        self.freq = freq
        self.bias = bias
        self.end_time = end_time

    def calc_sin(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias

    def draw_sin(self):
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


class DrawSinusoidal(DrawSin):
    def calc_cos(self):
        self.t = np.arange(0, self.end_time, 0.01)
        return self.amp * np.cos(2 * np.pi * self.freq * self.t) + self.bias

    def draw_cos(self):
        y = self.calc_cos()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.grid()
        plt.show()


class DrawSinusoidal2(DrawSinusoidal):
    def draw_sin(self):
        y = self.calc_sin()
        plt.figure(figsize=(12, 6))
        plt.plot(self.t, y)
        plt.title("sin graph")
        plt.ylabel("sin")
        plt.xlabel("time")
        plt.grid()
        plt.show()


# 실수한 버전: __init__ 을 새로 쓰면서 super() 를 안 부름
class NoSuper(DrawSinusoidal2):
    def __init__(self, amp, freq, bias, end_time, ts):
        self.ts = ts


bad = NoSuper(1, 1, 0, 3, 0.01)
print(bad.__dict__)
try:
    bad.draw_sin()
except AttributeError as e:
    print(e)


# 맞는 버전
class DrawSinusoidal3(DrawSinusoidal2):
    def __init__(self, amp, freq, bias, end_time, ts):
        super().__init__(amp, freq, bias, end_time)   # 부모의 __init__ 을 그대로 실행
        self.ts = ts                                  # 그 다음에 내 것 추가

    def calc_sin(self):                               # 0.01 대신 self.ts
        self.t = np.arange(0, self.end_time, self.ts)
        return self.amp * np.sin(2 * np.pi * self.freq * self.t) + self.bias


ds3 = DrawSinusoidal3(1, 1, 0, 3, 0.01)
print(ds3.__dict__)
ds3.draw_sin()
print(len(ds3.t))

ds3 = DrawSinusoidal3(1, 1, 0, 3, 0.1)
ds3.draw_sin()      # 점이 성기게 찍혀서 꺾인 선이 보인다
print(len(ds3.t))
```
출력:
```
{'ts': 0.01}
'NoSuper' object has no attribute 'end_time'
{'amp': 1, 'freq': 1, 'bias': 0, 'end_time': 3, 'ts': 0.01}
300
30
```
그림: 창 2개. 둘 다 제목 "sin graph". (1) ts 0.01, 부드러운 곡선 (2) ts 0.1, 꺾인 선.
</details>

**ROS 2와 연결:** rclpy node 첫 줄 `super().__init__('my_node')`가 바로 이것이다. Node의 `__init__`(node 이름 등록 등)을 먼저 실행하고, 그 밑에 내 publisher, timer, 변수를 붙인다. 이 줄을 빼면 `self.get_logger()` 같은 Node method가 AttributeError를 낸다.

**확인 질문**
1. super() 없이 `__init__`에 `self.ts = ts`만 쓰면 `__dict__`는? 그 뒤 `draw_sin()`은?
2. `super().__init__(amp, freq, bias, end_time)`에 self를 안 넣는 이유는?
3. `ds3.draw_sin()`은 DrawSinusoidal2에 있는 method다. 그런데 왜 0.1 간격이 적용되나?
<details><summary>답</summary>

1. `{'ts': 0.01}`뿐이다. `draw_sin()`은 `self.end_time`이 없어서 `AttributeError: 'NoSuper' object has no attribute 'end_time'`.
2. `super()`가 이미 지금 객체(self)와 묶여 있다. `ds.draw_sin()`을 부를 때 self를 안 넣는 것과 같다.
3. draw_sin 안의 `self.calc_sin()`에서 self는 ds3이다. Python은 ds3의 class인 DrawSinusoidal3부터 calc_sin을 찾는다. 그래서 overriding한 ts 버전이 실행된다.
</details>

---

## 이 묶음 정리

| Python 개념 | 이 묶음에서 | 보통의 rclpy node에서 |
|---|---|---|
| class 정의, 이름은 대문자로 시작 | P-4 `class DrawSin:` | `class MinimalPublisher(Node):` |
| instantiation | P-4 `tmp = DrawSin(1, 1, 0, 3)` | `main()` 안의 `node = MinimalPublisher()` |
| `__init__` | P-4, P-5 | node가 만들어질 때 publisher, subscription, timer를 준비하는 곳 |
| `self.` 속성 | P-4, P-5 `self.amp` | `self.publisher_`, `self.count`, `self.timer` |
| method를 `self.`로 부르기 | P-5 `self.calc_sin()` | callback 등록 `self.create_timer(0.5, self.timer_callback)` |
| 상속 | P-6, P-7 `DrawSinusoidal(DrawSin)` | `(Node)` 덕분에 `self.get_logger()`, `self.create_publisher()` 사용 |
| overriding | P-8 draw_sin 다시 쓰기 | 내 `__init__`이 Node의 `__init__`을 덮어씀 |
| `super().__init__()` | P-9 | `super().__init__('minimal_publisher')` |
| `__dict__`, `__dir__()` | P-5, P-6 | node 객체 안에 뭐가 있는지 볼 때 `dir(node)` |

**이 묶음에서 꼭 기억할 것**
- self는 지금 만들어진 그 객체다. `ds.draw_sin()`을 부르면 안에서 self는 ds다.
- `class 자식(부모):`로 만들면 부모의 변수와 method를 다 물려받는다. 필요한 것만 추가하면 된다.
- 같은 이름으로 다시 쓰면 overriding이다. `__init__`도 예외가 아니다.
- 그래서 `__init__`을 새로 쓸 때는 첫 줄에 `super().__init__(...)`. rclpy node의 `super().__init__('node_name')`이 바로 이것이다.
