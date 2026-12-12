# Raspberry Pi AI Camera

The Raspberry Pi AI Camera uses a 12.3-megapixel Sony IMX500. The sensor runs inference and passes the results to the Pi for post-processing. These examples use a Raspberry Pi 4 Model B or Raspberry Pi 5 running an up-to-date Raspberry Pi OS.

![Raspberry Pi AI Camera](../assets/ai/ai-camera.jpg)

## Set up

Disconnect power and attach the camera with the correct ribbon cable. Raspberry Pi 5 uses the narrow 22-pin connector on the board. After booting, install the IMX500 firmware and camera applications.

~~~sh
sudo apt update
sudo apt install imx500-all rpicam-apps
sudo reboot
~~~

On first use, loading the firmware and model can take several minutes. Packaged models are stored in `/usr/share/imx500-models/`.

## Detect objects and estimate poses

MobileNet SSD marks detected objects. PoseNet returns joint coordinates that the Pi draws as lines over the preview. Run the examples individually and press `Ctrl+C` to stop each one.

~~~sh
rpicam-hello -t 0s --post-process-file /usr/share/rpi-camera-assets/imx500_mobilenet_ssd.json --viewfinder-width 1920 --viewfinder-height 1080 --framerate 30
rpicam-hello -t 0s --post-process-file /usr/share/rpi-camera-assets/imx500_posenet.json --viewfinder-width 1920 --viewfinder-height 1080 --framerate 30
~~~

For Python, Picamera2 provides an IMX500 helper for reading input and output tensors. Custom networks must be converted and packaged for the IMX500. The official guide covers both workflows.

*Adapted from [Raspberry Pi AI Camera](https://www.raspberrypi.com/documentation/accessories/ai-camera.html), [CC BY-SA 4.0](../LICENCE.md).*
