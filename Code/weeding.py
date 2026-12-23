
from gpiozero import DigitalOutputDevice
from config import WEEDING_RELAY

weeding = DigitalOutputDevice(
    WEEDING_RELAY,
    active_high=True,
    initial_value=False
)

def start_weeding():
    weeding.on()
    print("Weeding system ON")

def stop_weeding():
    weeding.off()
    print("Weeding system OFF")
  
