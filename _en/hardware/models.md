# Raspberry Pi 1 through 5, Zero and keyboard computers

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

## Raspberry Pi 4 and 400

![Raspberry Pi 4 Model B](../assets/raspberry-pi-4.jpg){ .pi-board }

The **Raspberry Pi 4 Model B** uses BCM2711 with four Cortex-A72 cores. It provides two micro HDMI outputs, Gigabit Ethernet, USB 3.0 and USB-C power. The **Raspberry Pi 400** uses the same processor family, has 4 GB of RAM and fits inside a keyboard case with a 40-pin GPIO connector. Check each model's connectors when choosing accessories.

- [Pi 4 bootloader and EEPROM](raspberrypi/booteeprom.md)
- [Pi 4 boot diagnostics](raspberrypi/boot_diagnostics.md)
- [Schematics](raspberrypi/schematics/README.md) and [mechanical drawings](raspberrypi/mechanical/README.md)
- [Official Raspberry Pi 400 reference](https://www.raspberrypi.com/documentation/computers/keyboard-computers.html#rpi400)

## Raspberry Pi 3, 2 and 1

| Family | Models | Features |
| --- | --- | --- |
| Raspberry Pi 3 | Model B, Model B+, Model A+ | Four Cortex-A53 cores, built-in Wi-Fi and Bluetooth. The compact 3A+ has one USB port and no Ethernet port. |
| Raspberry Pi 2 | Model B | Four CPU cores and 1 GB of RAM. Early revisions use BCM2836; later revisions use BCM2837. Wi-Fi and Bluetooth require external hardware. |
| Raspberry Pi 1 | Model A, Model B, Model A+, Model B+ | BCM2835 with a single ARM11 core. Early A/B boards have a 26-pin GPIO header and an SD card slot. A+/B+ use a 40-pin header and microSD. |

The [hardware index](raspberrypi/README.md) links to the BCM2835, BCM2836 and BCM2837 references, GPIO and power information. Check the exact model and revision when working with an older board.

## Raspberry Pi Zero

The original **Zero** and **Zero W** use BCM2835. Zero W adds Wi-Fi and Bluetooth. **Zero WH** also has a pre-soldered GPIO header. **Zero 2 W** uses RP3A0 with four Cortex-A53 cores and 512 MB of RAM. When choosing cables for these compact boards, check the mini HDMI and micro USB connectors.

For microcontroller projects see [Raspberry Pi Pico](pico.md). For integration on carrier boards see [Compute Module](computemodule/README.md).

Photo: [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/sbcs/images/rpi5.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
