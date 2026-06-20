# Evaluation of the Hannes Hand Prosthesis Control Using ROS

## Abstract

This bachelor thesis investigates the low-level control strategies of the Hannes robotic hand prosthesis through implementation and experimental evaluation. Because the finished device provided no internal access, I treated it as a black box and developed a ROS-based framework that communicates with the proprietary Hannes interface through a custom TCP socket client. The framework executes commands while acquiring position, speed, and current data in real time, despite the limitations of the predefined communication protocol.

Position, speed, and current control were evaluated through repeatable motion and grasping tests. The results show that **position control provides the best compromise between precision, responsiveness, and object adaptation**. Speed control produces smooth motion but oscillates around the requested velocity and cannot adapt its current to the object. Current control is the most energy-efficient, but it does not provide enough motion control for reliable grasping.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="media/demos/ball_grasp.gif" width="220" alt="Mounted Hannes hand grasping a soft ball"><br>
      <sub>Mounted-hand grasp of a soft ball</sub>
    </td>
    <td align="center" width="50%">
      <img src="media/demos/bottle_grasp.gif" width="220" alt="Hannes hand grasping and lifting a bottle"><br>
      <sub>Worn-hand grasp and lift of a full bottle</sub>
    </td>
  </tr>
</table>

## The Hannes hand prosthesis

Hannes was developed through collaboration between IIT and INAIL as a high-performance, two-degree-of-freedom myoelectric prosthesis. Its underactuated architecture uses one motor and a shared tendon to drive five poly-articulated fingers. This allows the fingers to conform passively to an object's shape, while the opposable thumb supports pinch, power, and lateral grasps. The complete prosthesis is controlled through surface electromyography and includes powered wrist rotation plus articulated flexion and extension.

The hand studied in this thesis was provided to the University of Bologna's Laboratory of Automation and Robotics through its collaboration with INAIL's Prosthetics Center in Budrio.

<table align="center">
  <tr>
    <td align="center" width="50%"><img src="media/figures/hannes1.png" width="200" alt="Front view of the Hannes hand"></td>
    <td align="center" width="50%"><img src="media/figures/hannes2.png" width="200" alt="Rear view of the Hannes hand"></td>
  </tr>
</table>

## Experimental setup and data acquisition

The available system consisted of the hand alone, without the actuated wrist, prosthetic socket, batteries, or sEMG sensors. It was mounted on a fixed pedestal, powered at 12 V by a bench supply, and connected to the PC through a USB-CAN converter.

<p align="center">
  <img src="media/figures/setup.jpg" width="250" alt="Experimental setup with the Hannes hand, power supply, and USB-CAN converter"><br>
  <sub>Bench setup used for control characterization and data acquisition.</sub>
</p>

Communication was restricted to the precompiled **Hannes Interface v2.0**, which exposes commands such as:

| Command | Meaning |
|---|---|
| `MOVE PS <position> <duty>` | Position control, with position and duty cycle from 0–100% |
| `MOVE SP <speed> <O/C>` | Speed control in the opening or closing direction |
| `MOVE CR <current> <O/C>` | Current control in the opening or closing direction |
| `GET PRM <parameter>` | Read position, speed, or current |

All values are reported as percentages of the device's allowed range. Protocol details are available in the [Hannes Interface v2.0 user manual](references/manuals/hannes_interface_v2.pdf), which is written in Italian.

The interface acts as a TCP server at `127.0.0.1:1992`. My ROS client uses a polling thread and command queue so that movement commands and sensor requests can run concurrently. Position, speed, and current are published on separate ROS topics, while a logging-control topic marks the useful portion of each acquisition. A subscriber node then saves the synchronized datasets used by the analysis scripts. A mock publisher was also implemented to continue development without physical access to the hand.

<p align="center">
  <img src="media/figures/architecture.png" width="900" alt="ROS architecture for commanding the Hannes hand and acquiring data"><br>
  <sub>ROS-based command, polling, logging, and plotting architecture.</sub>
</p>

## Experimental results

### Grasping tasks

Grasping tests covered objects with different shapes, stiffnesses, and weights: a 3D-printed cube, soft ball, 3D-printed cylinder, plastic cup, highlighter, and a full metal bottle weighing approximately 1 kg. Objects were manually positioned before commanding the hand to close; most tests used the fixed pedestal, while the bottle was also tested with the prosthesis worn.

<table>
  <tr>
    <td align="center" width="16%"><img src="media/grasping_tests/red.jpeg" width="100%" alt="Red cube grasp"><br><sub>Cube</sub></td>
    <td align="center" width="16%"><img src="media/grasping_tests/ball.jpeg" width="100%" alt="Soft ball grasp"><br><sub>Ball</sub></td>
    <td align="center" width="16%"><img src="media/grasping_tests/black.jpeg" width="100%" alt="Black cylinder grasp"><br><sub>Cylinder</sub></td>
    <td align="center" width="16%"><img src="media/grasping_tests/cup.jpeg" width="100%" alt="Plastic cup grasp"><br><sub>Cup</sub></td>
    <td align="center" width="16%"><img src="media/grasping_tests/pen.jpeg" width="100%" alt="Highlighter grasp"><br><sub>Highlighter</sub></td>
    <td align="center" width="16%"><img src="media/grasping_tests/bottle.jpeg" width="100%" alt="Full metal bottle grasp"><br><sub>Bottle</sub></td>
  </tr>
</table>

These tests confirmed the benefit of the underactuated fingers: the hand conformed to objects ranging from thin and compliant to large and heavy. Position control was the only mode that consistently combined stable retention, controlled current, and adaptation to the object, making it the most practical of the three strategies for grasping.

### Position control

<table>
  <tr>
    <td align="center" width="50%"><img src="results/final_plots/position/positions_0.png" width="100%" alt="Position responses at different duty cycles"></td>
    <td align="center" width="50%"><img src="results/final_plots/position/duty_60_currents.png" width="100%" alt="Current at different target positions with 60 percent duty cycle"></td>
  </tr>
</table>

Increasing the duty cycle produced a faster response but also larger current peaks. With the same 60% duty cycle, different target positions required different currents and produced different steady-state errors. Position control gave the fastest complete closing response—approximately **0.7 s**—while retaining direct control over both the target position and available power.

### Speed control

<table>
  <tr>
    <td align="center" width="50%"><img src="results/final_plots/speed/speed_C_speeds.png" width="100%" alt="Measured closing speeds for different requested speed values"></td>
    <td align="center" width="50%"><img src="results/final_plots/speed/speed_C_currents.png" width="100%" alt="Current consumption during speed-controlled closing"></td>
  </tr>
</table>

The hand could not reach requested speeds above approximately **83%** of its maximum and oscillated around each speed setpoint. Current consumption increased with requested speed, but the controller did not adapt it to contact conditions. During grasping, this produced uncontrolled peaks of up to approximately **1.2 A**.

### Current control

<table>
  <tr>
    <td align="center" width="50%"><img src="results/final_plots/current/current_C_positions.png" width="100%" alt="Position response under current control"></td>
    <td align="center" width="50%"><img src="results/final_plots/current/current_C_currents.png" width="100%" alt="Measured currents under current control"></td>
  </tr>
</table>

Current control provided the lowest sustained energy consumption and a closing time of roughly **0.9 s** in representative tests. However, the measured current did not remain at the higher requested setpoints once motion ended, and hand speed could not be modulated independently. It was therefore efficient for free motion but unsuitable for precise object manipulation.

### Overall comparison

<table>
  <tr>
    <td align="center" width="50%"><img src="results/final_plots/control_comparisons/control_comparisons_Position_C.png" width="100%" alt="Position comparison between the three controllers"></td>
    <td align="center" width="50%"><img src="results/final_plots/control_comparisons/control_comparisons_CURRENTS_C.png" width="100%" alt="Current comparison between the three controllers"></td>
  </tr>
</table>

The ROS setup made real-time characterization possible despite the closed device interface. Across the motion and grasping experiments, **position control was the most effective mode**: it offered the best precision–responsiveness trade-off and could limit effort while adapting to objects. Speed control was smooth but unstable and non-adaptive, while current control was efficient but lacked the modulation required for grasping.

Additional selected figures are available in [`results/final_plots/`](results/final_plots/).

## Software contribution

The main implementation is the [`hannes_control`](src/ros/hannes_control/) ROS 1 package:

- `hannes_client.py` starts the vendor interface, manages TCP commands, and publishes position, speed, and current.
- `data_logger.py` subscribes to the `/hand/*` topics and records selected experiment intervals.
- `tracking_client.py` executes predefined motion sequences for tracking experiments.
- `mock_publisher.py` generates synthetic measurements for testing without the prosthesis.

Plotting and inspection scripts are under [`src/analysis/`](src/analysis/). The recorded CSV files are grouped in [`data/`](data/), selected results in [`results/final_plots/`](results/final_plots/), and intermediate plots in [`results/exploratory_plots/`](results/exploratory_plots/).

```text
.
├── src/                    # ROS package and Python analysis code
├── data/                   # Experimental, comparison, and development datasets
├── results/                # Final and exploratory plots 
├── media/                  # Demo GIFs, setup figures, and grasping images
├── infrastructure/docker/  # ROS Noetic development container
├── references/             # Papers and Hannes interface manual
└── archive/                # Legacy material retained for traceability
```

## Running the ROS environment

The container targets ROS Noetic on Linux and expects X11 access plus the serial devices `/dev/ttyUSB0` and `/dev/ttyUSB1`.

```bash
docker build -t final3 infrastructure/docker
./infrastructure/docker/run_ros.sh
```

Inside the container:

```bash
rosrun hannes_control hannes_client.py
rosrun hannes_control data_logger.py
```

Analysis dependencies can be installed with `pip install -r src/analysis/requirements.txt`.

## Thesis material

- [Bachelor thesis](Tesi_Tommaso_Calzolari.pdf)
- [Presentation (PDF)](PRESENTAZIONE.pdf)
