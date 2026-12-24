#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v pyinstaller >/dev/null 2>&1; then
  echo "PyInstaller is required: python3 -m pip install -r requirements.txt pyinstaller" >&2
  exit 1
fi
if ! command -v appimagetool >/dev/null 2>&1; then
  echo "appimagetool is required to create the final AppImage." >&2
  exit 1
fi

rm -rf build dist AppDir
pyinstaller --noconfirm --clean --onefile --windowed --name 'Nakli Launcher' --collect-all tkinter --hidden-import=requests nklauncher.py
mkdir -p AppDir/usr/bin AppDir/usr/share/applications
cp "dist/Nakli Launcher" AppDir/usr/bin/nakli-launcher
cat > AppDir/AppRun <<'EOF'
#!/bin/sh
HERE="$(dirname "$(readlink -f "$0")")"
exec "$HERE/usr/bin/nakli-launcher" "$@"
EOF
chmod +x AppDir/AppRun AppDir/usr/bin/nakli-launcher
cat > AppDir/nakli-launcher.desktop <<'EOF'
[Desktop Entry]
Name=Nakli Launcher
Comment=Modrinth browser and Minecraft profile helper
Exec=nakli-launcher
Icon=nakli-launcher
Type=Application
Categories=Game;
Terminal=false
EOF
cp AppDir/nakli-launcher.desktop AppDir/usr/share/applications/nakli-launcher.desktop
cp icon.svg AppDir/nakli-launcher.svg
appimagetool AppDir "dist/NakliLauncher-x86_64.AppImage"
chmod +x "dist/NakliLauncher-x86_64.AppImage"
