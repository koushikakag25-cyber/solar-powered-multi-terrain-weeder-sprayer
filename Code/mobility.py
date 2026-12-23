
from gpiozero import PWMOutputDevice, DigitalOutputDevice
from config import *

left_pwm = PWMOutputDevice(LEFT_PWM, frequency=MOTOR_FREQUENCY)
left_dir = DigitalOutputDevice(LEFT_DIR)

right_pwm = PWMOutputDevice(RIGHT_PWM, frequency=MOTOR_FREQUENCY)
right_dir = DigitalOutputDevice(RIGHT_DIR)

def stop():
    left_pwm.value = 0
    right_pwm.value = 0

def forward(speed=0.5):
    left_dir.off()
    right_dir.off()
    left_pwm.value = speed
    right_pwm.value = speed

def reverse(speed=0.5):
    left_dir.on()
    right_dir.on()
    left_pwm.value = speed
    right_pwm.value = speed

def turn_left(speed=0.5):
    left_pwm.value = 0
    right_dir.off()
    right_pwm.value = speed

def turn_right(speed=0.5):
    right_pwm.value = 0
    left_dir.off()
    left_pwm.value = speed
