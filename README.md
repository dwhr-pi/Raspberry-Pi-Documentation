<p align="center">
  <img src="shared/assets/raspberry-pi-logo.svg" alt="Raspberry-Pi-Logo" width="120" height="120">
</p>

<h1 align="center">Raspberry PI Docs</h1>

<p align="center">
  <strong>Raspberry-Pi-Dokumentation auf Deutsch und Englisch</strong><br>
  <a href="_de/index.md">Deutsche Quellen</a> · <a href="_en/index.md">English sources</a> · <a href="#english">English setup instructions</a>
</p>

## Einführung

Mit dem lokalen MkDocs-Server kannst du beide Sprachfassungen im Browser lesen und durchsuchen. Die Vorschau zeigt auch Navigation, Inhaltsverzeichnisse und kopierbare Codeblöcke. Zum Bearbeiten öffnest du die Markdown-Dateien in deinem Editor und prüfst das Ergebnis im Browser.

## Snapshot

![Deutsche Startseite von Raspberry PI Docs mit Themenreitern, Sprachauswahl und einem Bild des Raspberry Pi 5](.github/images/raspberry-pi-docs-preview.png)

## Lokalen Markdown-Server installieren

Die folgenden Befehle sind für **Ubuntu oder WSL mit Ubuntu**. Installiere zuerst Git, Python und die Unterstützung für virtuelle Python-Umgebungen.

```sh
sudo apt update
sudo apt install git python3 python3-venv
```

Wenn du bereits eine Arbeitskopie hast, wechsle in ihr Projektverzeichnis. Für eine neue Arbeitskopie führe diese Befehle aus.

```sh
git clone https://github.com/dwhr-pi/Raspberry-Pi-Documentation.git
cd Raspberry-Pi-Documentation
```

Lege im Projektverzeichnis eine virtuelle Umgebung an und installiere MkDocs und das Theme.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Vorschau starten und Dokumentation bearbeiten

```sh
.venv/bin/python scripts/serve.py
```

Sobald im Terminal die Adresse erscheint, öffne [Deutsch](http://127.0.0.1:18437/) oder [English](http://127.0.0.1:18437/en/). Die Sprachauswahl steht neben der Suche. Beide Fassungen laufen auf Port **18437** und sind nur lokal erreichbar.

- Deutsche Seiten bearbeitest du in [`_de`](_de/index.md), englische in [`_en`](_en/index.md).
- Bilder und Downloads für beide Fassungen liegen in [`shared`](shared/).
- Nach einer Änderung beendest du den Server mit `Ctrl+C` und startest ihn mit demselben Befehl neu. So werden beide Fassungen aus den aktuellen Dateien gebaut.

Falls der Standardport belegt ist, starte den Server auf einem anderen freien Port, etwa mit `.venv/bin/python scripts/serve.py --port 18438`. Verwende dann diesen Port in beiden Browseradressen.

## English

In Ubuntu or WSL, install `git`, `python3` and `python3-venv`. Clone this repository or open your existing checkout. From the project directory, create a virtual environment with `python3 -m venv .venv`, then install the dependencies with `.venv/bin/python -m pip install -r requirements.txt`.

Run `.venv/bin/python scripts/serve.py` and wait for the local address to appear. Open the [English edition](http://127.0.0.1:18437/en/) or the [German edition](http://127.0.0.1:18437/). Read and search in the browser, then edit the Markdown in [`_en`](_en/index.md) or [`_de`](_de/index.md) using your editor. Press `Ctrl+C` and start the server again to rebuild both editions after edits.

## Mitwirken

[Mitwirken und unterstützen](_de/contribute.md) · [Contribute and support](_en/contribute.md)

Im [Mitmach-Leitfaden](CONTRIBUTING.md) findest du den Ablauf für Fehlerberichte und Pull Requests auf Deutsch und Englisch.

## Quellen und Lizenz

Die historischen Texte gehen auf die [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation) zurück. Die Angaben zu neueren Modellen basieren auf der aktuellen offiziellen Hardware-Dokumentation. Die Projektlizenz steht in [LICENCE.md](LICENCE.md).


## Weitere Linux-Wissensquellen

- [Debian-Referenz](https://github.com/dwhr-pi/Debian-Referenz) – Handbuch zu Debian, Paketverwaltung und Systemadministration.
- [DietPi-Dokumentation](https://github.com/dwhr-pi/DietPi-Docs) – Anleitungen für ein schlankes Linux auf Einplatinencomputern.


Die Anbieter-Symbole in der Mitmachseite stammen aus [Font Awesome Free](https://fontawesome.com/license/free) (Icons CC BY 4.0). Die Marken gehören Patreon bzw. PayPal.
