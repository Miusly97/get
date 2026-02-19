import RPi.GPIO as GPIO
import time 
GPIO.setmode(GPIO.BCM)
LEDS = [16, 5, 25, 17, 27, 23, 22,24]
GPIO.setup(LEDS, GPIO.OUT )
GPIO.output(LEDS, 0)
light_time=0.2

while True:
    for led in LEDS:
        GPIO.output(led, 1)
        time.sleep(light_time)
        GPIO.output(led, 0)
    for led in reversed(LEDS):
        GPIO.output(led, 1)
        time.sleep(light_time)
        GPIO.output(led, 0)
