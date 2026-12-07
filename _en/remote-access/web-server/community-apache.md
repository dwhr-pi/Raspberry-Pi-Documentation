# Apache web server on Raspberry Pi

Community guide adapted from [seb646: How to Setup a Raspberry Pi Web Server](https://github.com/seb646/raspberry-pi-web-tutorial). The original was written for Raspbian Stretch, PHP 5 and Google Domains.

## Prepare the Raspberry Pi

Write Raspberry Pi OS to your boot media with [Raspberry Pi Imager](https://www.raspberrypi.com/software/). Set the hostname and user account in Imager. Enable SSH there if you are setting up without a monitor. Connect with the account you configured, replacing `username` with that account name.

```sh
ssh username@raspberrypi.local
```

## Install Apache and PHP

```sh
sudo apt update
sudo apt install apache2
```

From another device on the same network, open `http://raspberrypi.local/` or the Pi's IP address. Apache's default page confirms that the server is reachable. The default site directory is `/var/www/html`. If needed, install PHP from your Raspberry Pi OS package repositories.

```sh
sudo apt install php libapache2-mod-php
```

## Set up the address and site

Reserve the Pi's local IP address in your router's DHCP settings if you need a stable address. An Apache virtual host can give a site its own `ServerName` and `DocumentRoot`. Check the configuration with `sudo apache2ctl configtest`, then reload Apache with `sudo systemctl reload apache2`.

Transfer files with SFTP using your SSH account. For a public site, configure DNS, HTTPS and the appropriate network access for your router and DNS provider.
