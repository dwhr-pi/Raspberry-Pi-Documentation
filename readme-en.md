<p align="center">
  <img src="shared/assets/raspberry-pi-logo.svg" alt="Raspberry Pi logo" width="120" height="120">
</p>

<h1 align="center">Raspberry PI Docs</h1>

<p align="center">
  <strong>Raspberry Pi documentation in English and German</strong><br>
  <a href="_en/index.md">English sources</a> · <a href="_de/index.md">German sources</a> · <a href="readme-de.md">Deutsche Einrichtung</a>
</p>

## Introduction

The local MkDocs server lets you read and search both editions in your browser. The preview also shows navigation, tables of contents, and code blocks you can copy. To make changes, open the Markdown files in your editor and check the result in your browser.

## Snapshot

![German Raspberry PI Docs home page with topic tabs, a language switcher, and a Raspberry Pi 5 photo](.github/images/raspberry-pi-docs-preview.png)

## Install the local Markdown server

The following commands are for **Ubuntu or WSL with Ubuntu**. Start by installing Git, Python, and support for Python virtual environments.

```sh
sudo apt update
sudo apt install git python3 python3-venv
```

If you already have a checkout, open its project directory. To create a new checkout, run these commands.

```sh
git clone https://github.com/dwhr-pi/Raspberry-Pi-Documentation.git
cd Raspberry-Pi-Documentation
```

In the project directory, create a virtual environment and install MkDocs and the theme.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Start the preview and edit the documentation

```sh
.venv/bin/python scripts/serve.py
```

When the address appears in your terminal, open [English](http://127.0.0.1:18437/en/) or [Deutsch](http://127.0.0.1:18437/). The language switcher is next to search. Both editions use port **18437** and are available locally.

- Edit English pages in [`_en`](_en/index.md) and German pages in [`_de`](_de/index.md).
- Images and downloads used by both editions are in [`shared`](shared/).
- After an edit, stop the server with `Ctrl+C` and start it again with the same command. This rebuilds both editions from the current files.

If the default port is busy, choose another available port, for example by running `.venv/bin/python scripts/serve.py --port 18438`. Use that port in both browser addresses.

## New topics

See [AI on Raspberry Pi](_en/ai/index.md) for AI accelerators, camera inference, and local language models. The [current topics overview](_en/updates.md) covers additional hardware, system software, and services.

## Learning projects

Browse the [Raspberry Pi Learning Resources](_en/learning-resources.md) by topic, with links to the project guides and GitHub source repositories.

## Contributing

[Contribute and support](_en/contribute.md) · [Mitwirken und unterstützen](_de/contribute.md)

The [contribution guide](_en/CONTRIBUTING.md) explains how to report issues and submit pull requests.

## Sources and licence

The historical text comes from the [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation). Information on newer models is based on the official hardware documentation. See [LICENCE-en.md](LICENCE-en.md) for the project licence.

## Further Linux resources

- [Debian Reference](https://github.com/dwhr-pi/Debian-Referenz) – A guide to Debian, package management, and system administration.
- [DietPi Documentation](https://github.com/dwhr-pi/DietPi-Docs) – Guides for a lightweight Linux distribution on single-board computers.

The provider icons on the contribution page are from [Font Awesome Free](https://fontawesome.com/license/free) (icons under CC BY 4.0). The trademarks belong to Patreon and PayPal, respectively.

## Licence

Unless otherwise specified, everything in this repository is licensed as follows.

[![Creative Commons Attribution-ShareAlike 4.0 International](https://licensebuttons.net/l/by-sa/4.0/88x31.png)](https://creativecommons.org/licenses/by-sa/4.0/)

***Raspberry Pi Documentation*** by the [Raspberry Pi Foundation](https://www.raspberrypi.org/) is licensed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/).

Based on the [upstream repository](https://github.com/raspberrypi/documentation).
