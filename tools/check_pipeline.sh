#!/bin/bash
# Starts the 4 steps of the Slack run order as separate processes, sends two targets through ee_6d.py,
# and checks the result: moveit2_action reports a finished trajectory and the robot's TCP (from /tf) is on target.
# Logs and Isaac Sim window captures go to ~/lite6_project/logs/pipeline_*. Stops everything it started.
# no `set -u`: /opt/ros/jazzy/setup.bash reads unset variables
P=~/lite6_project
L=$P/logs/pipeline_$(date +%H%M%S)
mkdir -p "$L"
source "$P/env.sh"
export PYTHONUNBUFFERED=1
PIDS=()
start() {  # name, dir, command...
    local name=$1 dir=$2; shift 2
    (cd "$dir" && exec setsid "$@") > "$L/$name.log" 2>&1 < /dev/null &
    PIDS+=($!)
    echo "started $name (pid $!)"
}
wait_for() {  # file, pattern, seconds
    for _ in $(seq 1 "$3"); do grep -qE "$2" "$1" 2>/dev/null && return 0; sleep 1; done; return 1
}
capture() {  # only the Isaac Sim window, never the whole screen
    local w; w=$(xwininfo -root -tree | grep '("IsaacSim"' | awk '{print $1}' | head -1)
    [ -n "$w" ] && xwd -id "$w" -silent | ffmpeg -hide_banner -loglevel error -y -f xwd_pipe -i - -frames:v 1 "$L/$1.png"
}
cleanup() { for pid in "${PIDS[@]}"; do kill -INT -- -"$pid" 2>/dev/null; done; sleep 8; for pid in "${PIDS[@]}"; do kill -KILL -- -"$pid" 2>/dev/null; done; }
trap cleanup EXIT

# SIM=motion ./check_pipeline.sh runs lite6_motion_sim.py as step 1 instead (it has no link_eef log: Isaac is not compared)
if [ "${SIM:-map}" = motion ]; then
    start t1_lite6_map "$P/lite6_ws/src/my_lite6_control" "$ISAACLAB_PATH/isaaclab.sh" -p sim/lite6_motion_sim.py sim.log_every_s=5
    wait_for "$L/t1_lite6_map.log" "\[READY\]|Traceback" 240 || echo "t1 not ready"
else
    start t1_lite6_map "$P/lite6_sim_ws/src/my_lite6_bringup/my_lite6_bringup" "$ISAACLAB_PATH/isaaclab.sh" -p lite6_map.py
    wait_for "$L/t1_lite6_map.log" "Bring-up Running|Traceback" 240 || echo "t1 not ready"
fi
start t2_moveit "$P/xarm_ros2" ros2 launch xarm_moveit_config lite6_moveit_fake.launch.py add_gripper:=true
wait_for "$L/t2_moveit.log" "You can start planning now|Traceback|process has died" 120 || echo "t2 not ready"
start t3_moveit2_action "$P/lite6_ws" ros2 run my_lite6_control moveit2_action
wait_for "$L/t3_moveit2_action.log" "moveit2_action ready|Traceback" 60 || echo "t3 not ready"
sleep 15  # let Isaac pick up the fake controller's /joint_states and settle
capture before

TARGETS=("0.25 0.0 0.20 180 0 0" "0.20 0.15 0.25 180 0 45")
# ee_6d.py reads its prompts from a FIFO, so each target is sent only after the previous one finished and was measured
mkfifo "$L/ee_input"
(cd "$P/lite6_ws/src/my_lite6_control/my_lite6_control" && exec timeout 300 python3 ee_6d.py < "$L/ee_input") > "$L/t4_ee_6d.log" 2>&1 &
T4=$!
exec 3> "$L/ee_input"
sleep 4  # discovery: a target sent before ee_6d.py has found moveit2_action is lost
for i in "${!TARGETS[@]}"; do
    before=$(grep -c "Trajectory execution finished" "$L/t3_moveit2_action.log")
    echo "${TARGETS[$i]}" >&3
    for _ in $(seq 1 60); do
        [ "$(grep -c "Trajectory execution finished\|\[FAIL\]" "$L/t3_moveit2_action.log")" -gt "$before" ] && break
        sleep 1
    done
    sleep 6  # Isaac Sim follows /joint_states with a short lag; also covers one tracking-log period
    capture "target_$i"
    timeout 6 ros2 run tf2_ros tf2_echo link_base link_eef > "$L/tf_$i.log" 2>&1
    grep "\[sim\] Isaac link_eef" "$L/t1_lite6_map.log" | tail -1 > "$L/tracking_$i.log"
done
echo q >&3
exec 3>&-
wait $T4
python3 - "$L" "${TARGETS[@]}" <<'PY'
import os, re, sys
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
L = Path(sys.argv[1]); targets = [list(map(float, t.split())) for t in sys.argv[2:]]
ok_all = True
done = Path(L / "t3_moveit2_action.log").read_text().count("Trajectory execution finished")
print(f"moveit2_action finished trajectories: {done}/{len(targets)}")
ok_all &= done == len(targets)
for i, t in enumerate(targets):
    text = (L / f"tf_{i}.log").read_text()
    tr = re.findall(r"Translation: \[([^\]]+)\]", text); q = re.findall(r"Quaternion \(xyzw\) \[([^\]]+)\]", text)
    if not tr:
        print(f"target {i}: no /tf link_base->link_eef"); ok_all = False; continue
    p = np.array(list(map(float, tr[-1].split(",")))); r = Rotation.from_quat(list(map(float, q[-1].split(","))))
    tcp = p + r.apply([0, 0, 0.0836])
    want = Rotation.from_euler("XYZ", t[3:], degrees=True)
    pos_mm = np.linalg.norm(tcp - t[:3]) * 1000; ang = np.degrees((want.inv() * r).magnitude())
    ok = pos_mm < 5 and ang < 2
    ok_all &= ok
    # Isaac Sim's rendered link_eef against MoveIt's link_eef from /tf (robot at the world origin in both)
    m = re.search(r"link_eef at \[([^\]]+)\]", (L / f"tracking_{i}.log").read_text())
    isaac_mm = np.linalg.norm(np.array(list(map(float, m.group(1).split(",")))) - p) * 1000 if m else None
    isaac_ok = isaac_mm is not None and isaac_mm < 5 or os.environ.get("SIM") == "motion"
    ok_all &= isaac_ok
    print(f"target {i} {t}: TCP {tcp.round(4).tolist()} error {pos_mm:.2f} mm {ang:.2f} deg {'PASS' if ok else 'FAIL'}"
          + (" | Isaac not compared (lite6_motion_sim.py has no link_eef log)" if os.environ.get("SIM") == "motion" else
             f" | Isaac link_eef vs MoveIt {'%.2f mm' % isaac_mm if isaac_mm is not None else 'no log'} {'PASS' if isaac_ok else 'FAIL'}"))
print("PIPELINE", "PASS" if ok_all else "FAIL")
PY
echo "logs: $L"
