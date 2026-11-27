import RPi.GPIO as GPIO
from RPi_I2C_LCD_driver import RPi_I2C_driver
import time

dutyMin = 5
dutyMax = 10
angle = 0
led = GPIO.HIGH

lcd = None
pwm = None


def setup():
    global lcd, pwm

    GPIO.setmode(GPIO.BCM)

    GPIO.setup(23, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    GPIO.add_event_detect(23, GPIO.FALLING,
                          callback=buttonLEDCallback,
                          bouncetime=500)

    GPIO.setup(24, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    GPIO.add_event_detect(24, GPIO.FALLING,
                          callback=buttonMotorCallback,
                          bouncetime=500)

    GPIO.setup(21, GPIO.OUT)

    lcd = RPi_I2C_driver.lcd(0x27)
    lcd.clear()

    GPIO.setup(18, GPIO.OUT)
    pwm = GPIO.PWM(18, 50)
    pwm.start(dutyMin)


def buttonLEDCallback(channel):
    global led

    if led == GPIO.HIGH:
        led = GPIO.LOW
    else:
        led = GPIO.HIGH


def buttonMotorCallback(channel):
    global angle

    angle += 30

    if angle > 180:
        angle = 0


def motorControl():
    pwm.ChangeDutyCycle(
        angle / 180 * (dutyMax - dutyMin) + dutyMin)


def ledControl():
    GPIO.output(21, led)


def lcdControl():
    lcd.setCursor(0, 0)

    if led == GPIO.HIGH:
        lcd.print("LED: ON ")
    else:
        lcd.print("LED: OFF")

    lcd.setCursor(0, 1)
    lcd.print("Angle: %3d" % angle)


setup()

while True:
    motorControl()
    ledControl()
    lcdControl()

    time.sleep(0.5)