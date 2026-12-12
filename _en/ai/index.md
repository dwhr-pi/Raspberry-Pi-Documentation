# AI on Raspberry Pi

Raspberry Pi 5 can run neural networks on a Hailo accelerator connected over PCIe. Several variants support object detection, segmentation, and pose estimation. AI HAT+ 2 also supports generative models. The [Raspberry Pi AI Camera](ai-camera.md) runs its vision models directly on the Sony IMX500 sensor and requires no Hailo module.

## Choose an accelerator

| Accessory | Accelerator | Performance | Models |
| --- | --- | --- | --- |
| AI Kit | Hailo-8L on M.2 HAT+ | 13 TOPS (INT8) | Vision |
| AI HAT+ | Hailo-8L or Hailo-8 | 13 or 26 TOPS (INT8) | Vision |
| AI HAT+ 2 | Hailo-10H with 8 GB onboard RAM | 40 TOPS (INT4) | Vision, language, and vision-language models |

TOPS figures use the indicated numeric precision. The AI Kit is out of production.

![Raspberry Pi AI HAT+ 2](../assets/ai/ai-hat-plus-2-hero.jpg)

## Assemble the hardware

Use a **Raspberry Pi 5 running 64-bit Raspberry Pi OS (Trixie)**. For vision models, disconnect power and connect a supported camera first, such as Camera Module 3.

1. Fit the Active Cooler if needed. Remove the backing from the thermal pads, snap the push pins into their holes, and connect the fan cable.
2. For AI HAT+ 2, fit the supplied heatsink before mounting the HAT. Use the black push pins in the diagonally opposite holes.
3. Fit the four spacers with the long screws and seat the GPIO stacking header fully.
4. Connect the PCIe ribbon cable to the Pi with its metal contacts facing the USB ports. Close the retaining clip evenly.
5. Mount the HAT with the short screws, insert the free end of the cable into the HAT, and close its retaining clip.

See the [official AI HAT assembly guide](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html#ai-hat-plus-installation) for illustrations. The [AI Kit](https://www.raspberrypi.com/documentation/accessories/ai-kit.html) uses an M.2 HAT+ with a preinstalled Hailo module.

## Configure the system and drivers

Update Raspberry Pi OS and the EEPROM firmware, then reboot.

~~~sh
sudo apt update
sudo apt full-upgrade
sudo rpi-eeprom-update -a
sudo reboot
~~~

For the **AI Kit**, Raspberry Pi recommends PCIe Gen 3. In `sudo raspi-config`, select **Advanced Options → PCIe Speed → Yes**, or add `dtparam=pciex1_gen=3` to `/boot/firmware/config.txt`. Reboot to apply the change. The two AI HATs apply this setting automatically.

Install the package for your hardware. The two Hailo packages cannot coexist.

| Accessory | Command |
| --- | --- |
| AI Kit or AI HAT+ | `sudo apt install dkms hailo-all` |
| AI HAT+ 2 | `sudo apt install dkms hailo-h10-all` |

Reboot and run `hailortcli fw-control identify` to check that HailoRT detects the expected device architecture.

## Run vision models

Install `rpicam-apps` and test the camera with `rpicam-hello`.

~~~sh
sudo apt install rpicam-apps
rpicam-hello
~~~

The JSON file selects the model for the post-processing pipeline. Press `Ctrl+C` to stop the preview.

~~~sh
rpicam-hello -t 0 --post-process-file /usr/share/rpi-camera-assets/hailo_yolov8_inference.json
rpicam-hello -t 0 --post-process-file /usr/share/rpi-camera-assets/hailo_yolov5_segmentation.json --framerate 20
rpicam-hello -t 0 --post-process-file /usr/share/rpi-camera-assets/hailo_yolov8_pose.json
~~~

See the [official software guide](https://www.raspberrypi.com/documentation/computers/ai.html) for additional YOLO models and notes on older HailoRT package versions.

## Run local language models on AI HAT+ 2

Install the ARM64 Hailo Model Zoo GenAI package that matches your HailoRT version. The [official guide](https://www.raspberrypi.com/documentation/computers/ai.html#LLMs) links to the package and covers the optional Docker and Open WebUI setup.

Start `hailo-ollama`. In another terminal, list available models and replace `MODEL:TAG` with a name returned by the server.

~~~sh
curl --silent http://localhost:8000/hailo/v1/list
curl --silent http://localhost:8000/api/pull \
  -H 'Content-Type: application/json' \
  -d '{"model":"MODEL:TAG","stream":true}'
curl --silent http://localhost:8000/api/chat \
  -H 'Content-Type: application/json' \
  -d '{"model":"MODEL:TAG","messages":[{"role":"user","content":"What is a Raspberry Pi?"}]}'
~~~

See [Hailo Apps](https://github.com/hailo-ai/hailo-apps) for vision-language models and more examples.

*Adapted from the official Raspberry Pi documentation for [AI software](https://www.raspberrypi.com/documentation/computers/ai.html) and [AI HATs](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html), [CC BY-SA 4.0](../LICENCE.md).*
