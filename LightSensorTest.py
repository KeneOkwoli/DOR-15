import time
import board
import busio
import bh1750

# Initialize I2C bus
i2c = busio.I2C(board.GP17, board.GP16) #SCL 17, SDA 16

# Initialize the BH1750 sensor
light_sensor = bh1750.BH1750(i2c)

# Infinite loop to read light intensity
while True:
    light = light_sensor.lux  # Get the light level
    print("Light intensity:", light)
    time.sleep(1)  # Add a delay to prevent overwhelming the output

