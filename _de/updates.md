# Aktuelle Raspberry-Pi-Themen

## Betriebssystem und erster Start

- **Raspberry Pi Imager** wählt Modell, Betriebssystem und Zieldatenträger. Benutzerkonto, WLAN, Hostname und SSH lassen sich vor dem ersten Start konfigurieren. Prüfe vor dem Schreiben den Zieldatenträger. [Imager-Dokumentation](https://www.raspberrypi.com/documentation/computers/imager.html)
- **Raspberry Pi OS** verwendet in dieser Quellfassung Debian Trixie. Softwarepakete aktualisierst du mit APT. Prüfe bei einem Wechsel der Hauptversion die Hinweise zur Neuinstallation und sichere deine Daten. [Raspberry Pi OS](https://www.raspberrypi.com/documentation/computers/os.html)
- **Kamera-Software** verwendet `rpicam-apps` für Vorschau, Fotos und Video sowie Picamera2 für Python. Die älteren `raspistill`- und `raspivid`-Beispiele in dieser Ausgabe gehören zur historischen Kamerasoftware. [Kamera-Software](https://www.raspberrypi.com/documentation/accessories/camera-software.html)

## Computer und Zubehör

| Thema | Was du dort findest |
| --- | --- |
| [KI auf Raspberry Pi](ai/index.md) | AI HATs, Hailo-Treiber, Bildmodelle und lokale Sprachmodelle. |
| [Modelle](hardware/models.md) | Einordnung von Raspberry Pi 5, Zero, Tastaturcomputern und Compute Modules. |
| [RP1 und I/O-Controller](https://www.raspberrypi.com/documentation/computers/io-controllers.html) | Peripherie-Controller und zugehörige technische Dokumentation. |
| [M.2 HAT+](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html) und [SSD Kit](https://www.raspberrypi.com/documentation/accessories/ssd-kit.html) | Anschluss einer NVMe-SSD über den PCIe-Port des Raspberry Pi 5. |
| [Touch Display 2](https://www.raspberrypi.com/documentation/accessories/touch-display-2.html) und [Monitor](https://www.raspberrypi.com/documentation/accessories/monitor.html) | Anschluss und Konfiguration über DSI beziehungsweise HDMI. |
| [USB-Zubehör](https://www.raspberrypi.com/documentation/accessories/usb.html) und [SD-Karten](https://www.raspberrypi.com/documentation/accessories/sd-cards.html) | USB-3-Hub, Flash-Laufwerk und offizielle SD-Karten. |
| [Compute Module 5 Programming Jig](https://www.raspberrypi.com/documentation/accessories/cm5-programming-jig.html) und [Smart Display Module](https://www.raspberrypi.com/documentation/accessories/smart-display-module.html) | Provisionierung von CM5 und Integration in kompatible Digital-Signage-Systeme. |
| [Pico](hardware/pico.md), [Funkmodule](https://www.raspberrypi.com/documentation/microcontrollers/radio-modules.html) und [Debug Probe](https://www.raspberrypi.com/documentation/microcontrollers/debug-probe.html) | Mikrocontroller, Funkzubehör und Fehlersuche über SWD und UART. |

## Dienste und Betrieb

- **[Raspberry Pi Connect](remote-access/connect.md)** bietet Fernzugriff im Browser. Je nach Gerät und Sitzung sind Remote-Shell und Bildschirmfreigabe verfügbar. Für Teams gibt es gemeinsam verwaltete Geräte in Connect for Organisations. [Connect](https://www.raspberrypi.com/documentation/services/connect.html) · [Connect for Organisations](https://www.raspberrypi.com/documentation/services/connect-for-organisations.html)
- **Raspberry Pi ID** verwaltet die Anmeldung für Dienste wie Connect und Bookshelf. Bookshelf bietet Veröffentlichungen von Raspberry Pi Press. [Raspberry Pi ID](https://www.raspberrypi.com/documentation/services/id.html) · [Bookshelf](https://www.raspberrypi.com/documentation/services/bookshelf.html)
- **Systemsicherheit** umfasst die Boot-Vertrauenskette, verifizierten Start, Datenträgerverschlüsselung und betrieblichen Schutz. Prüfe vor einer Provisionierung die Fähigkeiten des konkreten Modells und den Ablauf für Wiederherstellung und Schlüsselverwaltung. [Sicherheitsübersicht](https://www.raspberrypi.com/documentation/security/security.html) · [Secure Boot Provisioner](https://www.raspberrypi.com/documentation/security/secure-boot-provisioner.html)
- **Netzwerkstart** verwendet DHCP zur Konfiguration, TFTP für die Bootdateien und im offiziellen Beispiel NFS für das Root-Dateisystem. Die separate IPv6-Anleitung für Pi 4 und CM4 beschreibt ein experimentelles Verfahren. [Netzwerkstart](https://www.raspberrypi.com/documentation/computers/remote-access.html#network-boot-your-raspberry-pi)

## Ältere Anleitungen aus dem Entwicklungsstand

Die älteren Themen sind unter anderem in [Build HAT](hardware/build-hat.md), [Pico](hardware/pico.md), [Kamera](hardware/camera/README.md), [Linux](linux/usage/README.md), [WLAN-Konfiguration](configuration/wireless/README.md) und [SSH](remote-access/ssh/README.md) abgedeckt. Bei Befehlen für eine ältere Betriebssystemversion ist der Versionshinweis auf der jeweiligen Seite maßgeblich.

*Zusammenfassung und deutsche Bearbeitung der [Raspberry-Pi-Dokumentation](https://www.raspberrypi.com/documentation/), [CC BY-SA 4.0](LICENCE.md).*
