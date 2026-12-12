# Raspberry Pi Connect

Raspberry Pi Connect lets you open a shell or the graphical session of your Raspberry Pi from a browser. You need a Raspberry Pi ID account and a Pi running Raspberry Pi OS Bookworm or later.

## Choose a client

| Package | Access |
| --- | --- |
| `rpi-connect` | Remote shell and screen sharing in a Wayland session |
| `rpi-connect-lite` | Remote shell, including Raspberry Pi OS Lite |

If the correct client is missing, install it with APT. Use the package below for a Pi with a graphical desktop, or substitute `rpi-connect-lite` for a Pi without a desktop.

~~~sh
sudo apt update
sudo apt install rpi-connect
~~~

## Link your account and connect

1. From your regular user account, run `rpi-connect on` and then `rpi-connect signin`.
2. Open the address printed by the command and link the Pi to your Raspberry Pi ID. Run `rpi-connect status` to check the client if needed.
3. Sign in to [Raspberry Pi Connect](https://connect.raspberrypi.com/) and select your device. Open a remote shell or, if a Wayland session is active, start screen sharing.

For shell access after rebooting without a local login, the official guide explains how to start the user service at boot. It also covers troubleshooting and device management. [Official Connect guide](https://www.raspberrypi.com/documentation/services/connect.html)

*Adapted from the Raspberry Pi documentation, [CC BY-SA 4.0](../LICENCE.md).*
