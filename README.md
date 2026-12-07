# Pi Docs

Raspberry-Pi-Handbuch auf Deutsch und Englisch mit älteren Anleitungen und einer Übersicht für Raspberry Pi 5, Pi 500, Pi 500+ und Compute Module 5.

## Vorschau in Ubuntu oder WSL starten

Öffne das Projektverzeichnis in Ubuntu. Falls das Python-Modul für virtuelle Umgebungen fehlt, installiere zuerst das Ubuntu-Paket `python3-venv`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/serve.py
```

Der Server baut beide Sprachfassungen und lauscht lokal auf Port **18437**. Öffne [Deutsch](http://127.0.0.1:18437/) oder [English](http://127.0.0.1:18437/en/). Die Sprachauswahl steht neben der Suche. Mit `Ctrl+C` beendest du die Vorschau. Starte sie nach Änderungen neu. Für einen anderen freien Port verwende beispielsweise `.venv/bin/python scripts/serve.py --port 18438`.

Die Markdown-Quellen liegen in [`_de`](_de/index.md) und [`_en`](_en/index.md). Beide greifen auf Bilder und Downloads in [`shared`](shared/) zu. Die Ordnerstruktur der historischen Kapitel wurde innerhalb der Sprachordner beibehalten.

## Start the preview

Run the three commands above from the project directory using Ubuntu or WSL. The first run creates a virtual environment and installs MkDocs. Open the [English edition](http://127.0.0.1:18437/en/) once both builds finish. Use the header to change languages. Restart the preview to pick up edits.

## Quellen und Lizenz

Die historischen Texte gehen auf die [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation) zurück. Die Angaben zu neueren Modellen basieren auf der aktuellen offiziellen Hardware-Dokumentation. Die Projektlizenz steht in [LICENCE.md](LICENCE.md).
