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
servo_channels = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

# Create a dictionary to store servo objects with meaningful names - initialized directly
servo_dict = {
    "left_wing": servo.Servo(pca.channels[0]),   # channel 0
    "right_wing": servo.Servo(pca.channels[1]),  # channel 1
    "servo11": servo.Servo(pca.channels[2]),     # channel 2
    "servo12": servo.Servo(pca.channels[3]),     # channel 3
    "servo9": servo.Servo(pca.channels[4]),      # channel 4
    "servo1": servo.Servo(pca.channels[5]),      # channel 5
    "servo10": servo.Servo(pca.channels[6]),     # channel 6
    "servo2": servo.Servo(pca.channels[7]),      # channel 7
    "servo8": servo.Servo(pca.channels[8]),      # channel 8
    "servo7": servo.Servo(pca.channels[9]),      # channel 9
    "servo4": servo.Servo(pca.channels[10]),     # channel 10
    "servo3": servo.Servo(pca.channels[11]),     # channel 11
    "servo5": servo.Servo(pca.channels[12]),     # channel 12
    "servo6": servo.Servo(pca.channels[13]),      # channel 13
    "head": servo.Servo(pca.channels[14])      # channel 14
}

# Function to set angle for a specific servo by name
def set_servo_by_name(servo_name, angle):
    if servo_name in servo_dict and servo_dict[servo_name] is not None:
        if 0 <= angle <= 180:
            servo_dict[servo_name].angle = angle
            return True
    return False

# Function to move two servos at the same time
def left_body_servos(servo_name1, angle1, servo_name2, angle2, servo_name3, angle3):
    
    if servo_name1 in servo_dict and servo_dict[servo_name1] is not None:
        if 0 <= angle1 <= 180:
            servo_dict[servo_name1].angle = angle1
            
    if servo_name2 in servo_dict and servo_dict[servo_name2] is not None:
        if 0 <= angle2 <= 180:
            servo_dict[servo_name2].angle = angle2
            
    if servo_name3 in servo_dict and servo_dict[servo_name3] is not None:
        if 0 <= angle3 <= 180:
            servo_dict[servo_name3].angle = angle3
            

def left_joint_servos(servo_name1, angle1, servo_name2, angle2, servo_name3, angle3):
    
    if servo_name1 in servo_dict and servo_dict[servo_name1] is not None:
        if 0 <= angle1 <= 180:
            servo_dict[servo_name1].angle = angle1
            
    if servo_name2 in servo_dict and servo_dict[servo_name2] is not None:
        if 0 <= angle2 <= 180:
            servo_dict[servo_name2].angle = angle2
            
    if servo_name3 in servo_dict and servo_dict[servo_name3] is not None:
        if 0 <= angle3 <= 180:
            servo_dict[servo_name3].angle = angle3

            
            
def right_body_servos(servo_name1, angle1, servo_name2, angle2, servo_name3, angle3):
    
    if servo_name1 in servo_dict and servo_dict[servo_name1] is not None:
        if 0 <= angle1 <= 180:
            servo_dict[servo_name1].angle = angle1
            
    if servo_name2 in servo_dict and servo_dict[servo_name2] is not None:
        if 0 <= angle2 <= 180:
            servo_dict[servo_name2].angle = angle2
            
    if servo_name3 in servo_dict and servo_dict[servo_name3] is not None:
        if 0 <= angle3 <= 180:
            servo_dict[servo_name3].angle = angle3

            
def right_joint_servos(servo_name1, angle1, servo_name2, angle2, servo_name3, angle3):
    
    if servo_name1 in servo_dict and servo_dict[servo_name1] is not None:
        if 0 <= angle1 <= 180:
            servo_dict[servo_name1].angle = angle1
            
    if servo_name2 in servo_dict and servo_dict[servo_name2] is not None:
        if 0 <= angle2 <= 180:
            servo_dict[servo_name2].angle = angle2
            
    if servo_name3 in servo_dict and servo_dict[servo_name3] is not None:
        if 0 <= angle3 <= 180:
            servo_dict[servo_name3].angle = angle3
            
# Function to move wing servos in opposite directions
def move_wings(angle):
    if 0 <= angle <= 180:
        servo_dict["left_wing"].angle = angle
        servo_dict["right_wing"].angle = 180 - angle
        return True
    return False

# try:
#     print("Testing I2C connection to PCA9685...")
#     pca.frequency = 50
#     print("PCA9685 found and initialized!")
#     
#     # Example: Move just the wings to 90 degrees (center position)
#     print("Moving wings to center position")
#     set_servo_by_name("left_wing", 90)
#     set_servo_by_name("right_wing", 90)
#     time.sleep(1)
#     
# #     # Example: Flap wings only
# #     print("Flapping wings")
# #     for angle in range(45, 180, 10):
# #         move_wings(angle)
# #         time.sleep(0.05)
# #     
# #     # Example: Move a single specific servo
# #     print("Moving servo1 to different positions")
# #     set_servo_by_name("servo1", 45)
# #     time.sleep(1)
# #     set_servo_by_name("servo1", 135)
# #     time.sleep(1)
# #     set_servo_by_name("servo1", 90)  # Back to center
#     
#     # Detach all servos (stop sending signal)
#     left_servos("head", 10, "servo5", 10, "servo9", 170)
#     time.sleep(1)
#     right_servos("head", 10, "servo5", 10, "servo9", 170)
#     time.sleep(1)
  
  
def move_forward():
    left_body_servos("servo1", 170, "servo5", 10, "servo9", 170)
    time.step(0.5)
    right_joint_servos("servo4", 170, "servo8", 10, "servo12", 170)
    time.step(0.5)
    left_body_servos("servo1", 10, "servo5", 170, "servo9", 10)
    time.step(0.5)
    right_joint_servos("servo1", 170, "servo5", 10, "servo9", 170)
    time.step(0.5)
    
    right_body_servos("servo3", 170, "servo7", 10, "servo11", 170)
    time.step(0.5)
    left_joint_servos("servo2", 170, "servo6", 10, "servo10", 170)
    time.step(0.5)
    right_body_servos("servo3", 10, "servo7", 170, "servo11", 10)
    time.step(0.5)
    left_joint_servos("servo2", 170, "servo6", 10, "servo10", 170)
    time.step(0.5)    
    
    
# except KeyboardInterrupt:
#     print("Program stopped")
#     for servo_name in servo_dict:
#         if servo_dict[servo_name] is not None:
#             servo_dict[servo_name].angle = None
# except Exception as e:
#     print(f"Error: {e}")
#     print("Check your connections and make sure the PCA9685 is properly connected to GP20 (SDA) and GP21 (SCL).")
#     try:
#         for servo_name in servo_dict:
#             if servo_dict[servo_name] is not None:
#                 servo_dict[servo_name].angle = None
#     except:
#         pass