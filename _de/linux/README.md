# Linux

Erklärung einiger grundlegender Linux-Nutzung und Befehle, um den Pi zu umgehen und sein Dateisystem und seine Benutzer zu verwalten.

## Inhalt

- [Dateisystem](filesystem/README.md)
    - [Home](filesystem/home.md)
        - Der Home-Ordner Ihres Benutzers auf dem Pi, in dem Sie Ihre Dateien aufbewahren
    - [Ganzes Dateisystem](filesystem/whole-filesystem.md)
        - Der Rest des Linux-Dateisystems
    - [Backup](filesystem/backup.md)
        - Sichern Sie Ihre Dateien und Ihr Betriebssystem-Image
- [Verwendung](usage/README.md)
    - [Befehle](usage/commands.md)
        - Einige grundlegende und fortgeschrittenere Linux-Befehle
    - [Texteditoren](usage/text-editors.md)
        - Eine Auswahl an Texteditoren, die auf dem Pi . verfügbar sind
    - [Benutzer](usage/users.md)
        - Einrichten mehrerer Linux-Benutzer auf Ihrem Pi-System
    - [Root](usage/root.md)
        - Der `root`-Benutzer und das `sudo`-Präfix
    - [Scripting](usage/scripting.md)
        - Kombinieren von Befehlen, um komplexere Aktionen zu erzeugen
    - [Cron / Crontab](usage/cron.md)
        - Geplante Aufgaben einrichten
    - [.bashrc und .bash_aliases](usage/bashrc.md)
        - Ihre Shell-Konfiguration und Aliase
    - [systemd](usage/systemd.md)
        - Konfiguration von systemd-Diensten zum Starten von Skripten beim Booten
    - [rc.local](usage/rc-local.md)
        - Konfiguration der Initialisierung
    - [NPM](usage/NPM/README.md)
- [Software](software/README.md)
    - [libcamera](software/libcamera/README.md)
        - Installation und Verwendung der libcamera-Software
        - [CSI-2-Kameras und Bridge-Chips](software/libcamera/csi-2-usage.md)
    - [APT](software/apt.md)
        - Software mit APT . installieren
    - [Python](software/python.md)
        - Installieren von Software mit einem Python-Paketmanager wie `pip`
    - [Ruby](software/ruby.md)
        - Installation von Software mit Rubys Paketmanager `ruby gems`
- [Kernel](kernel/README.md)
    - [Aktualisierung](kernel/updating.md)
        - Aktualisieren Sie Ihren Linux-Kernel auf Raspberry Pi
    - [Building](kernel/building.md)
        - Aufbau des Linux-Kernels auf Raspberry Pi
    - [Konfigurieren](kernel/configuring.md)
        - Konfiguration des Linux-Kernels auf Raspberry Pi
    - [Patching](kernel/patching.md)
        - Anwenden von Patches auf den Linux-Kernel auf Raspberry Pi
    - [Header](kernel/headers.md)
        - Abrufen der Kernel-Header