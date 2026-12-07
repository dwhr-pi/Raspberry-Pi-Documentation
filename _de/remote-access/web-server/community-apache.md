# Apache-Webserver auf dem Raspberry Pi

Community-Anleitung, redaktionell überarbeitet nach [seb646: How to Setup a Raspberry Pi Web Server](https://github.com/seb646/raspberry-pi-web-tutorial). Die Originalanleitung entstand für Raspbian Stretch, PHP 5 und Google Domains.

## Raspberry Pi vorbereiten

Schreiben Sie Raspberry Pi OS mit [Raspberry Pi Imager](https://www.raspberrypi.com/software/) auf das Startmedium. Legen Sie im Imager den Hostnamen und ein Benutzerkonto fest. Aktivieren Sie dort SSH, falls Sie den Pi ohne Bildschirm einrichten. Verbinden Sie sich mit dem eingerichteten Benutzerkonto. Der Platzhalter `benutzer` steht für Ihren Benutzernamen.

```sh
ssh benutzer@raspberrypi.local
```

## Apache und PHP installieren

```sh
sudo apt update
sudo apt install apache2
```

Öffnen Sie von einem Gerät im selben Netzwerk `http://raspberrypi.local/` oder die IP-Adresse des Pi. Die Apache-Standardseite bestätigt, dass der Server erreichbar ist. Das Standardverzeichnis für Webseiten ist `/var/www/html`. Installieren Sie PHP bei Bedarf aus den Paketquellen Ihrer Raspberry-Pi-OS-Version.

```sh
sudo apt install php libapache2-mod-php
```

## Adresse und Website einrichten

Reservieren Sie die lokale IP-Adresse des Pi bei Bedarf im DHCP-Menü Ihres Routers. Eine eigene Website kann einen separaten Apache-VirtualHost mit eigenem `ServerName` und `DocumentRoot` verwenden. Prüfen Sie die Konfiguration mit `sudo apache2ctl configtest` und laden Sie Apache danach mit `sudo systemctl reload apache2` neu.

Zum Übertragen von Dateien eignet sich SFTP über das eingerichtete SSH-Konto. Für eine Veröffentlichung im Internet richten Sie DNS, HTTPS und die erforderliche Freigabe passend zu Ihrem Netzwerk und DNS-Anbieter ein.
