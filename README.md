# ai_worker_vision_pipeline

Modular **ROS 2 Jazzy** perception pipeline designed for the **ROBOTIS AI Worker** (`rmw_zenoh_cpp`). Built for real-time object detection, 3D spatial localization, and multi-face block recognition with an offline test harness so anyone can run it without robot hardware.

## Architecture

- Camera / Bag (`/camera/color/image_raw`) -> `detector_node` (YOLOv8 / OpenCV) -> `/ai_worker/detections` -> 3D Localization & Downstream Control

## Quickstart (ROS 2 Jazzy)

```bash
source config/zenoh_env.sh
colcon build --packages-select ai_worker_vision_pipeline
source install/setup.bash
ros2 launch ai_worker_vision_pipeline vision_pipeline.launch.py
```

## Offline Check (macOS / Linux)

```bash
python3 scripts/demo_offline.py --source sample.jpg --conf 0.45
```

## Roadmap
- [x] ROS 2 Jazzy `ament_python` package scaffold & Zenoh config
- [x] Base `detector_node` and offline smoke test
- [ ] `cv_bridge` + YOLOv8 inference integration
- [ ] Depth deprojection & 3D localization node
- [ ] Demo GIF & benchmark results

## License
MIT