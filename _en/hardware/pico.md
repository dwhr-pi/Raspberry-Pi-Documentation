# Raspberry Pi Pico

![Raspberry Pi Pico 2](../assets/raspberry-pi-pico-2.png){ .pi-board }

The **Pico** family consists of microcontroller boards for sensors, LEDs, control and measurement. Programs run directly on the board. Use MicroPython or the Raspberry Pi Pico SDK for C/C++.

| Family | Models | Controller | RAM | Flash |
| --- | --- | --- | --- | --- |
| Pico | Pico, Pico H, Pico W, Pico WH | RP2040 | 264 kB | 2 MB |
| Pico 2 | Pico 2, Pico 2 W and versions of both with headers | RP2350 | 520 kB | 4 MB |

**W** models support Wi-Fi and Bluetooth. For the original Pico, **H** indicates pre-soldered headers. The Pico 2 series uses **with headers** in the product name. Use the pinout for the exact board. GPIO signals operate at 3.3 V.

## Run your first MicroPython program

1. Download the MicroPython UF2 file for your exact Pico model.
2. Hold **BOOTSEL** while connecting the board over USB. The board appears as a USB drive.
3. Copy the UF2 file to the drive. After restart, connect to the board's MicroPython interpreter in Thonny.

## C/C++ and debugging

The Raspberry Pi Pico SDK uses CMake. Select the exact board when building, for example `pico`, `pico_w` or `pico2`. Copy the generated UF2 file using BOOTSEL. A Raspberry Pi Debug Probe provides breakpoints over SWD and a serial console. A second Pico running compatible debug-probe firmware can also act as a USB-to-SWD and UART adapter. BOOTSEL resides in the microcontroller's ROM and remains available for recovery if the program in flash fails to start.

Adapted from the earlier Raspberry Pi development documentation for Pico, the Pico SDK and Picoprobe. [Official Pico SDK and debugging guide](https://datasheets.raspberrypi.com/pico/getting-started-with-pico.pdf)

[Models, pinouts and datasheets](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html) · [MicroPython for Raspberry Pi Pico](https://www.raspberrypi.com/documentation/microcontrollers/micropython.html)

Photo: [Raspberry Pi Documentation](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/microcontrollers/pico-series/images/pico-2.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
