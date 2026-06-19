#!/bin/bash

# Auto-build the workspace if needed
if [ ! -f /home/developer/catkin_ws/devel/setup.bash ]; then
    echo "🔧 Building Catkin workspace..."
    cd /home/developer/catkin_ws
    source /opt/ros/noetic/setup.bash
    catkin_make
fi

# Source environments
source /opt/ros/noetic/setup.bash
source /home/developer/catkin_ws/devel/setup.bash

# Launch whatever command was passed (default: bash)
exec "$@"
