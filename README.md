# robot_click_control

Prosty projekt ROS 2 do sterowania robotem UR5 kliknięciami myszką.

# 1. Pobranie projektu
```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/Arek445/robot_click_control.git
```

# 2. Zbudowanie paczki
```bash
cd ~/ros2_ws
source /opt/ros/$ROS_DISTRO/setup.bash
colcon build --packages-select robot_click_control
source install/setup.bash
```

# 3. Uruchomienie wszystkiego jedną komendą
```bash
ros2 launch robot_click_control ur5_click_project.launch.py
```

# 4. Sterowanie
- Kliknij **powyżej czarnej linii** – ramię jedzie w górę.
- Kliknij **poniżej czarnej linii** – ramię jedzie w dół.

# 5. Zatrzymanie
Wciśnij `Ctrl + C` w terminalu.