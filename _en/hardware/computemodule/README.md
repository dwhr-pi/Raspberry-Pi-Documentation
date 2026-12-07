# Compute Module

A **Compute Module** is an embedded Raspberry Pi intended for a compatible carrier board. The carrier provides power and exposes interfaces.

| Generation | Models and form factor |
| --- | --- |
| Compute Module 1 | BCM2835, SO-DIMM form factor |
| Compute Module 3 and 3+ | BCM2837 family, SO-DIMM form factor; eMMC or Lite variants |
| Compute Module 4 and 4S | BCM2711; CM4 uses two 100-pin connectors, CM4S uses the SO-DIMM form factor |
| Compute Module 5 | BCM2712, two 100-pin connectors, with or without eMMC |

Check pin assignments and power requirements in the [official Compute Module guide](https://www.raspberrypi.com/documentation/computers/compute-module.html) before installing a module on an existing carrier board.

Embedded Raspberry Pi.

- [Datasheet](datasheet.md)
    - Datasheet for the Compute Modules and related boards
- [Schematics](schematics.md)
    - Schematics for the Compute Modules and related boards
- [CMIO and CMCDA design files](designfiles.md)
    - Design data for Compute Module IO and camera/display adapter boards
- [Compute Module hardware design guide](cm-designguide.md)
    - Notes for designing with the Compute Module
- [Flashing the Compute Module eMMC](cm-emmc-flashing.md)
    - How to (re)write the eMMC flash on the Compute Module, using a Compute Module IO Board
- [Compute Module attaching and enabling peripherals guide](cm-peri-sw-guide.md)
    - Guide to wiring up peripherals and enabling them, using Device Tree
- [Attaching a Raspberry Pi camera](cmio-camera.md) 
    - How to attach a Raspberry Pi camera to the Compute Module IO Board
- [Attaching the official 7-inch display](cmio-display.md)
	- How to attach the Raspberry Pi 7-inch display to the Compute Module IO Board
