import RPi.GPIO as GPIO
from RPi_I2C_LCD_driver import RPi_I2C_driver
from flask import Flask

dutyMin = 5
dutyMax = 10
angle = 0
led = GPIO.HIGH

lcd = None
pwm = None

app = Flask(__name__)


def setup():
    global lcd, pwm

    GPIO.setmode(GPIO.BCM)

    GPIO.setup(21, GPIO.OUT)

    lcd = RPi_I2C_driver.lcd(0x27)
    lcd.clear()

    GPIO.setup(18, GPIO.OUT)
    pwm = GPIO.PWM(18, 50)
    pwm.start(dutyMin)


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


@app.route("/")
def index():
    return """
    <h1>Raspberry Pi Control</h1>

    <a href="/on">LED ON</a><br>
    <a href="/off">LED OFF</a><br>
    <a href="/rotate">Motor Rotate</a><br>
    """


@app.route("/on")
def led_on():
    global led

    led = GPIO.HIGH

    ledControl()
    lcdControl()

    return index()


@app.route("/off")
def led_off():
    global led

    led = GPIO.LOW

    ledControl()
    lcdControl()

    return index()


@app.route("/rotate")
def motor_rotate():
    global angle

    angle += 30

    if angle > 180:
        angle = 0

    motorControl()
    lcdControl()

    return index()


setup()

motorControl()
ledControl()
lcdControl()

app.run(host="0.0.0.0", port=5000, threaded=False)