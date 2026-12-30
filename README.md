# Vision-Based Autonomous Navigation Simulator

A 2D autonomous-navigation sandbox built with Python, Pygame, OpenCV and NumPy. The initial milestone provides a kinematic robot, a rendered track, camera-frame capture, basic path segmentation, and a reusable PID controller. Autonomous closed-loop tracking and obstacle avoidance are the next milestones.

## Current status

**Milestone 1: simulator foundation**

- 2D Pygame environment with a curved, high-contrast track.
- Bicycle-model robot motion with bounded steering and speed.
- Keyboard control for manual testing.
- Camera-like frame capture from the rendered world.
- OpenCV path mask and centerline estimate.
- PID controller implementation with derivative filtering and integral clamping.
- Unit tests for the PID controller and vision pipeline.

The robot is not yet autonomously following the track. At this stage, manual control is deliberate: it lets us validate the simulator and perception pipeline before closing the control loop.

## Quick start

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
python main.py
```

## Controls

- **W / Up**: accelerate
- **S / Down**: brake
- **A / Left**: steer left
- **D / Right**: steer right
- **R**: reset robot
- **Esc**: quit

The debug overlay shows the camera frame, thresholded path mask, detected path center and estimated lateral error.

## Project structure

```text
.
├── main.py
├── config.py
├── requirements.txt
├── simulation/
│   ├── environment.py
│   ├── robot.py
│   └── track.py
├── vision/
│   ├── preprocessing.py
│   └── path_detection.py
├── control/
│   └── pid_controller.py
├── navigation/
│   └── navigation_manager.py
├── evaluation/
│   └── metrics.py
└── tests/
    ├── test_pid.py
    └── test_path_detection.py
```

## Architecture

1. The simulation renders the track and robot.
2. A virtual camera crops a forward-facing region of the rendered frame.
3. OpenCV segments the bright track surface and estimates its center near a look-ahead row.
4. The navigation layer exposes a signed lateral error.
5. The PID module converts error into a bounded steering command (to be connected in the autonomous milestone).

The perception pipeline intentionally works from image pixels, not the track's internal geometric definition.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Planned milestones

- [x] Simulator and robot kinematics foundation
- [x] Camera-frame path segmentation and center estimate
- [x] Reusable PID controller
- [ ] Closed-loop autonomous path following and tuning
- [ ] Obstacle detection and stop / avoid / resume states
- [ ] Tracking metrics, plots and reproducible evaluation

## Limitations

This is a 2D educational simulator, not a validated physical-robot controller. The current vision method assumes a high-contrast track and does not handle arbitrary lighting, shadows, occlusion or complex scenes.
