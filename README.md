# Nakli Launcher

Nakli Launcher is a lightweight Linux desktop companion for Minecraft Java Edition 1.21.10. It saves a local offline profile name, searches Modrinth for compatible mods and resource packs, and installs compatible files into the standard Minecraft folders.

`1.21.101` is a Bedrock Edition version. Nakli Launcher targets Java 1.21.10 to support Java Modrinth mods and Linux desktop launchers.

## Features

- Save a local player name on this device.
- Search Modrinth for Java 1.21.10 mods and resource packs.
- Open project pages or install compatible files into `~/.minecraft/mods` and `~/.minecraft/resourcepacks`.
- Open an installed Minecraft Launcher or Prism Launcher.

The offline profile is only a local name. It does not bypass Minecraft authentication, verify ownership, or launch the game. Use an installed launcher to sign in. Modrinth search covers resource packs; player skin accounts are managed in Minecraft.

For lighter play, try searching Modrinth for Sodium (rendering), Lithium (game logic), and FerriteCore (memory use), then check the Minecraft version and mod loader before installing. Some mods need dependencies that Nakli Launcher does not install automatically.

## Memory expectations

Nakli Launcher itself is a small Python/Tk desktop app. Smooth Minecraft play on a system with only 1 GB of total RAM cannot be guaranteed: the operating system, graphics stack, and game all need memory. A low render distance and a few lightweight mods may help; heavy shaders and large modpacks use more resources.

## Run from source

```sh
python3 -m pip install -r requirements.txt
python3 nklauncher.py
```

## Build an AppImage locally

Install Python 3, pip, PyInstaller, and `appimagetool`, then run:

```sh
python3 -m pip install -r requirements.txt pyinstaller
bash build_appimage.sh
```

The file will be written to `dist/NakliLauncher-x86_64.AppImage`.

## GitHub Actions

Pushing to `main` builds an AppImage artifact. Pushing a version tag such as `v0.1.0` also creates a GitHub Release containing the AppImage. The workflow is in `.github/workflows/build-appimage.yml`.
