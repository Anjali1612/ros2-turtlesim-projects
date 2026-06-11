import math


class ObstacleDetector:

    def __init__(self, safe_distance=3.0):

        self.safe_distance = safe_distance

    def obstacle_detected(
        self,
        robot_x,
        robot_y,
        obstacle_x,
        obstacle_y
    ):

        distance = math.sqrt(
            (robot_x - obstacle_x) ** 2 +
            (robot_y - obstacle_y) ** 2
        )

        return distance < self.safe_distance