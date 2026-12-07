from pathlib import Path

from mkdocs.structure.files import File


def on_files(files, *, config):
    """Make shared downloads and images available under both language roots."""
    assets = Path(config.config_file_path).resolve().parent / "shared"
    for path in sorted(assets.rglob("*")):
        if path.is_file():
            relative = path.relative_to(assets).as_posix()
            files.append(File(relative, str(assets), config.site_dir, config.use_directory_urls))
    return files
