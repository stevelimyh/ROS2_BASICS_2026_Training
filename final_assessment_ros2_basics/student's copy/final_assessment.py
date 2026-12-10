import rclpy
import math
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseArray, Pose
from perception_msgs.srv import GetObjectLocation
import numpy as np
import time

class TurtleBotAruco(Node):
    def __init__(self):
        super().__init__('final_assessment')
        # Recommended values, change if you want!
        self.distance_threshold = 0.5
        self.max_linear_velocity = 0.1
        self.max_angular_velocity = 1.0

        # ---- HINT (added, not in original template) ----------------------
        #  Set up here: a service CLIENT for GetObjectLocation on 'find_objects'
        #  (Practical 8), and a PUBLISHER of Twist on '/cmd_vel' (Practical 3).
        #  You may also add a "too close" reverse distance and an angle tolerance.
        # ------------------------------------------------------------------

    def check_tag(self):
        #-----------------------------------------------------------------------
        #                    TODO:
        #  Create a function check the tag poses, and move the robot accordingly
        #------------------------------------------------------------------------
        # ---- HINT (added, not in original template) ----------------------
        #   1. pose = self.get_tag_pose()
        #   2. If no tag (pose is None): stop the robot, then return   [Level 1]
        #   3. distance = self.get_tag_distance(forward, lateral)
        #      angle    = self.get_tag_angle(forward, lateral)
        #      (camera frame: forward = pose.position.z, lateral = pose.position.x)
        #   4. Decide, then call self.move_turtlebot(linear, angular):
        #        [Level 4] |angle| too large -> rotate to face the tag
        #        [Level 1] far               -> forward (slow down as it nears)
        #        [Level 2] at stop distance  -> stop
        #        [Level 3] too close         -> reverse
        # ------------------------------------------------------------------
        pass

    def get_tag_pose(self):
        #------------------------------------------------
        #                    TODO:
        #  Create a function to get the pose of the tag
        #------------------------------------------------
        # ---- HINT (added, not in original template) ----------------------
        #  - Wait for the 'find_objects' service to be available.
        #  - Build an empty GetObjectLocation.Request(), call it (call_async),
        #    and wait with rclpy.spin_until_future_complete.
        #  - Return response.object_pose if response.result is True, else None.
        # ------------------------------------------------------------------
        pass

    def move_turtlebot(self, linear_velocity, angular_velocity):
        #------------------------------------------------
        #                    TODO:
        #  Create a function to move the robot
        #------------------------------------------------
        # ---- HINT (added, not in original template) ----------------------
        #  Create a Twist, set twist.linear.x and twist.angular.z,
        #  then publish it with your /cmd_vel publisher.
        # ------------------------------------------------------------------
        pass

    def get_tag_distance(self, x, y):
        return math.sqrt((x ** 2) + (y ** 2))

    def get_tag_angle(self, x, y):
        return np.arctan(y/x)

def main(args=None):
    rclpy.init(args=args)
    turtlebot_move = TurtleBotAruco()
    while(rclpy.ok()):
        turtlebot_move.check_tag()
    turtlebot_move.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
