# Raspberry Pi Build HAT

Build HAT connects a Raspberry Pi to up to four compatible LEGO Technic motors or sensors through the 40-pin GPIO header. Shut down the Pi before fitting the board. Check its orientation and enable the serial interface as described in the official setup guide.

## Install the Python library

~~~sh
sudo apt install python3-build-hat
~~~

## Test a motor

Connect a compatible motor to port A and power the Build HAT with a suitable external supply. The firmware can take a few seconds to load on the first run after booting. This example runs the motor for five seconds. A negative speed reverses the direction.

~~~python
from buildhat import Motor

motor = Motor("A")
motor.run_for_seconds(5, speed=50)
~~~

## Test a colour and force sensor

Connect the colour sensor to port B and the force sensor to port C. Hold a coloured object in front of the colour sensor and press the force sensor. Releasing it switches off the colour sensor's light.

~~~python
from signal import pause

from buildhat import ColorSensor, ForceSensor

colour_sensor = ColorSensor("B")
button = ForceSensor("C")


def handle_pressed(force):
    colour_sensor.on()
    print(colour_sensor.get_color())


def handle_released(force):
    colour_sensor.off()


button.when_pressed = handle_pressed
button.when_released = handle_released
pause()
~~~

The official guide also includes .NET examples, a compatibility list, and power requirements. [Build HAT setup](https://www.raspberrypi.com/documentation/accessories/build-hat.html) · [Python library](https://buildhat.readthedocs.io/)

*Adapted from the Raspberry Pi documentation, [CC BY-SA 4.0](../LICENCE.md).*
