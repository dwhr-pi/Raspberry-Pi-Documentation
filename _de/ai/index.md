# KI auf dem Raspberry Pi

Der Raspberry Pi 5 kann neuronale Netze mit einem Hailo-Beschleuniger am PCIe-Anschluss ausführen. Für Objekterkennung, Segmentierung und Posenschätzung stehen mehrere Varianten zur Wahl. Das AI HAT+ 2 unterstützt zusätzlich generative Modelle. Die [Raspberry Pi AI Camera](ai-camera.md) führt ihre Bildmodelle direkt auf dem Sony-IMX500-Sensor aus und braucht dazu kein Hailo-Modul.

## Beschleuniger auswählen

| Zubehör | Beschleuniger | Leistung | Modelle |
| --- | --- | --- | --- |
| AI Kit | Hailo-8L auf M.2 HAT+ | 13 TOPS (INT8) | Bildverarbeitung |
| AI HAT+ | Hailo-8L oder Hailo-8 | 13 oder 26 TOPS (INT8) | Bildverarbeitung |
| AI HAT+ 2 | Hailo-10H mit 8 GB eigenem RAM | 40 TOPS (INT4) | Bildverarbeitung, Sprachmodelle und multimodale Modelle |

Die TOPS-Werte beziehen sich auf die angegebene Rechengenauigkeit. Das AI Kit wird nicht mehr produziert.

![Raspberry Pi AI HAT+ 2](../assets/ai/ai-hat-plus-2-hero.jpg)

## Montage

Verwende einen **Raspberry Pi 5 mit Raspberry Pi OS (64 Bit, Trixie)**. Wenn du Bildmodelle einsetzen willst, schließe bei getrenntem Netzteil zuerst eine unterstützte Kamera an, etwa Camera Module 3.

1. Montiere bei Bedarf den Active Cooler. Entferne die Schutzfolie der Wärmeleitpads, setze die Stifte in die vorgesehenen Löcher und verbinde das Lüfterkabel.
2. Beim AI HAT+ 2 empfiehlt sich zusätzlich der mitgelieferte Kühlkörper. Setze ihn vor der HAT-Montage mit den schwarzen Haltestiften in die diagonal gegenüberliegenden Löcher.
3. Befestige die vier Abstandshalter mit den langen Schrauben und stecke die GPIO-Verlängerung vollständig auf.
4. Verbinde das PCIe-Flachbandkabel mit dem Pi. Die Metallkontakte zeigen auf der Pi-Seite zu den USB-Anschlüssen. Schließe die Verriegelung gleichmäßig.
5. Befestige das HAT mit den kurzen Schrauben, stecke das freie Kabelende dort ein und verriegle den Anschluss.

Die [offizielle Montageanleitung für die AI HATs](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html#ai-hat-plus-installation) enthält Abbildungen. Beim [AI Kit](https://www.raspberrypi.com/documentation/accessories/ai-kit.html) besteht die Erweiterung aus einem M.2 HAT+ mit vormontiertem Hailo-Modul.

## System und Treiber einrichten

Aktualisiere Raspberry Pi OS und die EEPROM-Firmware und starte neu.

~~~sh
sudo apt update
sudo apt full-upgrade
sudo rpi-eeprom-update -a
sudo reboot
~~~

Beim **AI Kit** empfiehlt Raspberry Pi PCIe Gen 3. Wähle in `sudo raspi-config` **Advanced Options → PCIe Speed → Yes** oder setze in `/boot/firmware/config.txt` den Eintrag `dtparam=pciex1_gen=3`. Starte den Pi anschließend neu. Die beiden AI HATs übernehmen diese Einstellung automatisch.

Installiere das Paket für deine Hardware. Beide Hailo-Pakete können nicht gleichzeitig installiert sein.

| Zubehör | Befehl |
| --- | --- |
| AI Kit oder AI HAT+ | `sudo apt install dkms hailo-all` |
| AI HAT+ 2 | `sudo apt install dkms hailo-h10-all` |

Starte danach neu und prüfe mit `hailortcli fw-control identify`, ob HailoRT die erwartete Gerätearchitektur erkennt.

## Bildmodelle ausführen

Installiere `rpicam-apps` und teste die Kamera mit `rpicam-hello`.

~~~sh
sudo apt install rpicam-apps
rpicam-hello
~~~

Die JSON-Datei legt das Modell für die Nachbearbeitung fest. Mit `Ctrl+C` beendest du die Vorschau.

~~~sh
rpicam-hello -t 0 --post-process-file /usr/share/rpi-camera-assets/hailo_yolov8_inference.json
rpicam-hello -t 0 --post-process-file /usr/share/rpi-camera-assets/hailo_yolov5_segmentation.json --framerate 20
rpicam-hello -t 0 --post-process-file /usr/share/rpi-camera-assets/hailo_yolov8_pose.json
~~~

Für weitere YOLO-Modelle und Hinweise zu älteren HailoRT-Paketversionen siehe die [offizielle Softwareanleitung](https://www.raspberrypi.com/documentation/computers/ai.html).

## Lokale Sprachmodelle auf dem AI HAT+ 2

Installiere das zur HailoRT-Version passende ARM64-Paket aus dem Hailo Model Zoo GenAI. Die [offizielle Anleitung](https://www.raspberrypi.com/documentation/computers/ai.html#LLMs) verlinkt das Paket und beschreibt auch die optionale Einrichtung von Docker und Open WebUI.

Starte `hailo-ollama`. Liste die Modelle in einem zweiten Terminal auf und ersetze `MODEL:TAG` durch einen angezeigten Modellnamen.

~~~sh
curl --silent http://localhost:8000/hailo/v1/list
curl --silent http://localhost:8000/api/pull \
  -H 'Content-Type: application/json' \
  -d '{"model":"MODEL:TAG","stream":true}'
curl --silent http://localhost:8000/api/chat \
  -H 'Content-Type: application/json' \
  -d '{"model":"MODEL:TAG","messages":[{"role":"user","content":"Was ist ein Raspberry Pi?"}]}'
~~~

Für Vision-Language-Modelle und weitere Beispiele siehe [Hailo Apps](https://github.com/hailo-ai/hailo-apps).

*Deutsche, für diese Ausgabe bearbeitete Fassung der offiziellen Raspberry-Pi-Dokumentation zu [KI-Software](https://www.raspberrypi.com/documentation/computers/ai.html) und [AI HATs](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html), [CC BY-SA 4.0](../LICENCE.md).*
