# Raspberry Pi 5 and newer models

![Raspberry Pi 5 showing its USB, Ethernet and GPIO connectors](../assets/raspberry-pi-5.jpg){ .pi-board }

| Model | Hardware | Typical use |
| --- | --- | --- |
| Raspberry Pi 5 | BCM2712 with four 2.4 GHz Cortex-A76 cores, 1 to 16 GB of RAM, 40-pin GPIO | Single-board computer for desktop use, electronics and local services |
| Raspberry Pi 500 | Pi 5–generation hardware with 8 GB of RAM in a keyboard case | Compact desktop |
| Raspberry Pi 500+ | 16 GB of RAM, mechanical keyboard and pre-installed 256 GB SSD | Desktop with internal SSD storage |
| Compute Module 5 | BCM2712, 2 to 16 GB of RAM, optional eMMC | Integration on a compatible carrier board |

## Set up Raspberry Pi 5

1. Write Raspberry Pi OS to a microSD card using [Raspberry Pi Imager](https://www.raspberrypi.com/software/). Select **Raspberry Pi 5** as the device. Raspberry Pi OS based on Debian 13 (Trixie) is available for current installations.
2. Connect a display over micro HDMI if needed. Raspberry Pi recommends a 27 W USB-C power supply for the Pi 5. An active cooler helps under sustained load.
3. For an NVMe SSD, use a compatible PCIe adapter such as the Raspberry Pi M.2 HAT+. When upgrading from an earlier model, check your camera and display cables. The Pi 5 has two combined MIPI connectors.

For a headless installation, configure Wi-Fi, the user account and SSH in Imager. When moving to a new major OS version, back up your data and install from a fresh image.

[Official single-board computer documentation](https://www.raspberrypi.com/documentation/computers/sbcs.html) · [Keyboard computers](https://www.raspberrypi.com/documentation/computers/keyboard-computers.html) · [Compute Modules](https://www.raspberrypi.com/documentation/computers/compute-module.html) · [Getting started](https://www.raspberrypi.com/documentation/computers/getting-started.html)

Photo: [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/sbcs/images/rpi5.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
