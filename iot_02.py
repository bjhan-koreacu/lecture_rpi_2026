from flask import Flask
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)
GPIO.setup(21, GPIO.OUT)
GPIO.output(21, GPIO.LOW)

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1>LED Control</h1>
    <a href="/on">LED ON</a><br>
    <a href="/off">LED OFF</a>
    """

@app.route("/on")
def led_on():
    GPIO.output(21, GPIO.HIGH)
    return index()

@app.route("/off")
def led_off():
    GPIO.output(21, GPIO.LOW)
    return index()

app.run(host="0.0.0.0", port=5000)