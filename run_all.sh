#!/bin/bash
# Opens the Slack run order as 4 gnome-terminal tabs:
#   1 Isaac Sim map   2 MoveIt (fake controller + RViz)   3 moveit2_action   4 ee_6d.py (type targets here)
#
#   ./run_all.sh               start everything
#   ./run_all.sh --build       colcon build xarm_ros2 and lite6_ws first (the Slack steps; xarm_ros2 takes ~1-2 min)
#   ./run_all.sh --sim motion  tab 1 runs lite6_motion_sim.py instead of lite6_map.py (both follow /joint_states)
#
# Every tab sources env.sh (ROS 2 Jazzy, the three workspaces, ROS_DOMAIN_ID=87, localhost-only discovery).
# Tabs start in order with fixed delays: Isaac Sim needs ~60 s on its first launch, MoveIt ~10 s.
set -e
P="$(cd "$(dirname "$0")" && pwd)"
BUILD=0
SIM=map
while [ $# -gt 0 ]; do
    case "$1" in
        --build) BUILD=1 ;;
        --sim) SIM="$2"; shift ;;
        *) echo "unknown option: $1"; exit 2 ;;
    esac
    shift
done

if [ "$BUILD" = 1 ]; then
    source "$P/env.sh"
    (cd "$P/xarm_ros2" && colcon build)
    (cd "$P/lite6_ws" && colcon build)
    (cd "$P/lite6_sim_ws" && colcon build)
fi

ENV="source '$P/env.sh'"
LAB="\$ISAACLAB_PATH/isaaclab.sh -p"  # the `lab` alias; aliases do not work inside `bash -c`
case "$SIM" in
    map)    T1="cd '$P/lite6_sim_ws/src/my_lite6_bringup/my_lite6_bringup' && $LAB lite6_map.py" ;;
    motion) T1="cd '$P/lite6_ws/src/my_lite6_control' && $LAB sim/lite6_motion_sim.py" ;;
    *) echo "--sim must be map or motion"; exit 2 ;;
esac
T2="sleep 20; cd '$P/xarm_ros2' && ros2 launch xarm_moveit_config lite6_moveit_fake.launch.py add_gripper:=true"
T3="sleep 35; cd '$P/lite6_ws' && ros2 run my_lite6_control moveit2_action"
T4="sleep 45; cd '$P/lite6_ws/src/my_lite6_control/my_lite6_control' && echo 'example: 0.25 0 0.2 180 0 0' && python3 ee_6d.py"

tab() {  # flag, title, command; the tab stays open after the command ends so its output can be read
    # --command (not `--`) gives each tab its own command; `--` would hand the rest of the line to the last tab
    local cmd="bash -c $(printf %q "$ENV; $3; echo; echo '[ended] press Enter to close'; read")"
    printf -- '%s --title=%q --command=%q ' "$1" "$2" "$cmd"
}
eval gnome-terminal "$(tab --window '1 Isaac Sim' "$T1")" "$(tab --tab '2 MoveIt' "$T2")" \
    "$(tab --tab '3 moveit2_action' "$T3")" "$(tab --tab '4 ee_6d' "$T4")"
echo "Opened 4 tabs. Type targets in tab 4 once tab 3 says 'moveit2_action ready'."
