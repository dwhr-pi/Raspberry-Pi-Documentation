"""Use readable section names for the existing documentation directories."""

from collections import defaultdict

from mkdocs.structure.files import file_sort_key
from mkdocs.structure.nav import Section
from mkdocs.utils import nest_paths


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


def on_files(files, *, config):
    """Group the generated chapter tree under a small set of topic tabs."""
    chapters = defaultdict(list)
    for file in sorted(files.documentation_pages(), key=file_sort_key):
        if file.inclusion.is_in_nav():
            chapters[file.src_uri.split("/", 1)[0]].append(file.src_uri)

    def take(*names):
        return [path for name in names for path in chapters.pop(name, [])]

    german = config.theme["language"] == "de"
    home_label = "Start" if german else "Home"
    home = [{home_label: path} for path in take("index.md")]
    home.extend(nest_paths(take("setup", "installation", "contribute.md")))
    hardware = nest_paths(take("hardware"))
    software = nest_paths(take("raspbian", "usage", "linux"))
    network = nest_paths(take("remote-access", "configuration"))
    community_paths = take(
        "community.md", "faqs", "glossary", "CONTRIBUTING.md", "using-github.md",
        "archive", "LICENCE.md",
    )
    community = nest_paths(community_paths + take(*chapters))

    config.nav = [
        {home_label: home},
        *hardware,
        {"System & Software" if german else "OS & Software": software},
        {"Netzwerk & Fernzugriff" if german else "Networking & Remote Access": network},
        {"Gemeinschaft" if german else "Community": community},
    ]
    return files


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
