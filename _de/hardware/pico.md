# Raspberry Pi Pico

![Raspberry Pi Pico 2](../assets/raspberry-pi-pico-2.png){ .pi-board }

Die **Pico**-Familie besteht aus Mikrocontroller-Platinen für Sensoren, LEDs sowie Steuer- und Messaufgaben. Programme laufen direkt auf der Platine. Zum Programmieren eignen sich MicroPython sowie das Raspberry Pi Pico SDK für C/C++.

| Familie | Modelle | Controller | RAM | Flash |
| --- | --- | --- | --- | --- |
| Pico | Pico, Pico H, Pico W, Pico WH | RP2040 | 264 kB | 2 MB |
| Pico 2 | Pico 2, Pico 2 W und beide mit Stiftleisten | RP2350 | 520 kB | 4 MB |

Die **W**-Modelle unterstützen WLAN und Bluetooth. Beim ursprünglichen Pico kennzeichnet **H** eine vorbestückte Stiftleiste. Beim Pico 2 steht dafür **with headers** im Produktnamen. Nutzen Sie das Pinout des genauen Modells. Die GPIO-Signale arbeiten mit 3,3 V.

## Erstes Programm mit MicroPython

1. Laden Sie die MicroPython-UF2-Datei für Ihr konkretes Pico-Modell herunter.
2. Halten Sie beim Anschließen per USB die **BOOTSEL**-Taste gedrückt. Die Platine erscheint als USB-Laufwerk.
3. Kopieren Sie die UF2-Datei auf das Laufwerk. Nach dem Neustart verbinden Sie sich in Thonny mit dem MicroPython-Interpreter der Platine.

## C/C++ und Debugging

Das Raspberry Pi Pico SDK verwendet CMake. Beim Erstellen wählen Sie das genaue Board, beispielsweise `pico`, `pico_w` oder `pico2`. Die erzeugte UF2-Datei lässt sich über BOOTSEL übertragen. Für Haltepunkte oder eine serielle Konsole eignet sich eine Raspberry Pi Debug Probe. Ein zweiter Pico kann mit passender Debug-Probe-Firmware ebenfalls als USB-zu-SWD- und UART-Adapter dienen. BOOTSEL befindet sich im ROM des Mikrocontrollers und bleibt für die Wiederherstellung verfügbar, wenn ein Programm im Flash nicht startet.

Ergänzt aus der älteren Raspberry-Pi-Entwicklerdokumentation zu Pico, Pico SDK und Picoprobe. [Offizielle Anleitung zum Pico SDK und Debugging](https://datasheets.raspberrypi.com/pico/getting-started-with-pico.pdf)

[Modelle, Pinouts und Datenblätter](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html) · [MicroPython für Raspberry Pi Pico](https://www.raspberrypi.com/documentation/microcontrollers/micropython.html)

Foto: [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/microcontrollers/pico-series/images/pico-2.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
