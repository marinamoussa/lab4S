import os
import cv2
from cv_bridge import CvBridge
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image


class ImagePublisherNode(Node):

    def __init__(self):
        super().__init__('image_publisher_node')
        self.declare_parameter('source', '0')
        self.declare_parameter('fps', 30.0)

        source_param = self.get_parameter('source').get_parameter_value().string_value
        fps = self.get_parameter('fps').get_parameter_value().double_value

        if source_param.isdigit():
            source = int(source_param)
        else:
            source = source_param
            if not os.path.exists(source):
                self.get_logger().error(f'Video file not found: {source}')

        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            self.get_logger().error(f'Failed to open video source: {source}')
            raise RuntimeError('Unable to open video source')

        self.is_file = isinstance(source, str)
        self.bridge = CvBridge()
        self.publisher_ = self.create_publisher(Image, '/image_raw', 10)
        self.timer = self.create_timer(1.0 / max(fps, 1.0), self.timer_callback)
        self.get_logger().info(f'Publishing /image_raw from source: {source}')

    def timer_callback(self):
        ret, frame = self.cap.read()
        if not ret:
            if self.is_file:
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret, frame = self.cap.read()
            if not ret:
                self.get_logger().warning('Failed to read frame from source')
                return

        msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'camera_frame'
        self.publisher_.publish(msg)

    def destroy_node(self):
        if hasattr(self, 'cap') and self.cap.isOpened():
            self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = ImagePublisherNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
