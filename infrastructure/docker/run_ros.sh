#!/bin/bash

# Resolve the repository independently of where this script is launched.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
LOCAL_SRC_DIR="${REPO_ROOT}/src/ros"

# Make sure the GUI display can be accessed by Docker
xhost +local:root

# Run the container
docker run -it --rm \
  --device=/dev/ttyUSB0 \
  --device=/dev/ttyUSB1 \
  --privileged \
  --env DISPLAY=$DISPLAY \
  --env QT_X11_NO_MITSHM=1 \
  --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" \
  --volume="${LOCAL_SRC_DIR}:/home/developer/catkin_ws/src:rw" \
  --name ros_dev \
  final3

# write a docker compose file to run the above command becasue it's better for multiple containerr support
