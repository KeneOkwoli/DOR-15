# DOR-15 (Bio-Inspired Robot)

## Overview
DOR-15 (Doris) is a bio-inspired hexapod robot developed as part of a team project for the module **5ENT1144 - Team Project**. The robot is capable of locomotion, obstacle avoidance, phototaxis (light-seeking), and a predator response, all controlled by a Raspberry Pi Pico using various sensors and servos.

## Project Aims
- Design and manufacture a biologically-inspired walking robot using CAD and 3D printing.
- Integrate electronics including servos, ultrasonic sensors, and a light sensor.
- Develop low-level servo control programming.
- Implement high-level behaviour-based state machine control.

## Features
- **Walking** using 12 servos controlling six legs (two joints per leg).
- **Obstacle avoidance** with dual ultrasonic sensors.
- **Phototaxis** using a BH1750 light sensor and exponential moving average (EMA) filtering.
- **Predator response** with dynamic head movement and wing flaring behaviour.
- **Rotating head** to dynamically scan the environment.

## Hardware
- Raspberry Pi Pico microcontroller
- PCA9685 16-Channel Servo Driver
- FS90MG Metal Gear Servos
- HC-SR04 Ultrasonic Distance Sensors
- BH1750 Light Intensity Sensor
- 3D Printed Frame (Fusion360 Designs)

## Software
- **Language**: CircuitPython
- **Libraries Used**:
  - `adafruit_pca9685`
  - `adafruit_motor`
  - `bh1750`
  - `adafruit_hcsr04`
- **State Machine Logic** for autonomous behaviour control.


## 📽️ Presentation Video
[![Watch the video](./doris_thumbnail.png)](https://www.youtube.com/watch?v=owJRCTvDJKI)

Click the image above to watch our full project presentation!

## Team Members
- Kenechukwu Okwoli
- Szymon Slek
- Wojciech Slek
