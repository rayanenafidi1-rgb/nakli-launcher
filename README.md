# Nakli Launcher

Nakli Launcher is a lightweight Linux desktop companion for Minecraft Java Edition 1.21.0 and Fabric. It opens the official Minecraft Launcher and links to the official Fabric installer. It does not search for or download mods.

## Set up Fabric

1. Click **Get Fabric** or visit the [official Fabric installer page](https://fabricmc.net/use/installer/).
2. In the installer, choose **Client**, Minecraft **1.21.0**, then click **Install**.
3. Click **Open Minecraft Launcher** and select the Fabric 1.21.0 profile.
4. Sign in with an account that owns Minecraft and launch it once while online. The official launcher may then offer offline play for that installed profile when you have no connection.

Fabric is a mod loader. To use mods, add Fabric-compatible 0.jar0 files to `.minecraft/mods`; many mods also need Fabric API. Nakli Launcher does not provide mods. Minecraft itself and account access are not included.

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

Pushing to `main` builds an AppImage artifact. A version tag such as `v0.3.0` also creates or updates a GitHub Release containing the AppImage.
