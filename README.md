# ROS 2 Lab 4: Face Detection with Image Topics & Custom Messages

## Clone & Build

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/marinamoussa/lab4S.git .
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source ~/ros2_ws/install/setup.bash
```

## Run

Terminal 1 (Image Publisher):
```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run vision_detection image_publisher --ros-args -p source:="'0'"
```

Terminal 2 (Detection Node):
```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run vision_detection detection_node
```

Terminal 3 (Visualization):
```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run rqt_image_view rqt_image_view /image_with_detection
```

Terminal 4 (Raw Detections):
```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic echo /raw_detection
```

## Results

Screenshots or a short demo video are stored in `media/`.
