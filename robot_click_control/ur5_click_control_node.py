import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from cv_bridge import CvBridge
from builtin_interfaces.msg import Duration
import cv2


class UR5ClickControlNode(Node):
    def __init__(self):
        super().__init__('ur5_click_control_node')
        self.subscription = self.create_subscription(
            Image, '/image_raw', self.image_callback, 10)
        self.publisher_ = self.create_publisher(
            JointTrajectory, '/scaled_joint_trajectory_controller/joint_trajectory', 10)
        self.bridge = CvBridge()

        self.joint_names = [
            'shoulder_pan_joint',
            'shoulder_lift_joint',
            'elbow_joint',
            'wrist_1_joint',
            'wrist_2_joint',
            'wrist_3_joint',
        ]

        self.positions = [0.0, -1.57, 1.57, -1.57, -1.57, 0.0]
        self.step = 0.25

        self.window_name = 'UR5 Control'
        cv2.namedWindow(self.window_name)
        cv2.setMouseCallback(self.window_name, self.mouse_callback)
        self.get_logger().info('UR5 Arm Up/Down Control ready.')

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        cv2.imshow(self.window_name, frame)
        cv2.waitKey(1)

    def mouse_callback(self, event, x, y, flags, param):
        if event != cv2.EVENT_LBUTTONDOWN:
            return

        if y < 240:
            self.positions[1] -= self.step  # GORA
            direction = 'GORA'
        else:
            self.positions[1] += self.step  # DOL
            direction = 'DOL'

        self.positions[1] = max(min(self.positions[1], 0.0), -3.14)

        traj = JointTrajectory()
        traj.joint_names = self.joint_names
        point = JointTrajectoryPoint()
        point.positions = list(self.positions)
        point.time_from_start = Duration(sec=1, nanosec=0)
        traj.points.append(point)
        self.publisher_.publish(traj)

        self.get_logger().info(f'shoulder_lift_joint {direction} -> {self.positions[1]:.2f} rad')


def main(args=None):
    rclpy.init(args=args)
    node = UR5ClickControlNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
