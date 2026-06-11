# ROS2 Turtlesim Projects

A collection of ROS2 robotics projects developed while learning autonomous navigation, robot control, finite state machines, and software architecture using Turtlesim.

---

# Technologies Used

* ROS2 Humble
* Python 3
* Ubuntu 22.04 (WSL)
* Turtlesim
* Git & GitHub

---

# Project 1: Turtle Go To Goal

## Aim

Develop a ROS2 node capable of navigating a turtle from its current position to a user-defined goal position.

## Concepts Learned

* ROS2 Nodes
* Publishers
* Subscribers
* Pose Feedback
* Velocity Control
* Coordinate Transformations

## Features

* Goal-based navigation
* Real-time pose tracking
* Linear velocity control
* Angular velocity control
* Automatic goal stopping

## Topics Used

### Subscribed Topics

```text
/turtle1/pose
```

### Published Topics

```text
/turtle1/cmd_vel
```

## Execution Steps

1. Start Turtlesim
2. Run Go To Goal Node
3. Provide target coordinates
4. Turtle automatically reaches destination

## Learning Outcome

This project provided a foundation for robot motion control and ROS2 communication.

---

# Project 2: Autonomous Mission Planner

## Aim

Develop an autonomous robot capable of executing a complete navigation mission involving multiple waypoints, obstacle detection, obstacle avoidance, mission analytics, and report generation.

## Concepts Learned

* Finite State Machines (FSM)
* Multi-Waypoint Navigation
* Mission Planning
* Obstacle Detection
* Obstacle Avoidance
* JSON Configuration Files
* ROS2 Launch Files
* Mission Analytics

## Features

* Multi-waypoint navigation
* Finite State Machine architecture
* Configurable missions using JSON
* Obstacle detection
* Obstacle avoidance
* Mission statistics generation
* Automatic mission reports
* ROS2 launch support

## FSM States

```text
ROTATING
MOVING
AVOIDING_OBSTACLE
WAYPOINT_REACHED
MISSION_COMPLETE
```

## Topics Used

### Subscribed Topics

```text
/turtle1/pose
/obstacle/pose
```

### Published Topics

```text
/turtle1/cmd_vel
```

## Project Architecture

```text
autonomous_mission_planner/

├── mission_manager.py
├── waypoint_manager.py
├── obstacle_detector.py
├── mission_logger.py
├── robot_state.py
├── mission.json
└── launch/
```

## Mission Workflow

```text
Load Mission
      ↓
Select Waypoint
      ↓
Rotate Towards Goal
      ↓
Move Towards Goal
      ↓
Detect Obstacle
      ↓
Avoid Obstacle
      ↓
Reach Waypoint
      ↓
Generate Report
```

## Execution Steps

### Terminal 1

```bash
ros2 run turtlesim turtlesim_node
```

### Terminal 2

```bash
ros2 service call /spawn turtlesim/srv/Spawn "{x: 5.5, y: 5.5, theta: 0.0, name: 'obstacle'}"
```

### Terminal 3

```bash
ros2 run autonomous_mission_planner mission_manager
```

## Mission Report Example

```json
{
    "mission_status": "SUCCESS",
    "mission_time_sec": 24.5,
    "distance_travelled": 18.2,
    "average_speed": 0.74,
    "waypoints_completed": 4,
    "obstacles_avoided": 1
}
```

## Learning Outcome

This project introduced software architecture concepts commonly used in autonomous robots, including mission execution, state machines, navigation logic, and reactive behaviors.

---

# Future Projects

* Obstacle Avoidance Robot
* Turtle Delivery Robot
* Patrol Robot
* Multi-Turtle Coordination
* SLAM-Based Navigation
* Nav2 Integration

---

# Author

Swetanjali Yadav

Automation & Robotics Engineering Student

Aspiring Autonomous AI & Robotics Software Engineer
