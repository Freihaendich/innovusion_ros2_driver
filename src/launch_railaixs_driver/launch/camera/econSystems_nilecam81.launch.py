from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # Verzeichnis abrufen, in dem die Konfigurationsdateien gespeichert sind
    package_share_directory = get_package_share_directory('launch_railaixs_driver')

    # Pfade zu den Konfigurationsdateien definieren
    configFilePath_eConSystems_nileCam81_4k16fps = os.path.join(package_share_directory, 'config', 'camera/gst_stereo_cam_ros_driver_eConSystems_nileCam81_4k16fps.config.yaml')
    configFilePath_eConSystems_nileCam81_fhd60fps = os.path.join(package_share_directory, 'config', 'camera/gst_stereo_cam_ros_driver_eConSystems_nileCam81_fhd60fps.config.yaml')

    # Pfad zu deinem Bash-Skript definieren
    bash_script_path = os.path.join(package_share_directory, 'resource', 'script/linux_nileCam81_cameraSetting.sh')

    # Hinzufügen eines Bash-Skript-Aufrufs
    execute_bash_script = ExecuteProcess(
        cmd=['bash', bash_script_path],
        output='screen'
    )

    # Definieren der Nodes mit direktem Laden der YAML-Datei
    camera_node_4k16fps = Node(
        package='gst_stereo_cam_ros_driver',
        executable='gst_stereo_cam_ros_driver',
        name='camera_node_4k16fps',
        parameters=[configFilePath_eConSystems_nileCam81_4k16fps],
        output='screen',
    )

    camera_node_fhd60fps = Node(
        package='gst_stereo_cam_ros_driver',
        executable='gst_stereo_cam_ros_driver',
        name='camera_node_fhd60fps',
        parameters=[configFilePath_eConSystems_nileCam81_fhd60fps],
        output='screen',
    )

    return LaunchDescription([
        # Ausführen des Bash-Skripts
        execute_bash_script,

        # Starten der Nodes mit den Konfigurationsdateien
        camera_node_4k16fps,
        camera_node_fhd60fps,
    ])
