from enum import Enum

class RobotState(Enum):

    ROTATING = 1

    MOVING = 2

    AVOIDING_OBSTACLE = 3

    WAYPOINT_REACHED = 4

    MISSION_COMPLETE = 5