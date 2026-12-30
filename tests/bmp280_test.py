from machine import Pin, SoftI2C
import time
import bmp280

i2c = SoftI2C(scl=Pin(4), sda=Pin(5), freq=100_000) # occupies pin 4 & 5, because gps takes 1 & 2
# print("I2C devices:", i2c.scan())

# use the address shown by i2c.scan()
bmp = bmp280.BMP280(i2c, addr=0x77)

# data units
SEA_LEVEL_HPA = 1013.25
print("Raw library pressure:", bmp.pressure)

while True:
    pressure_hpa = bmp.pressure / 100
    elevation_m = 44330 * (1 - (pressure_hpa / SEA_LEVEL_HPA) ** 0.1903)
    print("Temperature:", bmp.temperature, "°C")
    print("Sensor Pressure:", pressure_hpa, "hPa")
    print("Altitude:", elevation_m, "m\n")
    time.sleep(1)
