# CircuitPython code for controlling servos with PCA9685 on a Raspberry Pi Pico
import board
import busio
import time
from adafruit_pca9685 import PCA9685
from adafruit_motor import servo
from adafruit_servokit import ServoKit

# Initialize I2C bus using GP21 for SCL and GP20 for SDA
i2c = busio.I2C(board.GP21, board.GP20)  # SCL, SDA pins on the Pico

# Initialize the PCA9685 using the default address (0x40)
pca = PCA9685(i2c)
pca.frequency = 50  # Set the PWM frequency to 50Hz (good for servos)

# Create servo objects
servos = []
servo_channels = [0, 1, 2, 3, 4, 5,6,7,8,9,10,11,12]  # Channels where servos are connected

# Initialize servos
for channel in servo_channels:
    servos.append(servo.Servo(pca.channels[channel]))

# Function to set servo angle (0-180 degrees)
def set_servo_angle(servo_index, angle):
    if 0 <= servo_index < len(servos) and 0 <= angle <= 180:
        servos[servo_index].angle = angle
        return True
    return False

try:
    print("Testing I2C connection to PCA9685...")
    pca.frequency = 50
    print("PCA9685 found and initialized!")

    # Move each servo to 90 degrees initially
    print("Setting all servos to 90 degrees")
    for i in range(len(servos)):
        set_servo_angle(i, 90)
        time.sleep(0.5)  # Small delay between each movement
    
    # Sweep all servos through full range
    print("Sweeping all servos through full range")
    for angle in range(0, 181, 10):
        for i in range(len(servos)):
            set_servo_angle(i, angle)
        time.sleep(0.2)

    # Return all servos to center position
    print("Returning all servos to 90 degrees")
    for i in range(len(servos)):
        set_servo_angle(i, 90)
        time.sleep(0.2)

    # Detach servos (stop sending signal) - optional
    for s in servos:
        s.angle = None

except KeyboardInterrupt:
    print("Program stopped")
    for s in servos:
        s.angle = None
except Exception as e:
    print(f"Error: {e}")
    print("Check your connections and make sure the PCA9685 is properly connected to GP20 (SDA) and GP21 (SCL).")
    try:
        for s in servos:
            s.angle = None
    except:
        pass