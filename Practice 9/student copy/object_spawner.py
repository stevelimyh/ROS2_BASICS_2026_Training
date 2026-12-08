import time
import rclpy
from rclpy.node import Node
from perception_msgs.srv import GetObjectLocation
from visualization_msgs.msg import Marker

class ObjectSpawnerNode(Node):
    def __init__(self):
        super().__init__('object_spawner_node')

        #------------------------------------------------
        #                    TODO:
        #  Create your Service Client here! Remember to check
        #  what is the Client type you need.
        #------------------------------------------------

        # provided, do not modify: publishes the marker for RViz
        self.marker_publisher = self.create_publisher(Marker, 'visualization_marker', 10)

    def send_request(self):
        #------------------------------------------------
        #                    TODO:
        #  Populate the send_request function. This is where you should craft your
        #  request and read the response. If an object was detected, print its pose
        #  and pass it to self.publish_markers()
        #------------------------------------------------
        pass

    # provided, do not modify this function
    def publish_markers(self, pose):
        marker = Marker()
        marker.header.frame_id = 'map'  # must match the Fixed Frame in RViz
        marker.header.stamp = self.get_clock().now().to_msg()
        marker.ns = 'aruco'
        marker.id = 0

        # Set the pose of the marker
        marker.pose = pose

        # set shape, Arrow: 0; Cube: 1 ; Sphere: 2 ; Cylinder: 3
        marker.type = Marker.CUBE
        marker.action = Marker.ADD

        # Set the scale of the marker
        marker.scale.x = 0.1
        marker.scale.y = 0.1
        marker.scale.z = 0.1

        # Set the color (alpha must be non-zero or the marker is invisible)
        marker.color.r = 0.0
        marker.color.g = 1.0
        marker.color.b = 0.0
        marker.color.a = 1.0

        self.marker_publisher.publish(marker)

def main():
    rclpy.init()
    node = ObjectSpawnerNode()
    while rclpy.ok():
        node.send_request()
        time.sleep(0.5)  # throttle service calls (also stops an empty send_request spinning the CPU)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
