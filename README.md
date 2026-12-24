# Nakli Launcher

Nakli Launcher is a lightweight Linux desktop companion that opens the Minecraft Launcher and helps you get to Minecraft Java Edition 1.21.0. This version has no mod search or mod installation.

## Playing Minecraft

Nakli Launcher does not include Minecraft. Install the official Minecraft Launcher, sign in with an account that owns Minecraft, and use **Open Minecraft Launcher**. In the official launcher, create an installation for Java 1.21.0 and launch it once while online. The official launcher may then let you play that installed version offline when you have no connection.

An offline name or profile in this app cannot authenticate a Minecraft account or grant game access. Nakli Launcher opens the installed launcher; it does not directly start the game.

## Features

- Opens the installed Minecraft Launcher or Prism Launcher.
- Provides a quick link to the local .minecraft folder.
- Focuses on Java Edition 1.21.0 without add-on downloads.
- Includes a compact dark interface and custom app logo.

## Run from source

```sh
python3 -m pip install -r requirements.txt
python3 nklauncher.py
```

## Build an AppImage locally

Install Python 3, pip, PyInstaller, and appimagetool, then run:

```sh
python3 -m pip install -r requirements.txt pyinstaller
bash build_appimage.sh
```

The file will be written to dist/NakliLauncher-x86_64.AppImage.

## GitHub Actions

Pushing to main builds an AppImage artifact. Pushing a version tag such as v0.2.0 also creates or updates a GitHub Release containing the AppImage.
