#!/usr/bin/env python3
"""Nakli Launcher: a lightweight front door to Minecraft Java and Fabric."""
from __future__ import annotations
import shutil
import subprocess
import webbrowser
from pathlib import Path
from tkinter import StringVar, Tk, messagebox, ttk

APP_NAME = "Nakli Launcher"
MC_VERSION = "1.21.0"
HOME = Path.home()
GAME_DIR = HOME / ".minecraft"
BG = "#0b1018"
PANEL = "#121b27"
CARD = "#192535"
TEXT = "#edf5ff"
MUTED = "#93a4b8"
ACCENT = "#54e0a0"
BLUE = "#60a5fa"

class NakliLauncher(Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(APP_NAME)
        self.geometry("980x680")
        self.minsize(760, 560)
        self.configure(bg=BG)
        self.version = StringVar(value=MC_VERSION)
        self.status = StringVar(value="Ready when you are.")
        self._style()
        self._layout()

    def _style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("Panel.TFrame", background=PANEL)
        style.configure("Card.TFrame", background=CARD)
        style.configure("TLabel", background=BG, foreground=TEXT, font=("TkDefaultFont", 11))
        style.configure("Panel.TLabel", background=PANEL, foreground=TEXT)
        style.configure("Card.TLabel", background=CARD, foreground=TEXT)
        style.configure("Muted.TLabel", background=BG, foreground=MUTED)
        style.configure("PanelMuted.TLabel", background=PANEL, foreground=MUTED)
        style.configure("CardMuted.TLabel", background=CARD, foreground=MUTED)
        style.configure("Title.TLabel", background=BG, foreground=TEXT, font=("TkDefaultFont", 25, "bold"))
        style.configure("Hero.TLabel", background=PANEL, foreground=TEXT, font=("TkDefaultFont", 18, "bold"))
        style.configure("Big.TLabel", background=CARD, foreground=TEXT, font=("TkDefaultFont", 16, "bold"))
        style.configure("Accent.TButton", background=ACCENT, foreground="#07120d", padding=(18, 12), font=("TkDefaultFont", 11, "bold"))
        style.map("Accent.TButton", background=[("active", "#7bf0b8")])
        style.configure("TButton", background=CARD, foreground=TEXT, padding=(12, 9))
        style.configure("TCombobox", fieldbackground=CARD, background=CARD, foreground=TEXT, padding=8)
        style.map("TCombobox", fieldbackground=[("readonly", CARD)], selectbackground=[("readonly", CARD)], selectforeground=[("readonly", TEXT)])

    def _layout(self) -> None:
        outer = ttk.Frame(self, padding=30)
        outer.pack(fill="both", expand=True)
        top = ttk.Frame(outer)
        top.pack(fill="x", pady=(0, 24))
        ttk.Label(top, text="N", foreground=ACCENT, font=("TkDefaultFont", 24, "bold")).pack(side="left", padx=(0, 12))
        ttk.Label(top, text=APP_NAME, style="Title.TLabel").pack(side="left")
        ttk.Label(top, text="FABRIC  /  JAVA 1.21.0", style="Muted.TLabel").pack(side="right", pady=12)
        hero = ttk.Frame(outer, style="Panel.TFrame", padding=26)
        hero.pack(fill="x", pady=(0, 18))
        ttk.Label(hero, text="Your Fabric world starts here.", style="Hero.TLabel").pack(anchor="w")
        ttk.Label(hero, text="Set up Fabric for Minecraft Java 1.21.0, then launch your Fabric profile.", style="PanelMuted.TLabel").pack(anchor="w", pady=(8, 22))
        actions = ttk.Frame(hero, style="Panel.TFrame")
        actions.pack(fill="x")
        self.version_box = ttk.Combobox(actions, textvariable=self.version, values=(MC_VERSION,), width=11, state="readonly")
        self.version_box.pack(side="left", padx=(0, 12))
        ttk.Button(actions, text="Get Fabric", command=self._fabric_help).pack(side="left", padx=(0, 8))
        ttk.Button(actions, text="Open Minecraft Launcher", style="Accent.TButton", command=self._open_launcher).pack(side="left")
        ttk.Button(actions, text="Open Minecraft folder", command=self._open_game_folder).pack(side="left", padx=10)
        cards = ttk.Frame(outer)
        cards.pack(fill="both", expand=True, pady=(2, 0))
        self._card(cards, "01", "Install Fabric", "Use the official Fabric installer. Choose Client and Minecraft 1.21.0, then click Install.", 0)
        self._card(cards, "02", "Launch Fabric", "Open Minecraft Launcher and select the Fabric 1.21.0 installation from the Play profile menu.", 1)
        self._card(cards, "03", "Add Fabric mods", "Put Fabric-compatible mod .jar files in .minecraft/mods. Nakli does not download mods, and many mods also need Fabric API.", 2)
        foot = ttk.Frame(outer)
        foot.pack(fill="x", pady=(18, 0))
        ttk.Label(foot, textvariable=self.status, style="Muted.TLabel").pack(side="left")
        ttk.Button(foot, text="Minecraft help", command=lambda: webbrowser.open("https://help.minecraft.net/")).pack(side="right")
        ttk.Label(outer, text="Sign in with an account that owns Minecraft. For offline play, launch the installed Fabric profile once while online first.", style="Muted.TLabel").pack(anchor="w", pady=(12, 0))

    def _fabric_help(self) -> None:
        webbrowser.open("https://fabricmc.net/use/installer/")
        self.status.set("Opened the official Fabric installer page. Choose Client and Minecraft 1.21.0.")

    def _card(self, parent: ttk.Frame, number: str, title: str, body: str, column: int) -> None:
        card = ttk.Frame(parent, style="Card.TFrame", padding=19)
        card.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 7, 7 if column < 2 else 0))
        ttk.Label(card, text=number, background=CARD, foreground=BLUE, font=("TkDefaultFont", 10, "bold")).pack(anchor="w")
        ttk.Label(card, text=title, style="Big.TLabel").pack(anchor="w", pady=(10, 8))
        ttk.Label(card, text=body, style="CardMuted.TLabel", wraplength=240, justify="left").pack(anchor="w")
        parent.columnconfigure(column, weight=1, uniform="cards")

    def _open_launcher(self) -> None:
        candidates = ("minecraft-launcher", "minecraft-launcher-gtk", "prismlauncher")
        command = next((shutil.which(item) for item in candidates if shutil.which(item)), None)
        if command:
            subprocess.Popen([command], start_new_session=True)
            self.status.set("Minecraft Launcher opened. Select the Fabric 1.21.0 profile to play.")
            return
        messagebox.showinfo("Minecraft Launcher not found", "Install the official Minecraft Launcher first, then open it here. Nakli Launcher does not include Minecraft itself.")

    def _open_game_folder(self) -> None:
        GAME_DIR.mkdir(parents=True, exist_ok=True)
        opener = shutil.which("xdg-open")
        if opener:
            subprocess.Popen([opener, str(GAME_DIR)], start_new_session=True)
            self.status.set(f"Opened {GAME_DIR}")
        else:
            self.status.set(str(GAME_DIR))

if __name__ == "__main__":
    NakliLauncher().mainloop()
