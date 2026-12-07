# Raspberry Pi 5 und neuere Modelle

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

Foto: [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/sbcs/images/rpi5.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
