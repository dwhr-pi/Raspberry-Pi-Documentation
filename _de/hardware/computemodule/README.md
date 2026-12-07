# Compute Module

Ein **Compute Module** ist ein eingebettetes Raspberry-Pi-Modul für eine passende Trägerplatine. Die Trägerplatine führt die Schnittstellen heraus und stellt die Stromversorgung bereit.

| Generation | Modelle und Bauform |
| --- | --- |
| Compute Module 1 | BCM2835, Modul im SO-DIMM-Format |
| Compute Module 3 und 3+ | BCM2837-Familie, SO-DIMM-Format; je nach Variante mit eMMC oder ohne integrierten Speicher (Lite) |
| Compute Module 4 und 4S | BCM2711; CM4 verwendet zwei 100-polige Steckverbinder, CM4S das SO-DIMM-Format |
| Compute Module 5 | BCM2712, zwei 100-polige Steckverbinder, Varianten mit oder ohne eMMC |

Die mechanische Bauform allein belegt keine elektrische Kompatibilität. Vergleichen Sie vor dem Einbau das Pinout und die Stromversorgungsanforderungen im [offiziellen Compute Module-Handbuch](https://www.raspberrypi.com/documentation/computers/compute-module.html).

- [Datenblatt](datasheet.md)
    - Datenblatt für die Compute Module und zugehörige Boards
- [Schaltpläne](schematics.md)
    - Schemata für die Compute Module und zugehörige Boards
- [CMIO- und CMCDA-Designdateien](designfiles.md)
    - Designdaten für Compute Module IO und Kamera-/Display-Adapterplatinen
- [Hardware-Designhandbuch für das Compute Module](cm-designguide.md)
    - Hinweise zum Entwerfen mit dem Compute Module
- [Flashen des Compute Module eMMC](cm-emmc-flashing.md)
    - So schreiben Sie den eMMC-Flash auf das Compute Module mit einem Compute Module-IO-Board
- [Leitfaden zum Anbringen und Aktivieren von Peripheriegeräten des Compute Module](cm-peri-sw-guide.md)
    - Anleitung zum Verdrahten und Aktivieren von Peripheriegeräten mithilfe des Gerätebaums
- [Anbringen einer Raspberry Pi-Kamera](cmio-camera.md)
    - So schließen Sie eine Raspberry Pi-Kamera an das Compute Module IO Board an
- [Anbringen des offiziellen 7-Zoll-Displays](cmio-display.md)
- So befestigen Sie das Raspberry Pi 7-Zoll-Display am Compute Module IO Board
