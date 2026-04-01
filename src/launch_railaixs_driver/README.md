# launch_local_navigation3d

## Package Description

A ROS2 package providing launch and configuration files for a 3D local navigation pipeline described. The pipeline consists of a sequence of components.

The central part of the pipeline consists of the following components.:

- `OctoMapHeightModNode` which is part of the package [octomap_utils](https://github.com/ChronoCookie/octomap_utils).
- `AstarPlannerNode` which is part of the package [octomap_astar](https://github.com/ChronoCookie/octomap_astar).
- `PathToTfConverterNode` which is part of the package [conversion_poses_to_tf](https://github.com/ChronoCookie/conversion_poses_to_tf)

Optional components used as mockups to provide virtual Input are:

- `OctomapMockupPublisherNode` which is part of the package [octomap_utils](https://github.com/ChronoCookie/octomap_utils).
- `InteractiveMarkerPointXYZNode` which is part of the package [imarker_pose_mockups](https://github.com/ChronoCookie/imarker_pose_mockups).

More details are described in the package [local-3d-navigation-ros](https://github.com/ChronoCookie/local-3d-navigation-ros), containing the documentation for this project.

## Context

This package was developed in the context of the practical course [Robot Programming with ROS](https://www.campus.fh-aachen.de/campus/all/module.asp?gguid=0x5E211DB0797E41D8AA4D16A0B5DCD230&tguid=0x19695891BD9C427CBAFA53959E0A2425&lang=en) at the FH Aachen in the summer semester 2024. The goal was to develop a 3D navigation for the Boston Dynamics robot Spot in the context of the [the Aachen Legged Rescue Team (ALeRT)](https://maskor.fh-aachen.de/projects/ALeRT/) of the FH Aachen and the RWTH Aachen. The project was part of the preparation for the participation in the Rescue League at RoboCup 2024 in Eindhoven, where the team achieved the [3rd place](https://robocup.de/2024/07/28/robocup-2024-in-eindhoven/).

This package is part of a pipeline for the context in which it was developed, see the following package which represents the composition: https://github.com/ChronoCookie/local-3d-navigation-ros

## Usage

> **NOTE**:  This repo contains only the shared resources for the pipeline. Essentially, the usage is illustrated by the example in the next section. You can have your own composition.

If you build this package, the shared resources will be available.

```bash
colcon build --packages-select launch_local_navigation3d
```

### Example

> **NOTE**: To plan a path, free voxels in the octomap must be connected. Goal and Start do not have to be inside the octomap, the planner will use the closest position in the map as a substitute.

This package contains three sample launch files for the pipeline. This package contains three sample launch files for the pipeline, which are explained in this section.

In short, for this example, you can have a different input for the star in terms of the Octomap, the start pose, and the finish pose.  **You may need at least one update for each topic to be published.**

In the example launchfiles, this can be done by modifying the following variables:

```python
# You input for the octomap
topic_octomap = '/octomap_mockup_publisher/out/octoMapMockup'
# Your start pose e.g. point of `base_link` of the robot
topic_atarStartPoint = '/interactive_marker_node_start/out/pose3d/start'
# Your navigation goal point
topic_atarGoalPoint = '/interactive_marker_node_goal/out/pose3d/goal' 
```

#### Example - Virtual 3D-poses and virtual Octomap

This example uses mockups and allows you to see the path planing by moving the markers. The octomap is a simple cube with a bottom that is `occupied` and voxels above that are free. `The` free voxels are the space that can be used for path planning.

```bash
# NOTE: Make sure the package is sourced
ros2 launch launch_local_navigation3d example01_viz.launch.py
```

#### Example - Virtual 3D-poses and real Octomap

This example assumes the use of [octomap_server](https://index.ros.org/p/octomap_server/) and it's default topic `/octomap/full`. This example also uses interactive markers.

```bash
# NOTE: Make sure the package is sourced
ros2 launch launch_local_navigation3d example02_viz.launch.py
```

#### Example - Real 3D-poses and real Octomap

This example assumes the use of [octomap_server](https://index.ros.org/p/octomap_server/) and it's default topic `/octomap/full`. **The input of the start and destination point must be set by yourself**, the idea for the start point is for example the point of the base_link of a robot. The idea for the destination point is to be a point provided by another component outside this pipeline, such as a global navigation or a manually defined point.

```bash
# NOTE: Make sure the package is sourced
ros2 launch launch_local_navigation3d example03_viz.launch.py
```

## ToDo

- [ ] Create an example containing all parameters
    - [ ] Create config files for the nodes in question in config folder of this repo
- [ ] Rework RVIZ config in a propper way (names etc.)

## References

The launch file is composed of nodes from the following packages:

- https://github.com/ChronoCookie/imarker_pose_mockups
- https://github.com/ChronoCookie/conversion_poses_to_tf
- https://github.com/ChronoCookie/octomap_utils
- https://github.com/ChronoCookie/octomap_astar