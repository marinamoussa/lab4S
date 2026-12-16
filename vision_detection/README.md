# ROS 2 Lab 4: Face Detection with Image Topics & Custom Messages

## Prerequisites (ROS 2 Jazzy)

```bash
sudo apt update && sudo apt install -y python3-opencv ros-jazzy-cv-bridge ros-jazzy-rqt-image-view
```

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

## Custom Messages & Bonus

- `BBox.msg` defines `x`, `y`, `w`, `h` (`float64`) and an estimated `geometry_msgs/Pose pose` (bonus 3D position and orientation).
- `BBoxArray.msg` defines `BBox[] boxes` published on `/raw_detection`.

## Run

Terminal 1 (Image Publisher - Webcam):
```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run vision_detection image_publisher --ros-args -p source:="'0'"
```

Optional video file instead of webcam:
```bash
ros2 run vision_detection image_publisher --ros-args -p source:="/path/to/face.mp4"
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

Sample detection output in `rqt_image_view`:

![Detection Result](vision_detection/media/detection_result.png)
