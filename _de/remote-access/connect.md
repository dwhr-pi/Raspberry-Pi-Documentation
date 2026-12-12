# Raspberry Pi Connect

Mit Raspberry Pi Connect öffnest du eine Shell oder die grafische Sitzung deines Raspberry Pi aus einem Browser. Du brauchst ein Raspberry-Pi-ID-Konto und einen Pi mit Raspberry Pi OS Bookworm oder neuer.

## Client auswählen

| Paket | Zugriff |
| --- | --- |
| `rpi-connect` | Remote-Shell und Bildschirmfreigabe in einer Wayland-Sitzung |
| `rpi-connect-lite` | Remote-Shell, auch unter Raspberry Pi OS Lite |

Falls der passende Client fehlt, installiere ihn mit APT. Nutze für einen Pi mit grafischer Oberfläche das folgende Paket und für einen Pi ohne Desktop stattdessen `rpi-connect-lite`.

~~~sh
sudo apt update
sudo apt install rpi-connect
~~~

## Konto verknüpfen und zugreifen

1. Führe in deinem normalen Benutzerkonto `rpi-connect on` und dann `rpi-connect signin` aus.
2. Öffne die angezeigte Adresse und verknüpfe den Pi mit deiner Raspberry Pi ID. Prüfe den Zustand des Clients bei Bedarf mit `rpi-connect status`.
3. Melde dich bei [Raspberry Pi Connect](https://connect.raspberrypi.com/) an und wähle dein Gerät. Öffne eine Remote-Shell oder, bei aktiver Wayland-Sitzung, die Bildschirmfreigabe.

Für den Shell-Zugriff nach einem Neustart ohne lokale Anmeldung beschreibt die offizielle Anleitung, wie der Benutzerdienst beim Booten gestartet wird. Dort findest du auch Schritte zur Fehlersuche und zur Geräteverwaltung. [Offizielle Connect-Dokumentation](https://www.raspberrypi.com/documentation/services/connect.html)

*Bearbeitete deutsche Fassung der Raspberry-Pi-Dokumentation, [CC BY-SA 4.0](../LICENCE.md).*
