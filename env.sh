# Common shell setup for every Lite6 terminal: source ~/lite6_project/env.sh
# Settings follow ROS2_MoveIt2_인턴_교육자료.pptx chapter 03 (domain 87, localhost-only discovery).

export LITE6_PROJECT="$HOME/lite6_project"
export ISAACLAB_PATH="$HOME/Simulation/IsaacLab"
export ISAACSIM_PATH="$HOME/Simulation/IsaacSim/_build/linux-x86_64/release"

# Isaac Sim's Python is 3.12, the same minor version as ROS 2 Jazzy, so the scripts import the system rclpy.
# Isaac Sim also bundles its own Jazzy libraries, but only its ROS 2 bridge extension uses them; these scripts
# do not load that extension, so the two copies never meet in one process.
source /opt/ros/jazzy/setup.bash
for ws in xarm_ros2 lite6_ws lite6_sim_ws; do
    [ -f "$LITE6_PROJECT/$ws/install/setup.bash" ] && source "$LITE6_PROJECT/$ws/install/setup.bash"
done

export ROS_DOMAIN_ID=87
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp  # the only RMW installed; set so every process agrees

alias lab="$ISAACLAB_PATH/isaaclab.sh -p"
