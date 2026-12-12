# Raspberry Pi Build HAT

Das Build HAT verbindet den Raspberry Pi über den 40-poligen GPIO-Anschluss mit bis zu vier kompatiblen LEGO-Technic-Motoren oder -Sensoren. Schalte den Pi vor der Montage aus. Prüfe die Ausrichtung der Platine und aktiviere die serielle Schnittstelle gemäß der offiziellen Einrichtungsanleitung.

## Python-Bibliothek installieren

~~~sh
sudo apt install python3-build-hat
~~~

## Motor testen

Schließe einen kompatiblen Motor an Port A an und versorge das Build HAT mit einem geeigneten externen Netzteil. Beim ersten Programmstart nach dem Booten kann das Laden der Firmware einige Sekunden dauern. Der Motor läuft hier fünf Sekunden. Ein negatives Tempo kehrt die Drehrichtung um.

~~~python
from buildhat import Motor

motor = Motor("A")
motor.run_for_seconds(5, speed=50)
~~~

## Farb- und Kraftsensor testen

Verbinde den Farbsensor mit Port B und den Kraftsensor mit Port C. Halte einen farbigen Gegenstand vor den Farbsensor und drücke auf den Kraftsensor. Beim Loslassen erlischt das Licht des Farbsensors.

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

Die offizielle Anleitung enthält auch .NET-Beispiele, eine Liste kompatibler Geräte und Angaben zur Stromversorgung. [Build HAT einrichten](https://www.raspberrypi.com/documentation/accessories/build-hat.html) · [Python-Bibliothek](https://buildhat.readthedocs.io/)

*Bearbeitete deutsche Fassung der Raspberry-Pi-Dokumentation, [CC BY-SA 4.0](../LICENCE.md).*
