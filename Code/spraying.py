
from gpiozero import DigitalOutputDevice
from config import SPRAYING_RELAY

pump = DigitalOutputDevice(
    SPRAYING_RELAY,
    active_high=True,
    initial_value=False
)

def start_spraying():
    pump.on()
    print("Spraying pump ON")

def stop_spraying():
    pump.off()
    print("Spraying pump OFF")
    
