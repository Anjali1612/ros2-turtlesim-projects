#!/usr/bin/env python3

import math

import rclpy
import time
from rclpy.node import Node

from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

from autonomous_mission_planner.waypoint_manager import WaypointManager
from autonomous_mission_planner.robot_state import RobotState
from autonomous_mission_planner.mission_logger import MissionLogger
from autonomous_mission_planner.obstacle_detector import ObstacleDetector



class MissionManager(Node):

    def __init__(self):

        super().__init__('mission_manager')

        self.pose = Pose()

        self.waypoint_manager = WaypointManager()
        self.state = RobotState.ROTATING

        self.waypoints_completed = 0
        self.logger = MissionLogger()

        self.start_time = time.time()

        self.total_distance = 0.0

        self.previous_x = None
        self.previous_y = None

        self.obstacle_pose = Pose()

        self.obstacle_detector = ObstacleDetector()

        self.obstacles_avoided = 0
        self.obstacle_detected_once = False

        self.avoidance_timer = 0

        self.pose_subscriber = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )

        self.obstacle_subscriber = self.create_subscription(
            Pose,
            '/obstacle/pose',
            self.obstacle_callback,
            10
        )

        self.velocity_publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        self.timer = self.create_timer(
            0.1,
            self.execute_mission
        )

        self.get_logger().info("Mission Started")

    def pose_callback(self, msg):
        self.pose = msg

    def obstacle_callback(self, msg):

        self.obstacle_pose = msg

    def execute_mission(self):

        if self.pose.x == 0.0 and self.pose.y == 0.0:
            return

        if self.obstacle_pose.x == 0.0 and self.obstacle_pose.y == 0.0:
            return


    # ---------------- DISTANCE TRACKING ----------------

        if self.previous_x is not None:

            travelled = math.sqrt(
                (self.pose.x - self.previous_x) ** 2 +
                (self.pose.y - self.previous_y) ** 2
            )

            self.total_distance += travelled

        self.previous_x = self.pose.x
        self.previous_y = self.pose.y

        velocity = Twist()

        # ---------------- DEBUG ----------------

        distance_to_obstacle = math.sqrt(
            (self.pose.x - self.obstacle_pose.x) ** 2 +
            (self.pose.y - self.obstacle_pose.y) ** 2
        )

       # ---------------- OBSTACLE DETECTION ----------------

        if (
            not self.obstacle_detected_once
            and self.obstacle_pose.x > 0.0
            and self.obstacle_detector.obstacle_detected(
                self.pose.x,
                self.pose.y,
                self.obstacle_pose.x,
                self.obstacle_pose.y
            )
        ):

            self.state = RobotState.AVOIDING_OBSTACLE

        # ---------------- MISSION COMPLETE CHECK ----------------

        if self.waypoint_manager.mission_complete():

            self.state = RobotState.MISSION_COMPLETE

        # ---------------- MISSION COMPLETE ----------------

        if self.state == RobotState.MISSION_COMPLETE:

            mission_time = time.time() - self.start_time

            average_speed = (
                self.total_distance / mission_time
                if mission_time > 0 else 0
            )

            report = {
                "mission_status": "SUCCESS",
                "mission_time_sec": round(mission_time, 2),
                "distance_travelled": round(self.total_distance, 2),
                "average_speed": round(average_speed, 2),
                "waypoints_completed": self.waypoints_completed,
                "obstacles_avoided": self.obstacles_avoided
            }

            self.logger.save_report(report)

            self.velocity_publisher.publish(velocity)

            self.get_logger().info("MISSION COMPLETE")

            self.get_logger().info(str(report))

            self.destroy_timer(self.timer)

            return

        # ---------------- CURRENT GOAL ----------------

        goal = self.waypoint_manager.get_current_waypoint()

        goal_x = goal[0]
        goal_y = goal[1]

        dx = goal_x - self.pose.x
        dy = goal_y - self.pose.y

        distance = math.sqrt(dx ** 2 + dy ** 2)

        desired_angle = math.atan2(dy, dx)

        angle_error = desired_angle - self.pose.theta

        # Normalize angle

        while angle_error > math.pi:
            angle_error -= 2 * math.pi

        while angle_error < -math.pi:
            angle_error += 2 * math.pi

        # ---------------- ROTATING ----------------

        if self.state == RobotState.ROTATING:

            if abs(angle_error) > 0.1:

                velocity.angular.z = 2.0 * angle_error

            else:

                self.state = RobotState.MOVING

                self.get_logger().info(
                    f"Moving to Waypoint ({goal_x}, {goal_y})"
                )

        # ---------------- MOVING ----------------

        elif self.state == RobotState.MOVING:

            if distance < 0.2:

                self.state = RobotState.WAYPOINT_REACHED

            else:

                velocity.linear.x = min(2.0, distance)

                velocity.angular.z = angle_error

        # ---------------- AVOIDING OBSTACLE ----------------

        elif self.state == RobotState.AVOIDING_OBSTACLE:

            velocity.linear.x = 1.0
            velocity.angular.z = 2.0

            self.avoidance_timer += 1

            if self.avoidance_timer == 1:

                self.obstacles_avoided += 1
                self.obstacle_detected_once = True

                self.get_logger().info(
                    "Obstacle Detected - Executing Avoidance Maneuver"
                )

            if self.avoidance_timer > 25:

                self.avoidance_timer = 0

                self.state = RobotState.ROTATING

                self.get_logger().info(
                    "Obstacle Cleared"
                )
        # ---------------- WAYPOINT REACHED ----------------

        elif self.state == RobotState.WAYPOINT_REACHED:

            self.get_logger().info(
                f"Waypoint Reached: ({goal_x}, {goal_y})"
            )

            self.waypoints_completed += 1

            self.waypoint_manager.next_waypoint()

            self.state = RobotState.ROTATING

        self.velocity_publisher.publish(velocity)

def main(args=None):

    rclpy.init(args=args)

    node = MissionManager()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()