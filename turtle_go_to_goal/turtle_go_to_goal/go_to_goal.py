#!/usr/bin/env python3

import math

import rclpy
from rclpy.node import Node

from turtlesim.msg import Pose
from geometry_msgs.msg import Twist


class GoToGoal(Node):

    def __init__(self):

        super().__init__('go_to_goal')

        self.pose = Pose()

        self.goal_x = 8.0
        self.goal_y = 6.0

        self.pose_sub = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )

        self.vel_pub = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        self.timer = self.create_timer(
            0.1,
            self.move_to_goal
        )

    def pose_callback(self, msg):
        self.pose = msg

    def move_to_goal(self):

        vel = Twist()

        dx = self.goal_x - self.pose.x
        dy = self.goal_y - self.pose.y

        distance = math.sqrt(dx**2 + dy**2)

        desired_angle = math.atan2(dy, dx)

        angle_error = desired_angle - self.pose.theta

        vel.linear.x = 1.5 * distance
        vel.angular.z = 6.0 * angle_error

        if distance < 0.1:

            vel.linear.x = 0.0
            vel.angular.z = 0.0

            self.get_logger().info(
                "Goal Reached!"
            )

        self.vel_pub.publish(vel)


def main(args=None):

    rclpy.init(args=args)

    node = GoToGoal()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()