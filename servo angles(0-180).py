# CircuitPython code for controlling servos with PCA9685 on a Raspberry Pi Pico
import board
import busio
import time
from adafruit_pca9685 import PCA9685
from adafruit_motor import servo

# Initialize I2C bus using GP21 for SCL and GP20 for SDA
i2c = busio.I2C(board.GP21, board.GP20)  # SCL, SDA pins on the Pico
# Initialize the PCA9685 using the default address (0x40)
pca = PCA9685(i2c)
pca.frequency = 50  # Set the PWM frequency to 50Hz (good for servos)

# Define all servo channel assignments
servo_channels = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

# Create a dictionary to store servo objects with meaningful names
servo_dict = {
    "left_wing": None,   # channel 0
    "right_wing": None,  # channel 1
    "servo11": None,     # channel 2
    "servo12": None,     # channel 3
    "servo9": None,      # channel 4
    "servo1": None,      # channel 5
    "servo10": None,     # channel 6
    "servo2": None,      # channel 7
    "servo8": None,      # channel 8
    "servo7": None,      # channel 9
    "servo4": None,      # channel 10
    "servo3": None,      # channel 11
    "servo5": None,      # channel 12
    "servo6": None       # channel 13
}

# Initialize all servos
servo_dict["left_wing"] = servo.Servo(pca.channels[0])
servo_dict["right_wing"] = servo.Servo(pca.channels[1])
servo_dict["servo11"] = servo.Servo(pca.channels[2])
servo_dict["servo12"] = servo.Servo(pca.channels[3])
servo_dict["servo9"] = servo.Servo(pca.channels[4])
servo_dict["servo1"] = servo.Servo(pca.channels[5])
servo_dict["servo10"] = servo.Servo(pca.channels[6])
servo_dict["servo2"] = servo.Servo(pca.channels[7])
servo_dict["servo8"] = servo.Servo(pca.channels[8])
servo_dict["servo7"] = servo.Servo(pca.channels[9])
servo_dict["servo4"] = servo.Servo(pca.channels[10])
servo_dict["servo3"] = servo.Servo(pca.channels[11])
servo_dict["servo5"] = servo.Servo(pca.channels[12])
servo_dict["servo6"] = servo.Servo(pca.channels[13])

# Function to set angle for a specific servo by name
def set_servo_by_name(servo_name, angle):
    if servo_name in servo_dict and servo_dict[servo_name] is not None:
        if 0 <= angle <= 180:
            servo_dict[servo_name].angle = angle
            return True
    return False

# Function to move wing servos in opposite directions
def move_wings(angle):
    if 0 <= angle <= 180:
        servo_dict["left_wing"].angle = angle
        servo_dict["right_wing"].angle = 180 - angle
        return True
    return False

try:
    print("Testing I2C connection to PCA9685...")
    pca.frequency = 50
    print("PCA9685 found and initialized!")
    
    # Example: Move just the wings to 90 degrees (center position)
    print("Moving wings to center position")
    set_servo_by_name("left_wing", 90)
    set_servo_by_name("right_wing", 90)
    time.sleep(1)
    
#     # Example: Flap wings only
#     print("Flapping wings")
#     for angle in range(45, 180, 10):
#         move_wings(angle)
#         time.sleep(0.05)
#     
#     # Example: Move a single specific servo
#     print("Moving servo1 to different positions")
#     set_servo_by_name("servo1", 45)
#     time.sleep(1)
#     set_servo_by_name("servo1", 135)
#     time.sleep(1)
#     set_servo_by_name("servo1", 90)  # Back to center
    
    # Detach all servos (stop sending signal)
    set_servo_by_name("servo11", 0) # servo angle
    time.sleep(1)
    set_servo_by_name("servo9", 0) # servo angle
    time.sleep(1)
    set_servo_by_name("servo7", 0) # servo angle
    time.sleep(1)
    set_servo_by_name("servo5", 0) # servo angle
    time.sleep(1)
    set_servo_by_name("servo3", 0) # servo angle
    time.sleep(1)
    set_servo_by_name("servo1", 0) # servo angle
    time.sleep(1)
    
    for servo_name in servo_dict:
        if servo_dict[servo_name] is not None:
            servo_dict[servo_name].angle = None
            
except KeyboardInterrupt:
    print("Program stopped")
    for servo_name in servo_dict:
        if servo_dict[servo_name] is not None:
            servo_dict[servo_name].angle = None
except Exception as e:
    print(f"Error: {e}")
    print("Check your connections and make sure the PCA9685 is properly connected to GP20 (SDA) and GP21 (SCL).")
    try:
        for servo_name in servo_dict:
            if servo_dict[servo_name] is not None:
                servo_dict[servo_name].angle = None
    except:
        pass