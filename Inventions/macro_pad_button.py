import time
import board
import digitalio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS

# Set up buttons & LED in CircuitPython
button = digitalio.DigitalInOut(board.IO14)
button.switch_to_input(pull=digitalio.Pull.UP)

button2 = digitalio.DigitalInOut(board.IO12)
button2.switch_to_input(pull=digitalio.Pull.UP)

led = digitalio.DigitalInOut(board.IO2)
led.direction = digitalio.Direction.OUTPUT

# Set up USB Keyboard
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

while True:
    if not button.value:  # Button 1 pressed (False / 0)
        led.value = True
        kbd.send(Keycode.CONTROL, Keycode.T)
        time.sleep(0.2)
        layout.write("youtube.com\n")
        time.sleep(0.3)
        led.value = False

    elif not button2.value:  # Button 2 pressed
        led.value = True
        kbd.send(Keycode.CONTROL, Keycode.T)
        time.sleep(0.2)
        layout.write("docs.google.com\n")
        time.sleep(0.3)
        led.value = False
