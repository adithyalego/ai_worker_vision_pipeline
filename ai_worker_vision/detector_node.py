"""ROS 2 Jazzy node for object detection on the ROBOTIS AI Worker."""
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String


class DetectorNode(Node):
    def __init__(self):
        super().__init__('ai_worker_detector')
        self.declare_parameter('image_topic', '/camera/color/image_raw')
        self.declare_parameter('confidence_threshold', 0.45)
        self.declare_parameter('model_path', 'yolov8n.pt')

        image_topic = self.get_parameter('image_topic').value
        self.conf_threshold = self.get_parameter('confidence_threshold').value

        self.sub = self.create_subscription(Image, image_topic, self.image_callback, 10)
        self.pub = self.create_publisher(String, '/ai_worker/detections', 10)
        self.get_logger().info(
            f'Listening on {image_topic} (conf >= {self.conf_threshold})'
        )

    def image_callback(self, msg: Image):
        # TODO: Convert ROS Image via cv_bridge and run YOLOv8/OpenCV inference
        out = String()
        out.data = f'frame_received:{msg.width}x{msg.height}'
        self.pub.publish(out)


def main(args=None):
    rclpy.init(args=args)
    node = DetectorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()