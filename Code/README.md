
# Semi-Automated Weeder Cum Sprayer Bot

## Project Overview
This project develops a semi-automated agricultural robot
integrating three modules:

1. Four-wheel-drive mobility system
2. Mechanical weed-removal system
3. Precision spraying system

## Hardware
- Raspberry Pi 4 Model B (4 GB)
- Cytron MDD20A dual-channel motor driver
- Four 12 V geared DC motors
- Four agricultural-tread wheels
- Weeding motor and relay
- 12 V diaphragm pump and relay
- Raspberry Pi Camera Module 3
- 12 V battery and solar charging system

## Software
- Python
- Raspberry Pi OS
- gpiozero GPIO library

## Main Functions
- Forward and reverse movement
- Left and right turning
- Stop operation
- Weeding ON/OFF
- Spraying ON/OFF

## Development Status
Initial software structure and control functions are
prepared for the proposed hardware architecture.

Hardware integration and physical testing are pending.

## Safety
Motors and pumps must use suitable driver circuits.
Never connect high-current loads directly to Raspberry Pi GPIO.
