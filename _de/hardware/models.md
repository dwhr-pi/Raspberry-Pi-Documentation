# Raspberry Pi 1 bis 5, Zero und Tastaturcomputer

![Raspberry Pi 5 mit USB-, Ethernet- und GPIO-Anschlüssen](../assets/raspberry-pi-5.jpg){ .pi-board }

| Modell | Ausstattung | Typischer Einsatz |
| --- | --- | --- |
| Raspberry Pi 5 | BCM2712 mit vier Cortex-A76-Kernen bei 2,4 GHz, 1 bis 16 GB RAM, 40-poliger GPIO | Einplatinencomputer für Desktop, Elektronik und lokale Dienste |
| Raspberry Pi 500 | Hardware der Pi-5-Generation mit 8 GB RAM im Tastaturgehäuse | Kompakter Arbeitsplatz |
| Raspberry Pi 500+ | 16 GB RAM, mechanische Tastatur und vorinstallierte 256-GB-SSD | Arbeitsplatz mit internem SSD-Speicher |
| Compute Module 5 | BCM2712, 2 bis 16 GB RAM, optionales eMMC | Integration auf einer passenden Trägerplatine |

## Raspberry Pi 5 einrichten

1. Schreiben Sie Raspberry Pi OS mit [Raspberry Pi Imager](https://www.raspberrypi.com/software/) auf eine microSD-Karte. Wählen Sie als Gerät **Raspberry Pi 5**. Für aktuelle Installationen ist Raspberry Pi OS auf Basis von Debian 13 (Trixie) verfügbar.
2. Schließen Sie bei Bedarf einen Bildschirm über Micro-HDMI an. Für den Pi 5 empfiehlt Raspberry Pi ein USB-C-Netzteil mit 27 W. Ein aktiver Kühler hilft bei längerer hoher Last.
3. Für eine NVMe-SSD benötigen Sie einen passenden PCIe-Adapter, etwa das Raspberry Pi M.2 HAT+. Prüfen Sie beim Wechsel von einem früheren Modell auch die Kamera- und Displaykabel. Der Pi 5 besitzt zwei kombinierte MIPI-Anschlüsse.

Für eine unbeaufsichtigte Einrichtung können Sie WLAN, Benutzername und SSH bereits im Imager konfigurieren. Sichern Sie beim Wechsel auf eine neue Hauptversion zuerst Ihre Daten und verwenden Sie ein neues Betriebssystem-Image.

[Offizielle Einplatinencomputer-Dokumentation](https://www.raspberrypi.com/documentation/computers/sbcs.html) · [Tastaturcomputer](https://www.raspberrypi.com/documentation/computers/keyboard-computers.html) · [Compute Module](https://www.raspberrypi.com/documentation/computers/compute-module.html) · [Erste Schritte](https://www.raspberrypi.com/documentation/computers/getting-started.html)

## Raspberry Pi 4 und 400

![Raspberry Pi 4 Model B](../assets/raspberry-pi-4.jpg){ .pi-board }

Der **Raspberry Pi 4 Model B** verwendet den BCM2711 mit vier Cortex-A72-Kernen. Er hat zwei Micro-HDMI-Ausgänge, Gigabit-Ethernet, USB 3.0 und einen USB-C-Stromanschluss. Der **Raspberry Pi 400** verwendet dieselbe Prozessorfamilie mit 4 GB RAM in einem Tastaturgehäuse. Er besitzt einen 40-poligen GPIO-Anschluss. Für Zubehör sind die Anschlüsse des jeweiligen Modells maßgeblich.

- [Pi-4-Bootloader und EEPROM](raspberrypi/booteeprom.md)
- [Pi-4-Startdiagnose](raspberrypi/boot_diagnostics.md)
- [Schaltpläne](raspberrypi/schematics/README.md) und [mechanische Zeichnungen](raspberrypi/mechanical/README.md)
- [Offizielle Beschreibung des Raspberry Pi 400](https://www.raspberrypi.com/documentation/computers/keyboard-computers.html#rpi400)

## Raspberry Pi 3, 2 und 1

| Familie | Modelle | Merkmale |
| --- | --- | --- |
| Raspberry Pi 3 | Model B, Model B+, Model A+ | Vier Cortex-A53-Kerne, integriertes WLAN und Bluetooth. Das kompakte 3A+ hat einen USB-Anschluss und keinen Ethernet-Anschluss. |
| Raspberry Pi 2 | Model B | Vier CPU-Kerne und 1 GB RAM. Frühe Revisionen nutzen BCM2836, spätere BCM2837. WLAN und Bluetooth benötigen externes Zubehör. |
| Raspberry Pi 1 | Model A, Model B, Model A+, Model B+ | BCM2835 mit einem ARM11-Kern. Frühe A/B-Platinen haben einen 26-poligen GPIO-Anschluss und einen SD-Kartensteckplatz. A+/B+ haben 40 GPIO-Pins und microSD. |

Der [Hardware-Index](raspberrypi/README.md) enthält die Unterlagen zu BCM2835, BCM2836, BCM2837 sowie zu GPIO und Stromversorgung. Prüfen Sie beim Einsatz älterer Platinen das genaue Modell und seine Revision.

## Raspberry Pi Zero

Der ursprüngliche **Zero** und der **Zero W** verwenden BCM2835. Zero W ergänzt WLAN und Bluetooth. **Zero WH** hat zusätzlich eine vorbestückte Stiftleiste. **Zero 2 W** verwendet den RP3A0 mit vier Cortex-A53-Kernen und 512 MB RAM. Bei diesen kompakten Platinen sind insbesondere Mini-HDMI und die Micro-USB-Anschlüsse bei der Auswahl der Kabel zu berücksichtigen.

Für Mikrocontroller-Projekte siehe [Raspberry Pi Pico](pico.md), für die Integration auf Trägerplatinen [Compute Module](computemodule/README.md).

Foto: [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/sbcs/images/rpi5.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
