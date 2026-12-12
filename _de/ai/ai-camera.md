# Raspberry Pi AI Camera

Die Raspberry Pi AI Camera nutzt einen Sony IMX500 mit 12,3 Megapixeln. Der Sensor führt die Inferenz aus und liefert die Ergebnisse an den Pi zur Nachbearbeitung. Die folgenden Beispiele beziehen sich auf Raspberry Pi 4 Model B und Raspberry Pi 5 mit aktualisiertem Raspberry Pi OS.

![Raspberry Pi AI Camera](../assets/ai/ai-camera.jpg)

## Einrichten

Trenne den Pi vom Strom und schließe die Kamera mit dem passenden Flachbandkabel an. Raspberry Pi 5 benötigt am Board den schmalen 22-poligen Anschluss. Installiere nach dem Start die IMX500-Firmware und die Kameraanwendungen.

~~~sh
sudo apt update
sudo apt install imx500-all rpicam-apps
sudo reboot
~~~

Beim ersten Start kann das Laden der Firmware und des Modells einige Minuten dauern. Die vorbereiteten Modelle liegen unter `/usr/share/imx500-models/`.

## Objekte und Körperhaltungen erkennen

MobileNet SSD markiert erkannte Objekte. PoseNet liefert Gelenkpunkte, die der Pi als Linien in die Vorschau einzeichnet. Führe die Beispiele einzeln aus und beende sie jeweils mit `Ctrl+C`.

~~~sh
rpicam-hello -t 0s --post-process-file /usr/share/rpi-camera-assets/imx500_mobilenet_ssd.json --viewfinder-width 1920 --viewfinder-height 1080 --framerate 30
rpicam-hello -t 0s --post-process-file /usr/share/rpi-camera-assets/imx500_posenet.json --viewfinder-width 1920 --viewfinder-height 1080 --framerate 30
~~~

Für Python bietet Picamera2 einen IMX500-Helfer zum Auslesen der Ein- und Ausgabetensoren. Eigene Netze müssen für den IMX500 konvertiert und gepackt werden. Die offizielle Anleitung enthält Details zu beiden Verfahren.

*Bearbeitete deutsche Fassung von [Raspberry Pi AI Camera](https://www.raspberrypi.com/documentation/accessories/ai-camera.html), [CC BY-SA 4.0](../LICENCE.md).*
