import os
import cv2
from cv_bridge import CvBridge
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from vision_msgs.msg import BBox, BBoxArray


def find_cascade_xml():
    if hasattr(cv2, 'data') and hasattr(cv2.data, 'haarcascades'):
        candidate = os.path.join(cv2.data.haarcascades, 'haarcascade_frontalface_default.xml')
        if os.path.exists(candidate):
            return candidate
    candidates = [
        '/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml',
        '/usr/local/share/opencv4/haarcascades/haarcascade_frontalface_default.xml',
        '/usr/share/opencv/haarcascades/haarcascade_frontalface_default.xml',
    ]
    for root_dir in ['/usr/share', '/usr/local/share', '/opt']:
        if os.path.isdir(root_dir):
            for dirpath, _, filenames in os.walk(root_dir):
                if 'haarcascade_frontalface_default.xml' in filenames:
                    return os.path.join(dirpath, 'haarcascade_frontalface_default.xml')
    for c in candidates:
        if os.path.exists(c):
            return c
    return ''


class DetectionNode(Node):

    def __init__(self):
        super().__init__('detection_node')
        cascade_path = find_cascade_xml()
        self.face_cascade = cv2.CascadeClassifier(cascade_path) if cascade_path else cv2.CascadeClassifier()
        if not cascade_path or self.face_cascade.empty():
            self.get_logger().error('Failed to load haarcascade_frontalface_default.xml')
            raise RuntimeError('Failed to load Haar cascade')

        self.bridge = CvBridge()
        self.subscription = self.create_subscription(
            Image,
            '/image_raw',
            self.image_callback,
            10,
        )
        self.image_pub = self.create_publisher(Image, '/image_with_detection', 10)
        self.bbox_pub = self.create_publisher(BBoxArray, '/raw_detection', 10)
        self.get_logger().info(f'Detection node loaded cascade: {cascade_path}')

    def image_callback(self, msg: Image):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
        )

        bbox_array_msg = BBoxArray()
        for (x, y, w, h) in faces:
            bbox = BBox()
            bbox.x = float(x)
            bbox.y = float(y)
            bbox.w = float(w)
            bbox.h = float(h)
            bbox_array_msg.boxes.append(bbox)

            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        out_img = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        out_img.header = msg.header
        self.image_pub.publish(out_img)
        self.bbox_pub.publish(bbox_array_msg)


def main(args=None):
    rclpy.init(args=args)
    node = DetectionNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
