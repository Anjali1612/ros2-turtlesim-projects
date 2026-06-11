import json


class WaypointManager:

    def __init__(self):

        with open(
            "/home/robocist/ros2_ws/src/autonomous_mission_planner/autonomous_mission_planner/mission.json",
            "r"
        ) as file:

            data = json.load(file)

        self.waypoints = data["waypoints"]

        self.current_waypoint = 0

    def get_current_waypoint(self):

        return self.waypoints[self.current_waypoint]

    def next_waypoint(self):

        self.current_waypoint += 1

    def mission_complete(self):

        return self.current_waypoint >= len(self.waypoints)