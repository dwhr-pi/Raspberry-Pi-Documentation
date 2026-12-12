# Current Raspberry Pi topics

## Operating system and first boot

- **Raspberry Pi Imager** lets you select the model, operating system, and target drive. Configure the user account, Wi-Fi, hostname, and SSH before the first boot. Check the target drive before writing. [Imager documentation](https://www.raspberrypi.com/documentation/computers/imager.html)
- **Raspberry Pi OS** uses Debian Trixie in this source snapshot. Use APT to update packages. Before moving to a new major release, check the fresh-install instructions and back up your data. [Raspberry Pi OS](https://www.raspberrypi.com/documentation/computers/os.html)
- **Camera software** uses `rpicam-apps` for preview, stills, and video, and Picamera2 for Python. The older `raspistill` and `raspivid` examples in this edition use the historical camera stack. [Camera software](https://www.raspberrypi.com/documentation/accessories/camera-software.html)

## Computers and accessories

| Topic | What it covers |
| --- | --- |
| [AI on Raspberry Pi](ai/index.md) | AI HATs, Hailo drivers, vision models, and local language models. |
| [Models](hardware/models.md) | Raspberry Pi 5, Zero, keyboard computers, and Compute Modules. |
| [RP1 and I/O controllers](https://www.raspberrypi.com/documentation/computers/io-controllers.html) | Peripheral controllers and related technical documentation. |
| [M.2 HAT+](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html) and [SSD Kit](https://www.raspberrypi.com/documentation/accessories/ssd-kit.html) | Connecting an NVMe SSD through the Raspberry Pi 5 PCIe port. |
| [Touch Display 2](https://www.raspberrypi.com/documentation/accessories/touch-display-2.html) and [Monitor](https://www.raspberrypi.com/documentation/accessories/monitor.html) | Connection and setup over DSI and HDMI, respectively. |
| [USB accessories](https://www.raspberrypi.com/documentation/accessories/usb.html) and [SD cards](https://www.raspberrypi.com/documentation/accessories/sd-cards.html) | USB 3 Hub, flash drive, and official SD cards. |
| [Compute Module 5 Programming Jig](https://www.raspberrypi.com/documentation/accessories/cm5-programming-jig.html) and [Smart Display Module](https://www.raspberrypi.com/documentation/accessories/smart-display-module.html) | Provisioning CM5 devices and integrating them into compatible digital signage. |
| [Pico](hardware/pico.md), [radio modules](https://www.raspberrypi.com/documentation/microcontrollers/radio-modules.html), and [Debug Probe](https://www.raspberrypi.com/documentation/microcontrollers/debug-probe.html) | Microcontrollers, wireless accessories, and debugging over SWD and UART. |

## Services and operations

- **[Raspberry Pi Connect](remote-access/connect.md)** provides browser-based remote access. The device and session determine whether remote shell and screen sharing are available. Connect for Organisations supports devices shared across a team. [Connect](https://www.raspberrypi.com/documentation/services/connect.html) · [Connect for Organisations](https://www.raspberrypi.com/documentation/services/connect-for-organisations.html)
- **Raspberry Pi ID** manages sign-in to services such as Connect and Bookshelf. Bookshelf offers publications from Raspberry Pi Press. [Raspberry Pi ID](https://www.raspberrypi.com/documentation/services/id.html) · [Bookshelf](https://www.raspberrypi.com/documentation/services/bookshelf.html)
- **System security** covers the boot chain of trust, verified boot, disk encryption, and operational protections. Before provisioning, check the board capabilities, recovery process, and key management. [Security overview](https://www.raspberrypi.com/documentation/security/security.html) · [Secure Boot Provisioner](https://www.raspberrypi.com/documentation/security/secure-boot-provisioner.html)
- **Network boot** uses DHCP for configuration, TFTP for boot files, and NFS for the root filesystem in the official example. The separate IPv6 guide for Pi 4 and CM4 describes an experimental process. [Network boot](https://www.raspberrypi.com/documentation/computers/remote-access.html#network-boot-your-raspberry-pi)

## Older guides from the development snapshot

Older topics are covered in [Build HAT](hardware/build-hat.md), [Pico](hardware/pico.md), [cameras](hardware/camera/README.md), [Linux](linux/usage/README.md), [Wi-Fi configuration](configuration/wireless/README.md), and [SSH](remote-access/ssh/README.md). Check each guide's version notes before using commands written for older operating system releases.

*Adapted from the [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/), [CC BY-SA 4.0](LICENCE.md).*
