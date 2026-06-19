# Use the full ROS Noetic desktop image from OSRF
FROM osrf/ros:noetic-desktop-full

ENV DEBIAN_FRONTEND=noninteractive
ENV ROS_DISTRO=noetic

# Install useful tools and GUI support
RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-colcon-common-extensions \
    python3-catkin-tools \
    python3-tk \
    git \
    nano \
    lsof \
    curl \
    wget \
    lsb-release \
    build-essential \
    x11-apps \
    nano \
    && rm -rf /var/lib/apt/lists/*

# Create workspace
WORKDIR /home/developer/catkin_ws
RUN mkdir -p src

# Add colorful prompt and ROS sourcing to .bashrc
RUN echo '\
if [ -x /usr/bin/dircolors ]; then\n\
    eval "$(dircolors)"\n\
    alias ls="ls --color=auto"\n\
    alias grep="grep --color=auto"\n\
    alias fgrep="fgrep --color=auto"\n\
    alias egrep="egrep --color=auto"\n\
fi\n\
export PS1="\\[\\e[1;36m\\]\\u@\\h:\\[\\e[1;33m\\]\\w\\[\\e[0m\\]$ "\n\
source /opt/ros/noetic/setup.bash\n\
[ -f /home/developer/catkin_ws/devel/setup.bash ] && source /home/developer/catkin_ws/devel/setup.bash\n\
' >> /root/.bashrc

# Add entrypoint script
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
CMD ["bash"]

