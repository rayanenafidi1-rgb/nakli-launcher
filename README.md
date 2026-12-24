# Nakli Launcher

Nakli Launcher is a lightweight Linux desktop companion for Minecraft Java Edition and Fabric. It opens an installed Silent Client, Minecraft Launcher, or Prism Launcher, and links to the official game and Fabric download pages. It does not search for or download mods.

## Use your installed game

1. Click **Open Minecraft Launcher**. Nakli checks for an installed Silent Client first, then Minecraft Launcher and Prism Launcher.
2. Choose an installed Fabric profile in that launcher. The local game folder may contain different versions.
3. To install Minecraft or a missing version, click **Get Minecraft** and use [Minecraft's official download page](https://www.minecraft.net/download). Sign in with an account that owns the game.
4. To install Fabric, click **Get Fabric** or visit the [official Fabric installer page](https://fabricmc.net/use/installer/). Choose **Client**, select the Minecraft version, then click **Install**.
5. Launch that profile while online once. The official launcher may then offer offline play for the installed profile when you have no connection.

Fabric is a mod loader. Add Fabric-compatible mod JAR files to the profile's mods folder if you want additional mods. Many mods also need Fabric API. Nakli Launcher does not provide mods or Minecraft files.

## Run from source

    python3 -m pip install -r requirements.txt
    python3 nklauncher.py

## Build an AppImage locally

Install Python 3, pip, PyInstaller, and appimagetool, then run:

    python3 -m pip install -r requirements.txt pyinstaller
    bash build_appimage.sh

The file will be written to dist/NakliLauncher-x86_64.AppImage.
