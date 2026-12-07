"""Use readable section names for the existing documentation directories."""

from mkdocs.structure.nav import Section


COMMON = {
    "computemodule": "Compute Module",
    "faqs": "FAQs",
    "tcpip": "TCP/IP",
    "gpio": "GPIO",
    "raspberrypi": "Raspberry PI",
    "rdp": "RDP",
    "spi": "SPI",
    "ssh": "SSH",
    "usb": "USB",
    "vnc": "VNC",
}
GERMAN = {
    "access over internet": "Zugriff über das Internet",
    "applications": "Anwendungen",
    "archive": "Archiv",
    "bootmodes": "Startmodi",
    "camera": "Kamera",
    "configuration": "Konfiguration",
    "display": "Bildschirm",
    "filesystem": "Dateisystem",
    "glossary": "Glossar",
    "industrial": "Industrielle Verwendung",
    "installing images": "Images installieren",
    "keyboard mouse": "Maus und Tastatur",
    "mechanical": "Mechanische Zeichnungen",
    "original": "Originalfassungen",
    "power": "Stromversorgung",
    "raspbian": "Raspberry Pi OS",
    "remote access": "Fernzugriff",
    "revision codes": "Revisionscodes",
    "schematics": "Schaltpläne",
    "setup": "Einrichtung",
    "usage": "Bedienung",
    "web server": "Webserver",
    "wireless": "WLAN",
}
ENGLISH = {
    "bootmodes": "Boot modes",
    "keyboard mouse": "Keyboard and mouse",
    "mechanical": "Mechanical drawings",
}


def on_nav(nav, *, config, files):
    labels = COMMON | (GERMAN if config.theme["language"] == "de" else ENGLISH)

    def label_sections(items):
        for item in items:
            if isinstance(item, Section):
                key = item.title.replace("_", " ").replace("-", " ").casefold()
                item.title = labels.get(key, item.title)
                label_sections(item.children)

    label_sections(nav.items)
    return nav
